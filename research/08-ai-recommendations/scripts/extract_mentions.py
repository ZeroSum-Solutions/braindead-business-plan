#!/usr/bin/env python3
"""Turn each raw answer into structured mentions: which businesses were recommended, in what order.

Uses Claude Haiku 5.5 through the `claude` CLI (Max OAuth, no billed API) with a JSON schema.
Output: data/mentions.jsonl  (one row per business mention) and data/extraction/<engine>/<id>.json (cache).
"""
import json, subprocess, sys, tempfile, concurrent.futures as cf
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
SCHEMA = {"type": "object", "properties": {"businesses": {"type": "array", "items": {"type": "object", "properties": {
    "name": {"type": "string"}, "domain": {"type": "string", "description": "own website domain, no scheme, no www; empty if none given"},
    "rank": {"type": "integer", "description": "1-based position in the answer's recommendation order"},
    "kind": {"type": "string", "enum": ["solo_or_small_business", "larger_company_or_marketplace", "directory_or_publication", "other"]},
    "location": {"type": "string"}}, "required": ["name", "domain", "rank", "kind", "location"]}}}, "required": ["businesses"]}
WORK = Path(tempfile.mkdtemp(prefix="zab50-extract-"))


def extract(path):
    rec = json.loads(path.read_text())
    cache = DATA / "extraction" / rec["engine"] / path.name
    if cache.exists():
        return json.loads(cache.read_text())
    prompt = ("Below is an AI assistant's answer to a buyer question. List every business it RECOMMENDS to hire or buy from, "
              "in the order given. Do not list sources it merely cites (magazines, directories) as recommendations; "
              "give those kind=directory_or_publication only if they are named as a place to look. "
              "Use the business's own website domain from the answer's links.\n\nQUESTION: " + rec["prompt"] +
              "\n\nANSWER:\n" + rec["answer"])
    p = subprocess.run(["claude", "-p", "--model", "claude-haiku-5-5", "--output-format", "json", "--json-schema", json.dumps(SCHEMA), prompt],
                       cwd=WORK, capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=300)
    try:
        out = json.loads(p.stdout)
        data = out.get("structured_output") or json.loads(out["result"])
    except Exception as e:
        return {"error": repr(e), "raw": p.stdout[-300:], "businesses": []}
    cache.parent.mkdir(parents=True, exist_ok=True)
    cache.write_text(json.dumps(data, indent=1, ensure_ascii=False))
    return data


def norm(d):
    d = (d or "").strip().lower()
    if "//" in d: d = urlparse(d).netloc
    return d.removeprefix("www.").split("/")[0]


def main():
    files = sorted((DATA / "raw").glob("*/*.json"))
    with cf.ThreadPoolExecutor(8) as ex:
        results = list(ex.map(extract, files))
    n = 0
    with open(DATA / "mentions.jsonl", "w") as f:
        for path, res in zip(files, results):
            rec = json.loads(path.read_text())
            for b in res.get("businesses", []):
                f.write(json.dumps({"prompt_id": rec["prompt_id"], "category": rec["category"], "city": rec["city"],
                                    "engine": rec["engine"], "name": b["name"], "domain": norm(b["domain"]),
                                    "rank": b["rank"], "kind": b["kind"], "location": b["location"]}, ensure_ascii=False) + "\n")
                n += 1
    print("mentions:", n)


if __name__ == "__main__":
    main()
