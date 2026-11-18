"""Subscription-only Claude comparison. Raw model logs stay in ignored private storage.

Run:      python3 model_benchmark.py            (new private run directory; never overwrites)
Analyze:  python3 model_benchmark.py --analyze DIR [--baseline benchmark.json]
          Parses existing stream logs in DIR without calling a model; writes a new analysis file.
"""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import time

ROOT = Path(__file__).resolve().parent.parent
RUNS = ROOT / ".tmp" / "model-runs"
ANALYSES = ROOT / ".tmp" / "model-analysis"
TASK = {"name": "design brief", "library": "dashboard", "memory": "design preferences"}
PROMPT = """Read-only MCP pilot. Use the two connected data sources to get (a) library search query dashboard with limit 5, and (b) memory search query design preferences. Return ONLY JSON with library_count, library_refs (sorted refs, falling back to path), memory_count, memory_ids (sorted), and no_match from memory. Use every returned result, no sampling or score threshold. The memory result field is itself a JSON string with results and no_match. Do not print private memory text. Use only these read searches; do not change anything. For a gateway, discover the two callable paths and compose/filter in one execute call. The scoped gateway deliberately excludes the Executor management app, so its management skills are unavailable and unnecessary for this task."""
TIMEOUT = 210
ALLOWED = {
    "direct": {"mcp__design__search_library", "mcp__memory__search_memory"},
    "gateway": {"mcp__executor_pilot__search", "mcp__executor_pilot__describe",
                "mcp__executor_pilot__execute", "mcp__executor_pilot__call"},
}
ANSWER_KEYS = {"library_count", "library_refs", "memory_count", "memory_ids", "no_match"}


def private_dir(parent):
    os.umask(0o077)
    parent.mkdir(parents=True, exist_ok=True)
    stamp = time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())
    path = parent / f"{stamp}-{os.getpid()}"
    path.mkdir()  # fails rather than reuse an existing run
    return path


def write_new(path, data):
    with path.open("x") as handle:
        json.dump(data, handle, indent=2)


def parse_answer(text):
    """The model is asked for JSON only; tolerate one fenced block."""
    fenced = re.fullmatch(r"\s*```(?:json)?\s*(.*?)\s*```\s*", text, re.S)
    answer = json.loads(fenced.group(1) if fenced else text)
    if not isinstance(answer, dict) or set(answer) != ANSWER_KEYS:
        raise ValueError("answer keys differ from the requested fields")
    return answer


