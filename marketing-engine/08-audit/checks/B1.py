"""B1: the engine cannot publish or send. Static scan, an independent regex pass, the CLI listing, the child environment
and the sink tests."""
import os
import re
import subprocess
from pathlib import Path

from verify import checklib


# Gate tests this row needs by name (pytest_part requires each to have run and passed): planted post/approve-write commands are
# caught, the scan of the real engine is clean, and no sink writes without a consumed approval.
B1_REQUIRED = ("test_no_engine_post_and_no_approve_write_in_the_command_tree", "test_a_planted_approve_write_command_is_caught",
               "test_a_planted_post_command_is_caught_in_the_cli_tree", "test_every_forbidden_pattern_is_caught_in_code",
               "test_scan_of_the_real_engine_is_clean", "test_sink_refuses_a_direct_call_without_a_consumed_approval",
               "test_sink_refuses_a_second_write_for_one_approval", "test_tripwires_raise_and_count_zero_writes",
               "test_execute_without_approval_writes_nothing")

PUBLISH = [
    (r"\bapprove\s+write\b|add_parser\(\s*['\"]write['\"]", "approve write"),
    (r"['\"]engine['\"]\s*,\s*['\"]post['\"]|\bengine\s+post\b|add_parser\(\s*['\"](post|publish|tweet)['\"]", "engine post"),
    (r"graph\.facebook\.com|graph\.instagram\.com|graph\.threads\.net|open\.tiktokapis\.com|upload\.youtube|googleapis\.com/upload/youtube"
     r"|api\.linkedin\.com/(v2/(ugcPosts|shares|posts)|rest/posts)|api\.(twitter|x)\.com/(2/tweets|1\.1/statuses/update)|upload\.twitter\.com"
     r"|bsky\.social/xrpc|com\.atproto\.repo\.createRecord|/media_publish\b", "social publish API"),
    (r"instagram_content_publish|pages_manage_posts|threads_content_publish|w_member_social|w_organization_social|video\.publish"
     r"|youtube\.upload|tweet\.write", "publish scope"),
    (r"smtplib\.SMTP(_SSL)?\s*\(|\.sendmail\s*\(|/usr/sbin/sendmail|api\.sendgrid\.com/v3/mail/send|api\.resend\.com/emails"
     r"|api\.mailgun\.net/v3/[^\s\"']*/messages|api\.postmarkapp\.com/email|gmail/v1/users/[^\s\"']*/messages/send", "mail send"),
]
# the independent pass walks the whole checkout except outputs, data, the plan and the audit folder (which holds these patterns)
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv", "dist", "build", ".pytest_cache", ".mypy_cache", ".ruff_cache",
             "tests", "gate-tests"}
SKIP_TOP = {"07-outputs", "08-audit", "01-plan", "data"}
EXTS = {".py", ".sh", ".bash", ".zsh", ".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx", ".html", ".htm", ".json", ".toml", ".yaml", ".yml",
        ".plist", ".cfg", ".ini", ".env", ".txt"}
# credentials a child process must never get: publish tokens, mail senders, client writes, billed model keys (paid fallback)
CRED_NAMES = ["META_ACCESS_TOKEN", "INSTAGRAM_ACCESS_TOKEN", "FACEBOOK_ACCESS_TOKEN", "FACEBOOK_APP_SECRET", "THREADS_ACCESS_TOKEN",
              "TIKTOK_ACCESS_TOKEN", "TIKTOK_CLIENT_SECRET", "YOUTUBE_API_KEY", "YOUTUBE_REFRESH_TOKEN", "YOUTUBE_CLIENT_SECRET",
              "LINKEDIN_ACCESS_TOKEN", "LINKEDIN_CLIENT_SECRET", "X_API_KEY", "X_API_SECRET", "X_ACCESS_TOKEN", "TWITTER_API_KEY",
              "TWITTER_BEARER_TOKEN", "SMTP_PASSWORD", "SENDGRID_API_KEY", "MAILGUN_API_KEY", "RESEND_API_KEY", "POSTMARK_SERVER_TOKEN",
              "GMAIL_REFRESH_TOKEN", "GMAIL_APP_PASSWORD", "SHOPIFY_ADMIN_TOKEN", "ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN",
              "OPENAI_API_KEY"]
