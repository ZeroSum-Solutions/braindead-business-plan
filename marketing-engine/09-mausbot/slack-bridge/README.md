# Slack bridge for MausBot jobs

`bridge.py post --channel alerts|inbox --bot "<name>" --text "<line>"` does five things:

1. Finds the MausBot job it runs in:
   - first `--thread-id`
   - then `$OMB_THREAD_ID`
   - then the bot's running routine run
   - then the bot's own chat
2. Adds the job's web link and app link to the line.
3. Removes anything that looks like a secret.
4. Posts the line through `~/bin/zs-slack`. Only #agent-alerts and #agent-inbox are allowed.
5. Reads its own message back from Slack (`conversations.history`, read only, through `03-pipelines/ops/slack_read.py`) and compares the text.

Exit codes:
- 0: posted and verified
- 1: posted, but the readback failed
- 3: not posted

The web link points at `OMB_API` (loopback), so the line marks it "this Mac only". Set `OMB_LINK_BASE` to an
address a phone can reach once that route is proven. A retry of the same line by the same job (same run or thread)
within 6 h (`ZS_BRIDGE_DEDUP_S`) posts nothing new: it reads back the first message by its recorded ts.

Each post adds one receipt line to `~/.local/state/zs-agent-business/mausbot-bridge/receipts.jsonl`. A receipt holds a
text hash, not the text.

**Fixes in `ops/slack_read.py` (2026-11-19):**
- Added the `inbox` channel.
- A network error now gets one retry and keeps its reason (`URLError: <reason>`, not only `URLError`).
- Slack wraps `<openmausbot://…>` app links like web links, and the text comparison now unwraps both. Before this fix,
  the first real Day-end post read back as "differs".

```sh
python3 09-mausbot/slack-bridge/bridge.py link --bot "Marketing Chief"
python3 09-mausbot/slack-bridge/bridge.py readback --channel inbox --ts <ts> --text "<line as posted>"
```
