#!/usr/bin/env python3
"""Patched mention metric for AEO audits (replaces the substring check in ZAB-6 run_baseline.py
and searchstack's `cited`).

The ZAB-6 fault (research/06-aeo-tools/README.md): a mention was a regex hit anywhere in the answer.
Three things made that wrong:
  1. Prompt echo. A branded prompt contains the name or domain, and the engine repeats it
     ("I have no information about zerosumsolutions.com"). That is not a mention.
  2. Denial. "I could not verify Zero Sum Solutions" names the brand but shows the engine does not know it.
  3. Loose aliases. The bare alias `\\bzero sum\\b` also matches "zero-sum game"; look-alike domains
     (zerosum.solutions) and longer domains (zerosumsolutions.com.au) must not count.

Rules now:
  * Split the answer into sentences. A sentence that carries a brand or domain hit is classed:
      denial  = it says the engine cannot find, verify, or recognise the business, or the site was inaccessible;
      echo    = it repeats a 5-word run of the prompt AND adds no fact (no digits, no verb of description is
                not tested; we only use the prompt-echo test when the same sentence is also a denial or a bare
                restatement under 12 words);
      content = anything else.
  * `named`  = at least one brand hit in a content sentence.
  * `url_listed` = the site's own domain appears as a link or bare domain in a content sentence
                   (word-bounded; a look-alike or longer host never matches).
  * `recognised` is for branded prompts: named or url_listed, with the above filters. Branded prompts never
    count toward the visibility rate, because the prompt supplied the name.
  * `visibility` = named on a non-branded prompt (the prompt holds no alias and no domain).
  * `workspace_leak` flags answers that quote the local agent's workspace or memory (the Codex lane did this
    on 2026-11-19: "Your workspace context associates the name with Devin Wiggins"). A leak never counts.
  * `lookalike` lists look-alike domains seen, for the report.
No LLM is used. Stdlib only.
"""
import re

DENIAL = re.compile(
    r"(?:\b(?:i|we)\s+(?:do\s*n[o']t|don[’']t|did\s*n[o']t|didn[’']t|could\s*n[o']t|couldn[’']t|can(?:not|[’']t|'t)|was\s*n[o']t|wasn[’']t|haven[’']t|have\s*n[o']t)\b"
    r"[^.!?\n]{0,60}\b(?:know|find|verify|confirm|recogni[sz]e|retrieve|access|locate|browse|have|see|identify|establish)\b"
    r"|\bno\s+(?:reliable|verified|public|confirmed|solid|independent)\s+(?:information|record|source|evidence|listing|data|pricing|price)"
    r"|\bnot\s+(?:familiar|aware)\b|\bunable\s+to\s+(?:verify|find|confirm|access|retrieve|locate)"
    r"|\binaccessible\b|\bcould\s*n[o']t\s+be\s+(?:verified|confirmed|found|reached|loaded)"
    r"|\bunverified\b|\bno\s+(?:matching|exact)\s+(?:result|match)"
    r"|\bsearches?\s+for\s+the\s+exact\s+name\s+returned\s+unrelated"
    # review fix 2026-11-19 (Sol, Carbon): "no evidence that X offers..." is a denial, not a mention
    r"|\bno\s+(?:evidence|record|indication|sign|mention)\s+(?:that|of)\b)", re.I)

# review fix 2026-11-19: a sentence that names the business only to warn against it is a mention, not a recommendation
WARN = re.compile(r"\b(?:avoid|skip|steer\s+clear\s+of|stay\s+away\s+from|not\s+recommend\w*|wouldn[’']?t\s+recommend"
                  r"|do\s*n[o']t\s+(?:use|hire|recommend|choose)|don[’']t\s+(?:use|hire|recommend|choose)|shut\s+down"
                  r"|out\s+of\s+business|scam\w*|complaints?\s+about)\b", re.I)
# review fix 2026-11-19: a sentence that restates the question ("You're asking what X offers") is an echo
ECHO_LEAD = re.compile(r"^\W*(?:you(?:[’']re|\s+are)\s+asking|you\s+asked|you\s+want\s+to\s+know|you[’']d\s+like\s+to\s+know"
                       r"|the\s+question\s+is|your\s+question\s+(?:is|about)|regarding\s+your\s+question)\b", re.I)

LEAK = re.compile(r"\b(?:your\s+workspace|workspace\s+context|your\s+(?:memory|memories|notes|local\s+files|project\s+files)"
                  r"|in\s+(?:your|the)\s+(?:repo|repository|codebase)|AGENTS\.md|CLAUDE\.md|zs-memory)\b", re.I)

SENT = re.compile(r"(?<=[.!?])[*_]*\s+|\n+")  # review fix: split after ".**" too


def words(s):
    return re.findall(r"[a-z0-9']+", s.lower())


def ngrams(ws, n):
    return {" ".join(ws[i:i + n]) for i in range(len(ws) - n + 1)}


def domain_re(domain):
    d = re.escape(domain.lower())
    # not preceded by a word char, dot or hyphen; not followed by a word char, hyphen or ".<letter>" (longer host)
    return re.compile(r"(?<![\w.\-@])(?:www\.)?" + d + r"(?![\w\-]|\.[a-z])", re.I)


def compile_site(cfg):
    """cfg: {name, aliases: [regex...], domain, lookalikes: [domain...], negative: [regex...]}"""
    aliases = [re.compile(a, re.I) for a in cfg["aliases"]]
    neg = [re.compile(n, re.I) for n in cfg.get("negative", [])]
    return {"cfg": cfg, "aliases": aliases, "domain": domain_re(cfg["domain"]), "neg": neg,
            "look": [domain_re(d) for d in cfg.get("lookalikes", [])]}


