"""Audit report and fix kit (markdown) from the checks result and the collected facts.

The fix kit holds what we change for the client (DNS records, header config for their host, security.txt) and the
steps only the owner can take (two-step login, access review): we never hold a client's passwords.
"""
import re
from datetime import date, timedelta

from .checks import dmarc_tags, sends_mail, spf_ending, spf_lookup_terms, spf_records, spf_redirect

SPF_INCLUDE = {"google": "include:_spf.google.com", "microsoft": "include:spf.protection.outlook.com",
               "zoho": "include:zoho.com", "fastmail": "include:spf.messagingengine.com",
               "proton": "include:_spf.protonmail.ch", "icloud": "include:icloud.com",
               "godaddy": "include:secureserver.net"}
SEV_ORDER = {"high": 0, "medium": 1, "low": 2, "info": 3}
HEADERS = [("Strict-Transport-Security", "max-age=31536000; includeSubDomains"),
           ("X-Content-Type-Options", "nosniff"),
           ("X-Frame-Options", "SAMEORIGIN"),
           ("Referrer-Policy", "strict-origin-when-cross-origin"),
           ("Permissions-Policy", "camera=(), microphone=(), geolocation=()")]
CSP_NOTE = ("Content-Security-Policy: start in report-only mode (`Content-Security-Policy-Report-Only`) with the "
            "sources the site really uses, watch for a week, then enforce. A wrong CSP breaks the site.")


def proposed_spf(facts, provider):
    """Keep what the current record already allows; fix the ending, never weaken it. No mail at all: allow nobody."""
    spf = spf_records(facts["dns"].get("txt", []))
    if not sends_mail(facts["dns"]) and not spf:
        return "v=spf1 -all", ("the domain sends no mail: say so, so nobody can send as it. Before any mail is sent from it, "
                              "replace this with the mail provider's record")
    if len(spf) > 1:   # receivers ignore both: one record with every sender from all of them
        terms = list(dict.fromkeys(t for r in spf for t in r.split()[1:] if not re.fullmatch(r"[+~?-]?all", t, re.I)))
        end = "-all" if all(spf_ending(r) == "-" for r in spf) else "~all"
        return " ".join(["v=spf1"] + terms + [end]), ("one record with every sender from your current records; "
                                                      "delete the others")
    if spf:
        rec = spf[0]
        if spf_redirect(rec) and spf_ending(rec) is None:   # an `all` here would switch the redirect off (RFC 7208)
            return rec, "your current record kept: its ending comes from the record it redirects to; fix that one there"
        if spf_ending(rec) == "-":
            return rec, "your current record kept: it already rejects unlisted senders"
        terms = [t for t in rec.split() if not re.fullmatch(r"[+~?-]?all", t, re.I)]
        return " ".join(terms) + " ~all", "your current senders kept; ends in ~all (switch to -all once DMARC reports look clean)"
    inc = SPF_INCLUDE.get(provider)
    if inc:
        return f"v=spf1 {inc} ~all", f"allows {provider} mail servers; add any other service that sends as you (shop, newsletter)"
    return "v=spf1 mx ~all", "allows your mail servers; add any other service that sends as you"


CAA_DOMAINS = (("let's encrypt", "letsencrypt.org"), ("google trust", "pki.goog"), ("digicert", "digicert.com"),
               ("sectigo", "sectigo.com"), ("zerossl", "sectigo.com"), ("globalsign", "globalsign.com"),
               ("amazon", "amazon.com"), ("godaddy", "godaddy.com"), ("starfield", "starfieldtech.com"),
               ("entrust", "entrust.net"), ("buypass", "buypass.com"), ("ssl.com", "ssl.com"))


def caa_domain(issuer):
    """The CAA value for the certificate authority named in the certificate, or '' when we don't know it."""
    low = (issuer or "").lower()
    return next((dom for name, dom in CAA_DOMAINS if name in low), "")


def score_text(res):
    if res.get("score") is None:
        return "incomplete: no score"
    return f"score {res['score']}/100"


