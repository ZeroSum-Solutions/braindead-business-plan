#!/usr/bin/env python3
"""A fake zs-google-budget for loopback tests. Every call is appended to $FAKE_BUDGET_LOG as one JSON line with a wall-clock
start and end time. $FAKE_BUDGET_TAKE_SLEEP delays each `take`; $FAKE_BUDGET_TAKE_EXIT_AT=<n>:<code> makes take number n
exit with <code>; $FAKE_BUDGET_SIGTERM_ON_STATUS=1 sends SIGTERM to the caller during `status`; $FAKE_BUDGET_COOLDOWN=1 makes
`status` report a cool-down that has not ended."""
import datetime
import json
import os
import signal
import sys
import time

log = os.environ["FAKE_BUDGET_LOG"]
t0 = time.time()
args = sys.argv[1:]
cmd = args[0] if args else ""


def entries():
    try:
        return [json.loads(x) for x in open(log).read().splitlines() if x.strip()]
    except OSError:
        return []


def note(**kw):
    with open(log, "a") as f:
        f.write(json.dumps(dict(cmd=cmd, start=t0, end=time.time(), **kw)) + "\n")


if cmd == "take":
    n = 1 + sum(1 for e in entries() if e["cmd"] == "take")
    time.sleep(float(os.environ.get("FAKE_BUDGET_TAKE_SLEEP", "0")))
    at = os.environ.get("FAKE_BUDGET_TAKE_EXIT_AT", "")
    if at and int(at.split(":")[0]) == n:
        note(n=n, exit=int(at.split(":")[1]))
        sys.exit(int(at.split(":")[1]))
    note(n=n, token=f"t{n}")
    print(json.dumps({"token": f"t{n}", "date": datetime.datetime.now(datetime.timezone.utc).date().isoformat()}))
    sys.stdout.flush()
elif cmd == "done":
    note(token=args[args.index("--token") + 1], outcome=args[args.index("--outcome") + 1])
elif cmd == "status":
    until = None
    if os.environ.get("FAKE_BUDGET_COOLDOWN") == "1":
        until = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=1)).isoformat()
    note()
    if os.environ.get("FAKE_BUDGET_SIGTERM_ON_STATUS") == "1":
        os.kill(os.getppid(), signal.SIGTERM)
        time.sleep(2)
    print(json.dumps({"cooldown_until": until, "used": sum(1 for e in entries() if e["cmd"] == "take")}))
else:
    note()