def parse_stream(path, mode):
    """Reduce one stream-json log to metadata and the parsed final answer (no tool payloads)."""
    tools, seen, result, errors = [], set(), None, 0
    for line in path.read_text().splitlines():
        event = json.loads(line)
        if event.get("type") == "assistant":
            for block in event["message"].get("content", []):
                if block.get("type") == "tool_use" and block.get("id") not in seen:
                    seen.add(block.get("id"))
                    tools.append(block["name"])
        elif event.get("type") == "user" and isinstance(event["message"].get("content"), list):
            errors += sum(1 for b in event["message"]["content"]
                          if b.get("type") == "tool_result" and b.get("is_error"))
        elif event.get("type") == "result":
            result = event
    row = {"log": path.name, "mode": mode, "tool_calls": tools, "tool_call_count": len(tools),
           "tool_result_errors": errors, "tools_within_allowlist": set(tools) <= ALLOWED[mode]}
    if result is None:
        return {**row, "completed": False, "answer": None, "answer_error": "no result event"}
    usage = result.get("usage") or {}
    row.update({
        "completed": result.get("subtype") == "success" and not result.get("is_error"),
        "turns": result.get("num_turns"), "duration_ms": result.get("duration_ms"),
        "models": sorted((result.get("modelUsage") or {}).keys()),
        "total_cost_usd_reported": result.get("total_cost_usd"),
        "permission_denials": len(result.get("permission_denials") or []),
        "usage": {key: usage.get(key) for key in ("input_tokens", "cache_creation_input_tokens",
                                                  "cache_read_input_tokens", "output_tokens")},
    })
    row["usage"]["total_input_side_tokens"] = sum(row["usage"][k] or 0 for k in (
        "input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))
    try:
        row["answer"], row["answer_error"] = parse_answer(result.get("result") or ""), None
    except (ValueError, json.JSONDecodeError) as error:
        row["answer"], row["answer_error"] = None, type(error).__name__
    return row


def baseline_from_receipt(path):
    """The direct-source baseline row recorded by benchmark.py for the same task."""
    receipt = json.loads(Path(path).read_text())
    if "baselines" in receipt:
        return receipt["baselines"][TASK["name"]]["result"], f"{path}: baselines"
    row = next(r for r in receipt["samples"] if r["task"] == TASK["name"] and r["mode"] == "direct sequential")
    return row["result"], f"{path}: first direct sequential row, repeat {row['repeat']}"


def analyze(run_dir, baseline, baseline_source):
    logs = sorted(run_dir.glob("*-[0-9]*.jsonl"))
    if not logs:
        raise SystemExit(f"No stream logs in {run_dir}")
    rows = []
    for log in logs:
        row = parse_stream(log, log.name.split("-")[0])
        row["answer_matches_baseline"] = row["answer"] == baseline
        row["passed"] = (row["completed"] and row["answer_matches_baseline"]
                         and row["tools_within_allowlist"])
        rows.append(row)
    return {"run_dir": str(run_dir), "baseline_source": baseline_source, "baseline": baseline,
            "rows": rows, "all_passed": all(r["passed"] for r in rows),
            "definition": "Usage is the CLI's reported per-run usage for one subscription session; "
                          "cache reads depend on run order and warmth. Not a portable cost or savings claim."}


def live_baseline():
    from mcp_client import sources, unwrap
    from benchmark import summary
    design, memory = sources()
    return summary(unwrap(design.call("search_library", {"query": TASK["library"], "limit": 5})),
                   unwrap(memory.call("search_memory", {"query": TASK["memory"]})))


def run():
    run_dir = private_dir(RUNS)
    baseline = live_baseline()
    write_new(run_dir / "baseline.json", {"task": TASK, "result": baseline})
    catalogs = [
        ("design", "search_library", ROOT / "docs/evidence/design-catalog.json"),
        ("memory", "search_memory", ROOT / "docs/evidence/memory-catalog.json"),
    ]
    denied = [f'mcp__{server}__{tool["name"]}' for server, selected, path in catalogs
              for tool in json.loads(path.read_text())["result"]["tools"] if tool["name"] != selected]
    common = ["claude", "-p", "--model", "claude-sonnet-5-5", "--effort", "medium",
              "--output-format", "stream-json", "--verbose", "--strict-mcp-config",
              "--setting-sources", "", "--no-session-persistence", "--permission-mode", "dontAsk",
              "--tools", ""]
    runs = []
    for repeat in range(2):
        for mode in (["direct", "gateway"] if repeat == 0 else ["gateway", "direct"]):
            argv = common + ["--mcp-config", str(ROOT / ("mcp-direct.json" if mode == "direct" else "mcp-pilot.json"))]
            if mode == "direct":
                argv += ["--allowedTools", ",".join(sorted(ALLOWED["direct"])), "--disallowedTools", ",".join(denied)]
            else:
                argv += ["--allowedTools", ",".join(sorted(ALLOWED["gateway"]))]
            argv += ["--", PROMPT]
            started, status = time.time(), {"mode": mode, "repeat": repeat}
            with (run_dir / f"{mode}-{repeat}.jsonl").open("x") as output, \
                    (run_dir / f"{mode}-{repeat}.stderr.log").open("x") as errors:
                try:
                    status["exit"] = subprocess.run(argv, cwd=run_dir, stdin=subprocess.DEVNULL, stdout=output,
                                                    stderr=errors, timeout=TIMEOUT).returncode
                except subprocess.TimeoutExpired:
                    status["exit"] = "timeout"
            status["seconds"] = round(time.time() - started, 2)
            runs.append(status)
            print(json.dumps(status), flush=True)
    report = analyze(run_dir, baseline, str(run_dir / "baseline.json"))
    report["processes"] = runs
    write_new(run_dir / "analysis.json", report)
    print(json.dumps({"analysis": str(run_dir / "analysis.json"), "all_passed": report["all_passed"]}))
    if not report["all_passed"] or any(r["exit"] != 0 for r in runs):
        raise SystemExit("Model benchmark failed a check; inspect the private analysis file")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--analyze", type=Path, help="parse existing logs only; no model calls")
    parser.add_argument("--baseline", type=Path, default=ROOT / ".tmp" / "benchmark.json")
    args = parser.parse_args()
    if args.analyze is None:
        return run()
    baseline_file = args.analyze / "baseline.json"
    if baseline_file.exists():
        baseline, source = json.loads(baseline_file.read_text())["result"], str(baseline_file)
    else:
        baseline, source = baseline_from_receipt(args.baseline)
    report = analyze(args.analyze, baseline, source)
    out = private_dir(ANALYSES) / "analysis.json"
    write_new(out, report)
    for row in report["rows"]:
        print(json.dumps({k: row[k] for k in ("log", "passed", "answer_matches_baseline", "turns",
                                              "tool_call_count", "usage")}))
    print(json.dumps({"analysis": str(out), "all_passed": report["all_passed"]}))
    if not report["all_passed"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