def brand_hit(site, sent):
    if any(n.search(sent) for n in site["neg"]):
        # the negative pattern covers the span (e.g. "zero-sum game"); remove it then test
        s2 = sent
        for n in site["neg"]:
            s2 = n.sub(" ", s2)
        sent = s2
    return any(a.search(sent) for a in site["aliases"])


NEG = re.compile(r"\b(?:not|no|never|neither|nor|isn[’']t|aren[’']t|doesn[’']t|don[’']t|cannot|can[’']t)\b", re.I)
DESC = re.compile(r"\b(?:is|are)\s+(?:a|an)\b|\boffers?\b|\bprovides?\b|\bbuilds?\b|\bspecializ\w+|\boperates?\b"
                  r"|\bpresents?\s+as\b|\b(?:appears|seems)\s+to\s+be\b|\b(?:run|owned)\s+by\b|\bdescribes?\s+itself|\bbased\s+in\b|\bcharges?\b|\bsells?\b|\bfounded\b", re.I)
MONEY = re.compile(r"\$\s?\d")


def sentence_class(site, sent, prompt_has_brand, p5):
    """Return (kind, is_fact) for a sentence that carries a brand or domain hit.
    kind: denial | echo | content. is_fact: it states something about the business (price, own-domain link, or a
    describing verb after the name)."""
    pos = [m.start() for a in site["aliases"] for m in [a.search(sent)] if m]
    dm = site["domain"].search(sent)
    if dm:
        pos.append(dm.start())
    first = min(pos) if pos else 0
    d = DENIAL.search(sent)
    tail = sent[first:]
    # a describing verb must follow the name closely and nothing negative may sit between them
    window = tail[:90] if not (d and d.start() > first) else tail[: min(90, d.start() - first)]
    desc = bool(DESC.search(window)) and not NEG.search(window[: DESC.search(window).start()])
    fact = bool(MONEY.search(sent)) or bool(re.search(site["domain"].pattern + r"/", sent, re.I)) or desc
    # review fix 2026-11-19: any denial in the sentence wins over a describing verb ("X is a name I could not
    # verify"); only a stated price keeps it as content (a link to the site can sit inside a denial)
    hard_fact = bool(MONEY.search(sent))
    if d and not hard_fact:
        return "denial", False
    sw = words(sent)
    if prompt_has_brand and (ECHO_LEAD.search(sent) or (len(sw) < 12 and (p5 & ngrams(sw, 5)))):
        return "echo", False
    if WARN.search(sent):
        return "warning", fact
    return "content", fact


def analyze(site, prompt, answer):
    p5 = ngrams(words(prompt), 5)
    prompt_has_brand = brand_hit(site, prompt) or bool(site["domain"].search(prompt))
    sents = [s.strip() for s in SENT.split(answer or "") if s.strip()]
    lookalike = []
    rows = []
    for s in sents:
        for lk, rx in zip(site["cfg"].get("lookalikes", []), site["look"]):
            if rx.search(s):
                lookalike.append(lk)
        b, d = brand_hit(site, s), bool(site["domain"].search(s))
        if not (b or d):
            continue
        kind, fact = sentence_class(site, s, prompt_has_brand, p5)
        rows.append({"kind": kind, "fact": fact, "brand": b, "domain": d, "leak": bool(LEAK.search(s))})
    # an answer that denies knowing the business only counts later mentions that state a fact
    denied = any(r["kind"] == "denial" for r in rows)
    named = url_listed = False
    warned = any(r["kind"] == "warning" and not r["leak"] for r in rows)
    for r in rows:
        if r["kind"] != "content" or r["leak"]:
            continue
        if denied and not r["fact"]:
            continue
        named = named or r["brand"]
        url_listed = url_listed or r["domain"]
    leak = bool(LEAK.search(answer or ""))
    recognised = bool(named or url_listed)
    return {"prompt_branded": prompt_has_brand, "named": named, "url_listed": url_listed,
            "recognised": recognised if prompt_has_brand else None,
            "visibility": (recognised if not prompt_has_brand else None),
            "denied_knowledge": denied, "warned_against": warned,
            "denial_sentences": sum(r["kind"] == "denial" for r in rows),
            "echo_sentences": sum(r["kind"] == "echo" for r in rows),
            "content_sentences": sum(r["kind"] == "content" for r in rows),
            "workspace_leak": leak, "lookalike": sorted(set(lookalike))}


def original_metric(answer):
    """The ZAB-6 metric, verbatim, for comparison."""
    brand = re.compile(r"zero[\s-]?sum\s+solutions|zerosumsolutions|\bzero sum\b", re.I)
    dom = re.compile(r"zerosumsolutions\.com", re.I)
    return {"brand_mention": bool(brand.search(answer or "")), "domain_cited": bool(dom.search(answer or ""))}


ZEROSUM = {"name": "Zero Sum Solutions", "domain": "zerosumsolutions.com",
           "aliases": [r"zero[\s\-]?sum\s+solutions", r"(?<![\w.\-@])zerosumsolutions(?![\w\-]|\.[a-z])", r"\bzerosum\s+solutions"],
           "lookalikes": ["zerosum.solutions", "zerosumsolutions.net", "zerosumsolutions.org"],
           "negative": [r"zero[\s\-]sum\s+(?:game|thinking|mindset|logic|bias|fallac\w+|situation|competition)"]}
