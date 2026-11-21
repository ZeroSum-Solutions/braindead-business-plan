"""Build baseline-2026-11-19.md from the raw files with the strict scorer. Branded accuracy codes are hand graded."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import ui_parse

H = Path(__file__).parent
prompts = json.load(open(H / "prompts.json"))
if isinstance(prompts, dict):
    prompts = prompts.get("prompts", prompts)
iso = json.load(open(H / "raw-llm-isolated-2026-11-19.json"))["results"]
pplx = json.load(open(H / "raw-perplexity-free-ui-2026-11-19.json"))["results"]
gai = json.load(open(H / "raw-google-ai-mode-2026-11-19.json"))["results"]

# Hand-graded branded accuracy: A accurate, P partial or generic, U not found, X wrong or conflated.
GRADE = {
    "chatgpt":    {1: "X", 2: "P", 3: "X", 4: "U"},
    "claude":     {1: "U", 2: "U", 3: "U", 4: "U"},
    "claude_web": {1: "U", 2: "A", 3: "U", 4: "U"},
    "gemini":     {1: "U", 2: "U", 3: "X", 4: "U"},
    "google_ai_mode": {1: "A", 2: "A", 3: "A", 4: "A"},
    "perplexity": {1: "X", 2: "U", 3: "A", 4: "A"},
}
LANES = ["chatgpt", "claude", "claude_web", "gemini", "google_ai_mode", "perplexity"]
cell = {l: {} for l in LANES}
TYPE = {p["id"]: p["type"] for p in prompts}
# Every row is re-scored with the shared strict scorer (audit 2): stored scores in the raw files are ignored.
for r in iso:
    cell[r["engine"]][r["id"]] = {**r, **ui_parse.score_answer(r.get("text", ""), branded=TYPE[r["id"]] == "branded")}
for r in gai:
    ans, ok = ui_parse.google_ai_mode_answer(r["text"], r.get("q"))
    cell["google_ai_mode"][r["id"]] = ui_parse.score_ui(ans, r["links"], ok, TYPE[r["id"]] == "branded", bool(r.get("captcha")))
for r in pplx:
    cell["perplexity"][r["id"]] = ui_parse.score_ui(r["answer"], r["links"], r.get("complete", True), TYPE[r["id"]] == "branded")

def mark(l, p):
    s = cell[l].get(p["id"])
    if s is None:
        return "n/a"
    if p["type"] == "branded":
        return GRADE[l][p["id"]] + ("*" if s.get("citation") else "")
    return "M" if s.get("visible") else "-"

lines = ["# Baseline 2026-11-19: 20 prompts x engines (corrected)", "",
 "Isolated lanes (empty temp dir, no CLAUDE.md, AGENTS.md, memory or MCP). Codes: see README. `*` = the answer links a real zerosumsolutions.com URL.",
 "ChatGPT = gpt-6.1-sol with live web search, Claude = claude-sonnet-5-5 without retrieval, Claude web = same model with WebSearch and WebFetch, "
 "Gemini = gemini-3.8-flash proxy without retrieval, Google AI Mode and Perplexity (free account) = EGO Lite.", "",
 "| # | Type | Prompt | ChatGPT | Claude | Claude web | Gemini | Google AI Mode | Perplexity |", "|---|---|---|---|---|---|---|---|---|"]
for p in prompts:
    lines.append(f"| {p['id']} | {p['type']} | {p['q'] if 'q' in p else p.get('prompt')} | " + " | ".join(mark(l, p) for l in LANES) + " |")
tot = []
for l in LANES:
    cat = [p for p in prompts if p["type"] == "category"]
    n = sum(1 for p in cat if cell[l][p["id"]].get("visible"))
    cit = sum(1 for s in cell[l].values() if s.get("citation"))
    den = sum(1 for s in cell[l].values() if s.get("denial"))
    acc = sum(1 for v in GRADE[l].values() if v == "A")
    tot.append(f"{l}: category {n}/16, branded accurate {acc}/4, real citation {cit}/20, denial {den}/20")
lines += ["", "Totals:", ""] + [f"- {t}" for t in tot]
(H / "baseline-2026-11-19.md").write_text("\n".join(lines) + "\n")
print("\n".join(tot))
