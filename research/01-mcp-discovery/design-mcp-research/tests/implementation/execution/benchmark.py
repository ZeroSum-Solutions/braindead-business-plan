"""Compare live read-only results and payloads, without saving private memory text.

Each run writes to a new private directory under .tmp/benchmark-runs/; earlier receipts are kept.
Per task, one direct-source baseline is taken before any timed mode; every timed sample is
compared with it. Byte fields are proxies, not tokens or dollars:
  endpoint_payload_bytes  serialized MCP responses the caller received from its endpoint(s)
  returned_value_bytes    serialized reduced result the caller ends up holding
"""
import concurrent.futures
import json
import os
import statistics
import time
from pathlib import Path
from mcp_client import executor, sources, unwrap

ROOT = Path(__file__).resolve().parent.parent
RUNS = ROOT / ".tmp" / "benchmark-runs"
TASKS = [
    {"name": "design brief", "library": "dashboard", "memory": "design preferences"},
    {"name": "project lookup", "library": "jewelry", "memory": "High Frequency"},
    {"name": "no-match edge", "library": "zzexecutorpilotnomatch739121", "memory": "design preferences"},
]
MODES = ["direct sequential", "direct parallel", "executor code"]
INNER_TOOLS = ["zs-design-pilot.search_library", "zs-memory-pilot.search_memory"]


def size(value):
    return len(json.dumps(value, separators=(",", ":")).encode())


def summary(library, memory):
    memories = json.loads(memory["result"])
    return {"library_count": library["count"],
            "library_refs": sorted(item.get("ref") or item["path"] for item in library["results"]),
            "memory_count": len(memories["results"]),
            "memory_ids": sorted(item["id"] for item in memories["results"]),
            "no_match": memories["no_match"]}


def code(task):
    return """
function unwrap(r) {
  if (r.isError) throw new Error("Upstream MCP failure");
  if (r.structuredContent) return r.structuredContent;
  return JSON.parse(r.content.find(x=>x.type==="text").text);
}
const [libraryResult, memoryResult] = await Promise.all([
  tools["zs-design-pilot"].search_library({query: LIBRARY, limit: 5}),
  tools["zs-memory-pilot"].search_memory({query: MEMORY})
]);
const library=unwrap(libraryResult), memory=JSON.parse(unwrap(memoryResult).result);
return {library_count:library.count,
  library_refs:library.results.map(x=>x.ref||x.path).sort(),
  memory_count:memory.results.length, memory_ids:memory.results.map(x=>x.id).sort(),
  no_match:memory.no_match};
""".replace("LIBRARY", json.dumps(task["library"])).replace("MEMORY", json.dumps(task["memory"]))


class StageError(RuntimeError):
    """Failure with a sanitized, raw-data-free description."""
    def __init__(self, stage, detail):
        super().__init__(f"{stage}: {detail}")
        self.stage, self.detail = stage, detail


def direct(design, memory, task, parallel):
    def a():
        return design.call("search_library", {"query": task["library"], "limit": 5})
    def b():
        return memory.call("search_memory", {"query": task["memory"]})
    if parallel:
        with concurrent.futures.ThreadPoolExecutor(2) as pool:
            fa, fb = pool.submit(a), pool.submit(b)
            results = [fa.result(), fb.result()]
    else:
        results = [a(), b()]
    return summary(*[unwrap(item) for item in results]), sum(size(item) for item in results), None


def gateway(client, task):
    response = client.call("execute", {"code": code(task)})
    payload = unwrap(response)
    execution = payload.get("execution", {}) if isinstance(payload, dict) else {}
    if payload.get("status") != "completed" or not execution.get("ok"):
        error = execution.get("error") or {}
        raise StageError("gateway execute", {"status": payload.get("status"), "ok": execution.get("ok"),
                                             "error_kind": error.get("kind")})
    calls = execution.get("toolCalls", [])
    names = sorted(call.get("name") for call in calls)
    if names != INNER_TOOLS or any(call.get("outcome") != "success" for call in calls):
        raise StageError("gateway inner calls", {"names": names,
                                                 "outcomes": [call.get("outcome") for call in calls]})
    return execution["value"], size(response), [{k: c.get(k) for k in ("name", "outcome", "durationMs")}
                                                for c in calls]


