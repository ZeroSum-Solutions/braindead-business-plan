#!/usr/bin/env python3
"""apply_fixes2.py: round 2 fixes, from the Sol re-audit of v2 (review/*.sol2.jsonl). Runs on work/v2-pre/*.html after apply_fixes.py.
Also removes apostrophes from meta descriptions (aeo.js 0.0.16 cuts a description at the first apostrophe)."""
import re
P = "work/v2-pre/"
R = {
 "vs-efficientscale": [
  ("F2-ES-1","Zero Sum and EfficientScale both work in Los Angeles. See how their process, pricing terms and fit compare, with facts about EfficientScale dated 19 Nov 2026.",
             "Zero Sum is based in Los Angeles. The EfficientScale home page title names Los Angeles. Compare process, pricing terms and fit, with facts dated 19 Nov 2026."),
  ("F2-ES-2","EfficientScale sells broader consulting:","EfficientScale lists broader consulting:"),
  ("F2-ES-3","Its pages list no prices.","No price figure appears on its home, FAQ or About pages."),
  ("F2-ES-4","If your tools allow outside access, a $1,000 read-only check follows, with a written go or no-go and a fixed quote.","A $1,000 read-only check follows. It finds out whether your tools allow outside access, and ends with a written go or no-go and a fixed quote."),
  ("F2-ES-5","EfficientScale looks like a fit for owners who want wider consulting than one workflow:","EfficientScale advertises wider consulting than one workflow, which may suit owners who want:"),
  ("F2-ES-6","We do not know how EfficientScale hands over its work, so ask it for the details before you decide.","Its pages mention training and documentation. Ask EfficientScale about ownership, export and handover terms before you decide."),
  ("F2-ES-7","Sources for Zero Sum facts: ","Sources for Zero Sum facts (with its own fact sheet): "),
  ("F2-ES-8"," and we will correct it."," with the correction."),
 ],
 "vs-elevate-operations": [
  ("F2-EL-1","These are two different kinds of help.","The two descriptions do not match."),
  ("F2-EL-2","One is a single fix with a test. The other, as described, is broader operations help.","Zero Sum starts with one tested workflow. The AI answer describes broader operations help."),
  ("F2-EL-3","The $1,000 check counts toward the build, and you can stop after it.","The $1,000 check counts toward the build. If your software blocks access, the work stops there."),
  ("F2-EL-4"," and we will fix it."," with the correction."),
 ],
 "vs-evenbuilt": [
  ("F2-EV-1","Zero Sum also builds dashboards and small apps, but only after a first workflow, and each one is quoted and tested as its own milestone.","Zero Sum lists dashboards and single-purpose apps as later milestones after a first workflow, and each one is quoted and tested on its own."),
  ("F2-EV-2","Zero Sum vs Evenbuilt: Zero Sum's published services and process next to an unverified AI description of Evenbuilt, with the limits of our 19 Nov 2026 check.",
             "Zero Sum vs Evenbuilt: the published services and process of Zero Sum next to an unverified AI description of Evenbuilt, with the limits of a 19 Nov 2026 check."),
 ],
 "faq-jewelers": [],
}
for slug, rules in R.items():
    t = open(f"{P}{slug}.html").read()
    for fid, old, new in rules:
        c = t.count(old)
        if c == 0: print("MISS", slug, fid, old[:60]); continue
        t = t.replace(old, new)
    open(f"{P}{slug}.html", "w").write(t)
    print(slug, "ok", len(rules))