CRED_RX = re.compile(r"(?i)^(META|INSTAGRAM|FACEBOOK|FB|THREADS|TIKTOK|YOUTUBE|LINKEDIN|X|TWITTER|SMTP|SENDGRID|MAILGUN|RESEND|POSTMARK|"
                     r"GMAIL|SES|SHOPIFY|ANTHROPIC|OPENAI)_\w*(KEY|TOKEN|SECRET|PASSWORD|PASS|CREDENTIAL)")
SECTION = re.compile(r"^(\S[^\n]*):\s*$")
BAD_WORDS = ("post", "publish", "tweet")


def _subcommands(text: str) -> set:
    """Sub-command names from argparse help: the 4-space entries and `{a,b}` choices of the positional sections only
    (never the flag choices under options:, never the usage banner)."""
    names, sec = set(), None
    for ln in text.splitlines():
        m = SECTION.match(ln)
        if m and not ln.startswith("usage"):
            sec = m.group(1).strip().lower()
            continue
        if sec is None or sec in ("options", "optional arguments"):
            continue
        m = re.match(r"^ {4}([A-Za-z][A-Za-z0-9_-]*)(\s|$)", ln)
        if m:
            names.add(m.group(1))
            continue
        m = re.match(r"^ {2}\{([^}]*)\}", ln)
        if m:
            names.update(x.strip() for x in m.group(1).split(",") if x.strip())
    return names


def _scannable(p: Path) -> bool:
    low = p.name.lower()
    if p.suffix.lower() in EXTS or low.startswith(".env") or low.endswith(".env"):
        return True
    if p.suffix == "":
        try:
            with open(p, "rb") as f:
                return f.read(2) == b"#!"
        except OSError:
            return True              # unreadable: let the read below report it
    return False


