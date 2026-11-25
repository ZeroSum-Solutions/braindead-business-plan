"""Child process for `demand.py`: Google Trends relative interest through pytrends (free, no key).

Run with `uv run --with pytrends python -I demand_worker.py`. Reads one JSON object on stdin
({"terms": [...], "timeframe": "today 3-m", "geo": "US"}); prints one JSON line {term: {status, daily: [...]}}.
Batches of up to 5 terms share one request, so interest is relative to the other terms in the batch.
"""
import json
import sys
import time


def main() -> None:
    req = json.loads(sys.stdin.read())
    terms = [t for t in req["terms"] if isinstance(t, str) and t.strip()]
    out: dict = {}
    try:
        from pytrends.request import TrendReq
        pt = TrendReq(hl="en-US", tz=480, timeout=(10, 25))
    except Exception as exc:  # noqa: BLE001
        print(json.dumps({t: {"status": "worker_failed:" + type(exc).__name__} for t in terms}))
        return
    for i in range(0, len(terms), 5):
        batch = terms[i:i + 5]
        try:
            pt.build_payload(batch, timeframe=req.get("timeframe", "today 3-m"), geo=req.get("geo", "US"))
            df = pt.interest_over_time()
        except Exception as exc:  # noqa: BLE001
            code = "rate_limited" if "429" in str(exc) else type(exc).__name__
            for t in batch:
                out[t] = {"status": code}
            time.sleep(2)
            continue
        if df is None or df.empty:
            for t in batch:
                out[t] = {"status": "no_data"}
        else:
            if "isPartial" in df.columns:
                df = df[df["isPartial"] == False]  # noqa: E712 - drop the unfinished current day
            for t in batch:
                out[t] = {"status": "ok", "daily": [float(x) for x in df[t].tolist()]} if t in df.columns else {"status": "no_data"}
        time.sleep(1.5)
    print(json.dumps(out))


main()
