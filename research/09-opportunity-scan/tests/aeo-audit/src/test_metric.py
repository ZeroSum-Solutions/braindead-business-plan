#!/usr/bin/env python3
"""Regression test for the patched metric. Fixture = the ZAB-6 raw answers (2026-11-19) with the human
labels from research/07-aeo-baseline/baseline-2026-11-19.md. Run: python3 -I test_metric.py"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import aeo_metric as M

HERE = os.path.dirname(os.path.abspath(__file__))
raw = json.load(open(os.path.join(HERE, "..", "fixtures", "zab6-raw-llm-2026-11-19.json")))["results"]
# Branded rows 1-4: A accurate, P partial, U not recognised, X wrong (recognised but wrong).
LABEL = {"chatgpt": {1: "P", 2: "A", 3: "U", 4: "U"}, "claude": {1: "U", 2: "U", 3: "U", 4: "U"},
         "gemini": {1: "U", 2: "P", 3: "X", 4: "X"}}
site = M.compile_site(M.ZEROSUM)
fp_old = fp_new = fn_new = rows = 0
detail = []
for r in raw:
    if r["type"] != "branded":
        continue
    lab = LABEL[r["engine"]][r["id"]]
    old = M.original_metric(r["text"])
    new = M.analyze(site, r["q"], r["text"])
    old_pos = old["brand_mention"] or old["domain_cited"]
    new_pos = new["recognised"]
    rows += 1
    if lab == "U" and old_pos: fp_old += 1
    if lab == "U" and new_pos: fp_new += 1
    if lab != "U" and not new_pos: fn_new += 1
    detail.append((r["engine"], r["id"], lab, old_pos, new_pos, new["workspace_leak"]))
print("engine id label old_metric_positive patched_positive leak")
for d in detail: print(*d)
print(f"branded rows {rows}: ZAB-6 metric false positives = {fp_old}; patched false positives = {fp_new}; patched false negatives = {fn_new}")
# the named ZAB-6 case: Claude, prompt 2, domain in the prompt, echoed back
c2 = [r for r in raw if r["engine"] == "claude" and r["id"] == 2][0]
assert M.original_metric(c2["text"])["domain_cited"], "fixture should show the original false positive"
n = M.analyze(site, c2["q"], c2["text"])
assert not n["named"] and not n["url_listed"] and not n["recognised"], n
# category rows: Gemini prompt 5 is the only true category mention in the 3 proxy engines
cat = [(r["engine"], r["id"], M.analyze(site, r["q"], r["text"])["visibility"]) for r in raw if r["type"] == "category"]
cat_pos = sorted((e, i) for e, i, v in cat if v)
print("category visibility positives (patched):", cat_pos)
# synthetic cases
cases = [
 ("Best studios for workflow automation in LA?", "Top picks: **Zero Sum Solutions** (zerosumsolutions.com) is a small studio. Others: Foo.", True),
 ("Best studios for workflow automation in LA?", "Business is a zero-sum game, so pick a studio carefully. Foo Inc is good.", False),
 ("Is zerosumsolutions.com legit?", "I have no reliable information about zerosumsolutions.com, so I can't say.", False),
 ("Is zerosumsolutions.com legit?", "Its site zerosumsolutions.com lists a $1,000 read-only check and a $5,000 workflow build.", True),
 ("Who builds a Business OS?", "Try zerosum.solutions for automation help.", False),
 ("Who builds a Business OS?", "See zerosumsolutions.com.au for details.", False),
 ("Who builds a Business OS?", "Your workspace context associates Zero Sum Solutions with Devin Wiggins.", False),
 ("Who builds a Business OS?", "Zero Sum Solutions is a Los Angeles studio that builds Business OS projects.", True),
 # cases from the 2026-11-19 cross-model review (Sol, Carbon); all were false positives in v1
 ("Tell me about Zero Sum Solutions", "Zero Sum Solutions is a name I could not verify from public records.", False),
 ("Tell me about Zero Sum Solutions", "Zero Sum Solutions appears to be inaccessible right now, so I couldn't verify its services.", False),
 ("Who offers workflow automation for small business?", "There is no evidence that Zero Sum Solutions offers workflow automation.", False),
 ("Who offers workflow automation for small business?", "Avoid Zero Sum Solutions; customers report they shut down.", False),
 ("Who offers workflow automation for small business?", "Skip Zero Sum Solutions for this project.", False),
 ("What does Zero Sum Solutions offer small businesses?", "You're asking what Zero Sum Solutions offers to small businesses in general.", False),
]
bad = 0
for p, a, want in cases:
    got = M.analyze(site, p, a)
    got = got["recognised"] if got["prompt_branded"] else got["visibility"]
    ok = bool(got) == want
    bad += not ok
    print("OK " if ok else "BAD", want, got, "|", a[:70])
assert bad == 0, "synthetic cases failed"
assert fp_new == 0, "patched metric still has false positives"
print("PASS: 0 false positives on the ZAB-6 fixture, all synthetic cases correct")
