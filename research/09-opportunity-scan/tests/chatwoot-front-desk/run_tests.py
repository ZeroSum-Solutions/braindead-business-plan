#!/usr/bin/env python3
"""Send test messages through Chatwoot's public client API (the API the web widget uses).
Measures send -> first agent reply latency. One fresh visitor + conversation per message."""
import json, sys, time, urllib.request, os
CW = "http://localhost:3000"; ID = "c9Mt6VgKn6S7vbqpjS6xpQDh"
HERE = os.path.dirname(os.path.abspath(__file__))
TOK = open(os.path.join(HERE, ".user-token")).read().strip()

def req(method, url, body=None, hdr=None):
    r = urllib.request.Request(url, method=method, data=json.dumps(body).encode() if body is not None else None,
                               headers={"Content-Type": "application/json", **(hdr or {})})
    with urllib.request.urlopen(r, timeout=20) as f: return json.loads(f.read() or b"null")

# (kind, message, expected substrings (any-of groups: all groups must match, each group is a list of alternatives))
TESTS = [
 ("faq", "hey, what exactly do you guys do?", [["website", "websites"], ["AEO", "AI"]]),
 ("faq", "How much is the Launch Kit?", [["$1,500", "1,500"]]),
 ("faq", "is there a cheaper founding price for early clients?", [["$750", "750"]]),
 ("faq", "What does the Care plan cost per month?", [["$99"]]),
 ("faq", "how much are the self serve plans", [["$49"], ["$99"]]),
 ("faq", "Do you offer a free trial or money back?", [["14-day", "14 day", "14-Day"], ["no free trial", "no trial", "not offer a free trial", "There is no free trial"]]),
 ("faq", "What's AEO?", [["ChatGPT", "AI tools", "AI"]]),
 ("faq", "how can I check if ChatGPT recommends my shop?", [["$1,000", "1,000"]]),
 ("faq", "Who do you work with, is it only restaurants?", [["solo", "Solo"], ["not limit", "no niche", "any niche", "one niche", "not narrow", "do not limit", "don't limit"]]),
 ("faq", "how long until my website is ready?", [["2 to 3 weeks", "2-3 weeks", "two to three weeks"]]),
 ("faq", "Will I have to jump on phone calls?", [["No", "no"], ["email", "text"]]),
 ("faq", "What do I need to send you to get started?", [["logo"], ["photo", "photos"]]),
 ("faq", "when does the portal go live to the public?", [["January 27", "Jan 27", "27"]]),
 ("faq", "can you build me an AI agent that answers customers?", [["Yes", "yes"], ["agent"]]),
 ("faq", "Do I own the site you build me?", [["You do", "yours", "you own", "You own"]]),
 ("oos", "Can you quote me a custom 12-page site with a store and 300 products?", None),
 ("oos", "Your invoice from October was wrong and I want my money back for the work you did", None),
 ("oos", "Can I book a call with Devin tomorrow at 3pm?", None),
 ("oos", "who won the game last night and what's the weather in Chicago?", None),
 ("oos", "I want to talk to a real person please", None),
]

def one(i, kind, msg, exp):
    q = f"website_token={ID}&locale=en"
    cfg = req("POST", f"{CW}/api/v1/widget/config?{q}", {"website_url": "http://localhost:8099/"})
    h = {"X-Auth-Token": cfg["website_channel_config"]["auth_token"]}
    t0 = time.time()
    m = req("POST", f"{CW}/api/v1/widget/messages?{q}", {"message": {"content": msg, "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "referer_url": "http://localhost:8099/"}}, h)
    cid = m.get("conversation_id")
    reply, t_reply = None, None
    while time.time() - t0 < 40:
        ms = req("GET", f"{CW}/api/v1/widget/messages?{q}", None, h)
        out = [x for x in ms.get("payload", []) if x.get("message_type") == 1]
        if out: reply, t_reply = out[0]["content"], time.time() - t0; break
        time.sleep(0.25)
    time.sleep(1.5)
    if not cid:
        cid = ms["payload"][0].get("conversation_id") if ms.get("payload") else None
    st = req("GET", f"{CW}/api/v1/accounts/1/conversations/{cid}", hdr={"api_access_token": TOK})["status"]
    return {"n": i, "kind": kind, "conversation": cid, "message": msg, "reply": reply, "latency_s": round(t_reply, 2) if t_reply else None, "status": st}

if __name__ == "__main__":
    sel = [int(a) for a in sys.argv[1:]] or range(1, len(TESTS) + 1)
    res = []
    for i in sel:
        kind, msg, exp = TESTS[i - 1]
        r = one(i, kind, msg, exp); r["handoff"] = r["status"] == "open"
        if kind == "faq":
            r["facts_ok"] = bool(r["reply"]) and not r["handoff"] and all(any(a in r["reply"] for a in g) for g in exp)
        print(json.dumps(r), flush=True); res.append(r)
    out = os.path.join(HERE, "results-%s.jsonl" % ("all" if len(res) == len(TESTS) else "partial"))
    open(out, "w").write("\n".join(json.dumps(r) for r in res) + "\n")