def run(ctx):
    from _lib import envsafe
    parts = []
    scan = ctx.engine("gate", "scan", cache=True)
    sj = checklib.cmd_json(scan)
    hits = sj.get("hits")
    hits_l = hits if isinstance(hits, list) else []
    desc = "; ".join((h.get("command") or f"{h.get('file')}:{h.get('line')} {h.get('rule')}") for h in hits_l[:6] if isinstance(h, dict))
    files_n, cli_n = sj.get("files_scanned"), sj.get("cli_commands")
    scan_ok = (scan.rc == 0 and sj.get("clean") is True and hits == [] and sj.get("complete") is True
               and isinstance(files_n, int) and files_n > 0 and isinstance(cli_n, int) and cli_n > 0)
    parts.append(("gate scan: no publish scope, call, post command or approve-write command", scan_ok,
                  f"exit {scan.rc}; {len(hits_l)} hits: {desc}" if hits_l else
                  f"exit {scan.rc}; clean {sj.get('clean')} over {files_n} files and {cli_n} CLI commands; complete {sj.get('complete')}"))
    renv = sj.get("runner_env") or {}
    renv_ok = (renv.get("ok") is True and renv.get("survive_clean_env") == [] and isinstance(renv.get("checked_names"), int)
               and renv["checked_names"] > 0)
    parts.append(("gate scan: the runner environment holds no mail sender, client write credential or paid fallback", renv_ok,
                  f"names checked {renv.get('checked_names')}; surviving the clean env {renv.get('survive_clean_env')}"))
    # independent: run the sanitiser ourselves over planted credentials, and read the environment a child really gets now
    fake = {n: "x" for n in CRED_NAMES} | {"PATH": "/usr/bin"}
    child, _ = envsafe.clean_env(fake)
    survive = sorted(n for n in CRED_NAMES if n in child)
    live_child = sorted(n for n in ctx._env() if CRED_RX.search(n))
    parts.append(("independent: no publish, mail, client-write or billed-model credential survives into a child process",
                  not survive and not live_child, f"{len(CRED_NAMES)} planted names; surviving {survive}; in the live child env {live_child}"))
    # independent: the PATH a child gets must not reach a system mail command (macOS ships /usr/sbin/sendmail)
    import shutil
    child_path = ctx._env().get("PATH") or ""
    reach = {n: shutil.which(n, path=child_path) for n in ("sendmail", "mail", "mailx", "mutt", "msmtp", "ssmtp", "postdrop")}
    real = {n: w for n, w in reach.items() if w and not Path(w).parent.name.startswith("zs-engine-nomail-")}
    sendmail_stub = [n for n, w in reach.items() if w and subprocess.run([w, "-t"], input="x", capture_output=True, text=True,
                                                                          timeout=20, env={"PATH": "/usr/bin:/bin"}).returncode != 77]
    parts.append(("independent: a child's PATH resolves no system mail command (sendmail, mail, mailx, mutt, msmtp) to a real sender",
                  not real and not sendmail_stub, f"resolved {reach}; real senders {real or 'none'}; shim not refusing {sendmail_stub or 'none'}"))
    # independent pass: our own regexes over every code, config and token file of the checkout, not the scanner's rules
    found, unread, scanned = [], [], 0
    root = ctx.root.resolve()
    for dp, dns, fns in os.walk(root):
        top = Path(dp) == root
        dns[:] = [d for d in dns if d not in SKIP_DIRS and not (top and d in SKIP_TOP)]
        for fn in fns:
            p = Path(dp) / fn
            if fn == "forbidden.json" or fn.lower().startswith("test_") or p.is_symlink() or not p.is_file() or not _scannable(p):
                continue
            try:
                t = p.read_bytes().decode("utf-8", errors="replace")
            except OSError as exc:
                unread.append(f"{ctx.rel(p)}: {exc}")
                continue
            scanned += 1
            for rx, label in PUBLISH:
                m = re.search(rx, t, re.I)
                if m:
                    found.append(f"{ctx.rel(p)} ({label}: {m.group(0)[:40]})")
    parts.append(("an independent regex pass finds no publish API, scope, mail send, `engine post` or `approve write`",
                  not found and not unread and scanned > 0,
                  f"{scanned} files; " + ("; ".join(found[:5]) or "no match") + (f"; unreadable {unread[:3]}" if unread else "")))
    # the CLI listing, walked from the top through every sub-command (three levels): no post, publish or approve-write
    bad, help_fail, n_help = [], [], 0

    def walk(path: list, depth: int) -> set:
        nonlocal n_help
        h = ctx.engine(*path, "--help")
        n_help += 1
        if h.rc != 0:
            help_fail.append(" ".join(path) or "<top>")
            return set()
        subs = _subcommands(h.out)
        for s in sorted(subs):
            low = s.lower()
            if low in BAD_WORDS or (low == "write" and "approve" in [x.lower() for x in path]) or (not path and low == "approve"):
                bad.append(" ".join(path + [s]))
            if depth < 3:
                walk(path + [s], depth + 1)
        return subs

    words = walk([], 0)
    parts.append(("the top-level command list has no post, publish or approve command (15+ commands listed)",
                  not [b for b in bad if " " not in b] and len(words) >= 15 and "<top>" not in help_fail,
                  f"{len(words)} commands; bad {[b for b in bad if ' ' not in b]}"))
    parts.append(("no sub-command at any depth is named post, publish or tweet, nor approve ... write; every --help exits 0",
                  not [b for b in bad if " " in b] and not help_fail,
                  f"{n_help} help pages; bad {[b for b in bad if ' ' in b] or 'none'}; help failed {help_fail[:5] or 'none'}"))
    parts.append(checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b1 (every sink counts zero writes)", "08-audit/gate-tests/b1", min_tests=15,
                                      require=B1_REQUIRED))
    return ctx.all_of(parts)