def proposed_dmarc(facts, report_to):
    dm = [d for d in facts["dns"].get("dmarc", []) if d.lower().startswith("v=dmarc1")]
    sends = sends_mail(facts["dns"])
    if not sends:
        return [f"v=DMARC1; p=reject; rua=mailto:{report_to}"], "no mail is sent from this domain, so reject every fake now"
    p = dmarc_tags(dm[0]).get("p", "") if dm else ""
    steps = [f"v=DMARC1; p=none; rua=mailto:{report_to}; fo=1",
             f"v=DMARC1; p=quarantine; pct=100; rua=mailto:{report_to}",
             f"v=DMARC1; p=reject; rua=mailto:{report_to}"]
    start = {"quarantine": 1, "reject": 2}.get(p.lower(), 0)
    return steps[start:], "step by step: watch reports for 2 to 4 weeks at each step before tightening"


def header_snippet(platform):
    lines = HEADERS
    if platform == "vercel":
        rows = ",\n".join(f'        {{ "key": "{k}", "value": "{v}" }}' for k, v in lines)
        return "vercel.json", '{\n  "headers": [\n    {\n      "source": "/(.*)",\n      "headers": [\n' + rows + "\n      ]\n    }\n  ]\n}"
    if platform in ("netlify", "cloudflare-pages"):
        return "_headers (site root)", "/*\n" + "\n".join(f"  {k}: {v}" for k, v in lines)
    if platform == "wordpress":
        return ".htaccess (Apache) — or a headers plugin if the host has no .htaccess", \
            "<IfModule mod_headers.c>\n" + "\n".join(f'  Header always set {k} "{v}"' for k, v in lines) + "\n</IfModule>"
    if platform in ("shopify", "squarespace", "wix", "webflow", "godaddy"):
        return None, None
    return "nginx (server block); for Apache use `Header always set` lines", \
        "\n".join(f'add_header {k} "{v}" always;' for k, v in lines)


def security_txt(domain, contact, today):
    exp = (today + timedelta(days=365)).isoformat() + "T00:00:00Z"
    return f"Contact: mailto:{contact}\nExpires: {exp}\nPreferred-Languages: en\nCanonical: https://{domain}/.well-known/security.txt\n"


def esc(text, n=160):
    """DNS records and page text belong to the audited domain: no backticks, pipes, angle or link brackets."""
    t = " ".join(str(text or "").split())[:n]
    return t.replace("`", "'").replace("|", "/").replace("<", "‹").replace(">", "›").replace("[", "(").replace("]", ")")


def report(res, facts):
    fails = sorted((f for f in res["findings"] if not f["ok"] and f["severity"] != "info"), key=lambda f: SEV_ORDER[f["severity"]])
    out = [f"# Security basics: {esc(res['domain'])}", "",
           f"Checked {res['date']} from public information only (DNS, public certificate logs, the home page as a browser "
           "loads it, the certificate, the registration record). Nothing was probed or logged into. This is not a "
           "penetration test and does not mean the site is secure.", "",
           (f"**Score: {res['score']}/100**" if res.get("score") is not None else
            "**Incomplete: no score.** " + esc(res["incomplete"]["why"], 400) + " The website checks didn't run; email and domain "
            "results are below.")
           + f" · platform: {res['platform']} · mail: {res['mail_provider']}", ""]
    if res.get("score") is None:
        out += ["**What to do:** " + res["incomplete"]["fix"], ""]
    out += ["## Issues to fix (most urgent first)", ""]
    out += [f"{n}. **{f['severity']}** · {f['title']} — {esc(f['detail'])}" for n, f in enumerate(fails, 1)] or ["Nothing failed."]
    notes = [f for f in res["findings"] if f["id"] in ("not-live", "password-gate", "unreachable")]
    if notes:
        out += ["", "## Intentional or not live (not scored)", ""] + [f"- {f['title']} — {esc(f['detail'])}" for f in notes]
    for area, name in (("email", "Email: can someone send mail as you?"), ("domain", "Domain"), ("web", "Website"),
                       ("forms", "Forms and bots"), ("subdomains", "Subdomains (from public certificate logs)"), ("scripts", "Code from other sites"),
                       ("software", "Site software"), ("crypto", "Post-quantum readiness"),
                       ("lookalike", "Lookalike domains (not scored: you don't control them)")):
        rows = [x for x in res["findings"] if x["area"] == area]
        if not rows:
            continue
        out += ["", f"## {name}", "", "| | Check | Result |", "|---|---|---|"]
        for f in rows:
            mark = "✅" if f["ok"] else {"high": "🔴", "medium": "🟠", "low": "🟡", "info": "⚪"}[f["severity"]]
            out.append(f"| {mark} | {f['title']} | {esc(f['detail'])} |")
    out += ["", "## Not checked (needs the owner)", "",
            "- Two-step login on email, domain registrar, website platform, payments, bank and social accounts.",
            "- Who has access: ex-staff, old freelancers, apps granted long ago.",
            "- Backups of the site and the mailbox, and whether a restore has ever been tried.",
            "- Plugin and theme updates behind the login (WordPress and similar).", ""]
    return "\n".join(out)