def run():
    os.umask(0o077)
    RUNS.mkdir(parents=True, exist_ok=True)
    run_dir = RUNS / f"{time.strftime('%Y%m%dT%H%M%SZ', time.gmtime())}-{os.getpid()}"
    run_dir.mkdir()
    context = {"task": None, "repeat": None, "mode": None, "stage": "setup"}
    rows, baselines = [], {}
    try:
        design, memory = sources()
        client = executor()
        context["stage"] = "discovery"
        discovery = unwrap(client.call("search", {"limit": 50}))
        expected_paths = {f'tools["{app}"].{name}' for app, name in
                          [("zs-design-pilot", "search_library"), ("zs-memory-pilot", "search_memory")]}
        if {item["path"] for item in discovery["items"]} != expected_paths or discovery["unavailableApps"]:
            raise StageError("discovery", {"paths": sorted(item["path"] for item in discovery["items"]),
                                           "unavailable": len(discovery["unavailableApps"])})
        for task in TASKS:
            context.update(task=task["name"], repeat=None, mode="baseline", stage="baseline")
            result, _, _ = direct(design, memory, task, parallel=False)
            baselines[task["name"]] = {"result": result, "source": "direct sources, untimed, before modes"}
            for repeat in range(3):
                # Rotate order to avoid always giving one mode the warmer service.
                for mode in MODES[repeat:] + MODES[:repeat]:
                    context.update(repeat=repeat, mode=mode, stage="sample")
                    start = time.perf_counter()
                    if mode == "executor code":
                        result, payload_bytes, inner = gateway(client, task)
                    else:
                        result, payload_bytes, inner = direct(design, memory, task, mode == "direct parallel")
                    elapsed = (time.perf_counter() - start) * 1000
                    row = {"task": task["name"], "repeat": repeat, "mode": mode,
                           "milliseconds": round(elapsed, 2), "endpoint_payload_bytes": payload_bytes,
                           "returned_value_bytes": size(result),
                           "matches_baseline": result == baselines[task["name"]]["result"],
                           "result": result, "inner_calls": inner}
                    rows.append(row)
                    (run_dir / "partial.json").write_text(json.dumps(rows, indent=2))
                    print(json.dumps({key: row[key] for key in ["task", "repeat", "mode", "milliseconds",
                                                               "endpoint_payload_bytes", "matches_baseline"]}),
                          flush=True)
        # No write call is sent to an upstream: the scope should reject it before dispatch.
        context.update(task=None, repeat=None, mode="denied probe", stage="denied probe")
        denied = client.call("call", {"calls": {"path": 'tools["zs-memory-pilot"].add_memories', "input": {}}})
        refusal = unwrap(denied)["execution"]
        if (refusal["value"]["ok"] is not False or refusal["value"]["error"]["kind"] != "UnknownTool"
                or refusal["toolCalls"] != []):
            raise StageError("denied probe", {"error_kind": refusal["value"].get("error", {}).get("kind"),
                                              "inner_calls": len(refusal["toolCalls"])})
    except Exception as error:
        record = {**context, "exception": type(error).__name__,
                  "detail": error.detail if isinstance(error, StageError) else None,
                  "completed_samples": len(rows)}
        (run_dir / "failure.json").write_text(json.dumps(record, indent=2))
        raise RuntimeError(f"Benchmark failed; sanitized record in {run_dir / 'failure.json'}") from error
    receipt = {"tasks": TASKS, "baselines": baselines, "discovery": discovery, "samples": rows,
               "denied_probe": denied, "all_match": all(row["matches_baseline"] for row in rows),
               "definition": "Warm live transport timing and result comparison against one untimed "
                             "direct-source baseline per task. endpoint_payload_bytes counts serialized "
                             "MCP responses the caller received; returned_value_bytes counts the reduced "
                             "result. Neither is a token or dollar measurement."}
    (run_dir / "benchmark.json").write_text(json.dumps(receipt, indent=2))
    for mode in MODES:
        selected = [row for row in rows if row["mode"] == mode]
        print(mode, "median_ms", round(statistics.median(row["milliseconds"] for row in selected), 2),
              "median_endpoint_payload_bytes", statistics.median(row["endpoint_payload_bytes"] for row in selected))
    print("receipt", run_dir / "benchmark.json")
    assert receipt["all_match"], "Live result mismatch; inspect receipt"


if __name__ == "__main__":
    run()
