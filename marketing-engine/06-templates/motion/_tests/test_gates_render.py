"""HG7 gates and the rebrand test, proved by real renders (about a minute in total)."""
import hashlib, json, shutil
from pathlib import Path
import pytest

def h(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def sync(mb, a):
    mb.cmd_sync(a)

def check_rc(mb, a, name, vars_json):
    """A block that throws on load fails `hyperframes check` (a snapshot would still exit 0)."""
    sd = mb.stage_one(a, name, vars_json)
    return mb.run(["npx", "--yes", mb.HF, "check", str(sd), "--no-cache"]).returncode

def test_shipped_flags_are_false(brand):
    assert brand["name_approved"] is False and brand["price_approved"] is False
    assert not brand.get("name")

def test_name_param_is_ignored_while_unapproved(mb, sandbox, tmp_path):
    a = sandbox(only="name-reveal"); sync(mb, a)
    mb.snap_block(a, "name-reveal", outdir=tmp_path / "alpha", vars_json={"name": "Alpha"})
    mb.snap_block(a, "name-reveal", outdir=tmp_path / "beta", vars_json={"name": "Beta"})
    for pct in (0, 25, 50, 75, 100):
        f = f"frame-{pct:03d}.png"
        assert h(tmp_path / "alpha" / f) == h(tmp_path / "beta" / f), f

def test_name_renders_only_when_approved_and_set(mb, sandbox, tmp_path):
    a = sandbox(only="name-reveal"); sync(mb, a)
    mb.snap_block(a, "name-reveal", outdir=tmp_path / "gated", vars_json={"name": "Alpha"})
    b = sandbox({"name_approved": True, "name": "Alpha"}, only="name-reveal"); sync(mb, b)
    mb.snap_block(b, "name-reveal", outdir=tmp_path / "open", vars_json={"name": "Alpha"})
    assert h(tmp_path / "gated" / "frame-100.png") != h(tmp_path / "open" / "frame-100.png")

def test_flag_true_but_name_empty_stays_gated(mb, sandbox, tmp_path):
    a = sandbox(only="name-reveal"); sync(mb, a)
    mb.snap_block(a, "name-reveal", outdir=tmp_path / "gated")
    b = sandbox({"name_approved": True, "name": ""}, only="name-reveal"); sync(mb, b)
    mb.snap_block(b, "name-reveal", outdir=tmp_path / "flag_only")
    assert h(tmp_path / "gated" / "frame-100.png") == h(tmp_path / "flag_only" / "frame-100.png")

def test_counter_blocks_currency_label_while_price_unapproved(mb, sandbox, tmp_path):
    a = sandbox(only="counter"); sync(mb, a)
    assert check_rc(mb, a, "counter", {"label": "checks run"}) == 0          # control: same block, plain label
    assert check_rc(mb, a, "counter", {"label": "$ saved"}) != 0
    assert check_rc(mb, a, "counter", {"label": "50% faster"}) != 0

def test_counter_allows_currency_once_price_approved(mb, sandbox):
    b = sandbox({"price_approved": True}, only="counter"); sync(mb, b)
    assert check_rc(mb, b, "counter", {"label": "$ saved"}) == 0

def test_hook_over_seven_words_is_refused(mb, sandbox, tmp_path):
    a = sandbox(only="hook-title"); sync(mb, a)
    assert check_rc(mb, a, "hook-title", {"hook": "one two three four five six seven"}) == 0   # control
    assert check_rc(mb, a, "hook-title", {"hook": "one two three four five six seven eight"}) != 0

def test_rebrand_changes_every_block(mb, sandbox, capsys):
    """Change one token (color.accent) in a copy of brand.json; every block must render differently."""
    a = sandbox()
    # the sandbox has no frames, so render baselines from the real tree
    real = Path(mb.ROOT_DEFAULT)
    for n in mb.blocks(real):
        for pct in (0, 25, 50, 75, 100):
            shutil.copy(real / n / f"frame-{pct:03d}.png", Path(a.root) / n / f"frame-{pct:03d}.png")
    a.root = str(a.root)
    mb.cmd_rebrand(a)
    out = capsys.readouterr().out
    n = len(mb.blocks(real))
    assert f"rebrand-test: PASS: {n}/{n}" in out