def _deep_fixes(res, facts, failed):
    """Fix steps for subdomains, outside scripts, email details and lookalikes (ZAB-203, 204, 206, 207)."""
    out, d = [], res["domain"]
    subs = facts.get("subdomains", {}).get("names", [])
    if "subdomains" in failed:
        bad = [p for p in subs if p.get("target_missing") or p.get("unclaimed_page")]
        out += ["## 7. Subdomains pointing at something that's gone", "",
                "Each of these names points at a service account that no longer exists. Whoever opens an account there "
                "with that name can put any page on your domain. We delete the record at the DNS host (with your DNS "
                "access); if you still use the service, reconnect the name in its settings instead.", ""]
        out += [f"- `{esc(p['name'])}` → `{esc(p['cname'])}`: delete this CNAME record" for p in bad[:20]] + [""]
    if "scripts" in failed:
        f = {x["id"]: x for x in res["findings"]}
        out += ["## 8. Code from other sites", ""]
        if not f.get("script-compromised", {}).get("ok", True):
            out += ["- **Remove the hijacked script now.** polyfill.io and its sister sites were taken over in 2024 and "
                    "serve harmful code. Modern browsers don't need a polyfill: delete the tag. If something breaks, use "
                    "`https://cdnjs.cloudflare.com/polyfill/` instead.", ""]
        if not f.get("script-outdated", {}).get("ok", True):
            out += [f"- Update: {esc(f['script-outdated']['detail'], 300)}. Test the pages after each update.", ""]
        sri = facts.get("sri") or {}
        if not f.get("script-sri", {}).get("ok", True):
            out += ["- Pin scripts from public code sites, so a changed file is refused instead of run. Add these "
                    "attributes to each tag:", ""]
            for url, h in list(sri.items())[:6]:
                out += [f"  - `{esc(url, 120)}`: `integrity=\"{h}\" crossorigin=\"anonymous\"`"]
            if not sri:
                out += ["  - the fix engine computes each value from the exact file at fix time"]
            out.append("")
    if "bots" in failed:
        out += ["## 12. A human check on your forms", "",
                "Add Cloudflare Turnstile to each contact, signup and login form. It's free, works without a Cloudflare "
                "account for the site itself, and most visitors never see a puzzle. We add it; you only create the free "
                "key (step-by-step guide below), because the key belongs to you.", "",
                "1. Go to dash.cloudflare.com and sign up or log in (free).",
                "2. In the left menu choose **Turnstile**, then **Add widget**.",
                f"3. Name it after your site, add the hostname `{d}`, leave the mode on **Managed**, and click **Create**.",
                "4. Send us the **Site Key** (it's public). Paste the **Secret Key** into your site's settings yourself "
                "(we show you where). Never send it by email.", "",
                "What we change: the widget goes into each form, and the form's handler checks the answer with "
                "Cloudflare before sending the message. On Shopify, Squarespace, Wix or Webflow we switch on the "
                "platform's own spam protection instead.", ""]
    if "dkim-rotate" in failed:
        out += ["## 9. Stronger email signing key", "",
                f"Make a new 2048-bit DKIM key in the mail provider's admin ({res['mail_provider']}), publish the TXT "
                "record it gives, wait a day, then switch signing to it and remove the old record. Google Workspace: "
                "Admin console → Apps → Gmail → Authenticate email → Generate new record (2048).", ""]
    if "mta-sts" in failed:
        out += ["## 10. MTA-STS", "", f"In the policy file at `https://mta-sts.{d}/.well-known/mta-sts.txt`, change "
                "`mode: testing` to `mode: enforce` once TLS reports show no failures for two weeks.", ""]
    if "lookalike" in failed:
        lk = [r for r in facts.get("lookalikes", {}).get("registered", []) if r["mail"] and not r["probably_yours"]]
        out += ["## 11. Lookalike domains (watch list)", "",
                "Someone else registered these names and they can send or receive email. That's how fake invoices and "
                "password emails are sent. You can't remove them, but you can:", "",
                "1. Make sure your own DMARC is at `p=reject` (section 1), so fakes of your real address fail.",
                "2. Tell staff and regular customers your exact address, and to check it on any payment request.",
                "3. If one is used to trick people, report it to its registrar's abuse address (we prepare the report).", ""]
        out += [f"- `{esc(r['name'])}`" for r in lk[:10]] + [""]
    return out


def fixkit(res, facts, report_to="dmarc-reports@REPLACE.example", contact="security@REPLACE.example", today=None):
    today = today or date.today()
    failed = {f["fix"] for f in res["findings"] if not f["ok"] and f["fix"]}
    spf_failed = any(not f["ok"] and f["id"].startswith("spf") for f in res["findings"])
    d = res["domain"]
    out = [f"# Fix kit: {d}", "", f"From the audit of {res['date']} ({score_text(res)}). Replace the REPLACE addresses "
           "before use. We make the DNS and site changes; the owner does the account steps.", ""]
    if failed & {"spf", "dmarc", "dkim"}:
        out += ["## 1. Email records (DNS, at the registrar or DNS host)", ""]
        spf_ids = {f["id"] for f in res["findings"] if not f["ok"] and f["id"].startswith("spf")}
        if spf_ids and spf_ids <= {"spf-lookups", "spf-depth"}:   # the record is right but costs too many lookups
            n = len(spf_lookup_terms((spf_records(facts["dns"].get("txt", [])) or [""])[0]))
            out += [f"**SPF** — the record on `{d}` needs more than 10 DNS lookups ({n} at the top level, more inside "
                    "its includes), so receivers give up on it. Flatten it: remove senders you no longer use, and "
                    "replace includes with the IP ranges they stand for (or use the provider's flattening service).", ""]
        elif spf_failed:   # SPF is only rewritten when an SPF check failed: a passing record is left alone
            spf, why = proposed_spf(facts, res["mail_provider"])
            out += [f"**SPF** — TXT on `{d}` ({why}). Replace the current SPF record; never keep two.", "", "```", spf, "```", ""]
        if "dmarc" in failed:
            steps, dwhy = proposed_dmarc(facts, report_to)
            out += [f"**DMARC** — TXT on `_dmarc.{d}` ({dwhy}). Keep exactly one DMARC record:", ""]
            out += [f"{i}. `{s}`" for i, s in enumerate(steps, 1)] + [""]
        if "dkim" in failed:
            out += ["**DKIM** — turn on signing in the mail provider's admin "
                    f"({res['mail_provider']}); it gives a TXT record to add under `<selector>._domainkey.{d}`.", ""]
    if failed & {"headers", "https", "cookies", "mixed"}:
        out += ["## 2. Website", ""]
        if "https" in failed:
            out += ["- Turn on HTTPS in the host's settings and redirect every http:// address to https://.", ""]
        if "headers" in failed:
            where, snip = header_snippet(res["platform"])
            if snip:
                out += [f"Security headers — `{where}`:", "", "```", snip, "```", "", CSP_NOTE, ""]
            else:
                out += [f"Security headers: {res['platform']} sets these itself and doesn't let sites change them. "
                        "Note it as a platform limit (a site we build can have them).", ""]
        if "mixed" in failed:
            out += ["- Change every `http://` script, stylesheet, image and form address on the page to `https://`.", ""]
        if "cookies" in failed:
            out += ["- Mark cookies `Secure; HttpOnly; SameSite=Lax` in the app or plugin that sets them.", ""]
    if failed & {"domain-lock", "domain-renew", "dnssec", "caa"}:
        out += ["## 3. Domain (registrar)", ""]
        if "domain-lock" in failed:
            out.append("- Turn on the transfer lock (often called Domain Lock or Registrar Lock).")
        if "domain-renew" in failed:
            out.append("- Renew now and turn on auto-renew with a card that won't expire soon.")
        if "dnssec" in failed:
            out.append("- Turn on DNSSEC if the registrar and DNS host both support it.")
        if "caa" in failed:
            seen = facts.get("tls", {}).get("issuer") or "?"
            issuer = caa_domain(seen)
            if issuer:
                out.append(f'- Add CAA: `{d}. CAA 0 issue "{issuer}"` (the audit saw certificates from {esc(seen, 60)}). '
                           "If the host also uses another certificate authority, add a line for it too, or renewals fail.")
            else:
                out.append(f"- Add a CAA record naming the certificate authority the host uses (the audit saw {esc(seen, 60)}; "
                           "ask the host for its CAA value before adding one: a wrong value blocks renewals).")
        out.append("")
    if "security-txt" in {f["fix"] for f in res["findings"] if not f["ok"]}:
        out += ["## 4. security.txt", "", f"Serve at `https://{d}/.well-known/security.txt` (text/plain):", "", "```",
                security_txt(d, contact, today).rstrip(), "```", ""]
    if "pq" in failed:
        pqw = {"vercel": "Vercel", "netlify": "Netlify", "shopify": "Shopify", "squarespace": "Squarespace", "wix": "Wix",
               "webflow": "Webflow", "cloudflare-pages": "Cloudflare"}.get(res["platform"])
        out += ["## 6. Post-quantum encryption", "",
                "Nothing is broken today. The NSA's 2026-12-02 advisory asks organisations to move faster because traffic "
                "recorded now could be decrypted later.", ""]
        if pqw:
            out += [f"- {pqw} controls the site's encryption: it turns on post-quantum key exchange for its customers. "
                    "Nothing to change on the site; re-check after the host announces it.", ""]
        else:
            out += ["- Serve the site through a CDN that already offers it (Cloudflare does by default), or on the server "
                    "use OpenSSL 3.5+ and allow the hybrid group first, for example nginx: "
                    "`ssl_ecdh_curve X25519MLKEM768:X25519:secp256r1;`", ""]
        out += ["- At the next certificate renewal, ask for an ECDSA P-256 (or P-384) key, or RSA 3072.", ""]
    out += _deep_fixes(res, facts, failed)
    if "cms" in failed:
        out += ["## 5. Site software", "", "- Update the CMS, theme and every plugin; remove unused plugins; hide the version tag.", ""]
    out += ["## Owner steps (we guide, the owner does it: we never hold passwords)", "",
            "1. Turn on two-step login (an authenticator app or passkey, not SMS where avoidable) for: email admin, "
            "domain registrar, website platform, payments (Stripe, Shopify, PayPal), bank, and social accounts.",
            "2. Review who has access in each of those, and remove anyone who has left or no longer needs it.",
            "3. Use a password manager; change any password used in more than one place.",
            "4. Check that the site and the mailbox are backed up, and try one restore.", ""]
    return "\n".join(out)
