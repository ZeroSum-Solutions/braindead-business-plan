"""lint-copy (claims, prices, names), validate (schema == variables) and the phone-overlay ingest."""
import json, re
from pathlib import Path
import pytest
from PIL import Image

def test_shipped_copy_is_clean(mb, sandbox, capsys):
    mb.cmd_lint_copy(sandbox())
    assert "lint-copy: PASS" in capsys.readouterr().out

def test_price_in_a_default_fails(mb, sandbox, capsys):
    a = sandbox()
    p = Path(a.root) / "quote-card" / "block.html"
    t = p.read_text()
    p.write_text(t.replace("Show the work. Tell it like a friend.", "Only $19 a month, guaranteed results"))
    with pytest.raises(SystemExit):
        mb.cmd_lint_copy(a)
    assert "banned" in capsys.readouterr().out

def test_validate_passes_on_shipped(mb, sandbox, capsys):
    mb.cmd_validate(sandbox())
    assert "validate: PASS" in capsys.readouterr().out

def test_validate_catches_schema_mismatch(mb, sandbox, capsys):
    a = sandbox()
    p = Path(a.root) / "counter" / "params.schema.json"
    s = json.loads(p.read_text())
    s["properties"].pop("label")
    p.write_text(json.dumps(s))
    with pytest.raises(SystemExit):
        mb.cmd_validate(a)
    assert "counter: variables" in capsys.readouterr().out

def test_validate_catches_default_drift(mb, sandbox, capsys):
    a = sandbox()
    p = Path(a.root) / "counter" / "params.schema.json"
    s = json.loads(p.read_text())
    s["properties"]["value"]["default"] = 999
    p.write_text(json.dumps(s))
    with pytest.raises(SystemExit):
        mb.cmd_validate(a)
    assert "differs between block.html and params.schema.json" in capsys.readouterr().out

def test_validate_catches_missing_reference(mb, sandbox, capsys):
    a = sandbox()
    p = Path(a.root) / "timeline" / "reference.json"
    r = json.loads(p.read_text())
    r["references"] = []
    p.write_text(json.dumps(r))
    with pytest.raises(SystemExit):
        mb.cmd_validate(a)
    assert "reference.json needs references" in capsys.readouterr().out

def test_every_block_names_a_real_reference():
    root = Path(__file__).resolve().parents[1]
    for d in sorted(p for p in root.iterdir() if (p / "block.html").exists()):
        ref = json.loads((d / "reference.json").read_text())
        urls = [r["url"] for r in ref["references"]]
        assert urls and all(u.startswith("https://") for u in urls), d.name
        for pct in (0, 25, 50, 75, 100):
            assert (d / f"frame-{pct:03d}.png").stat().st_size > 2000, (d.name, pct)

def test_phone_overlay_records_a_9x16_capture(mb, sandbox, tmp_path, capsys):
    a = sandbox()
    shot = tmp_path / "phone.png"
    Image.new("RGB", (1080, 1920), (30, 30, 30)).save(shot)
    a.image = str(shot)
    mb.cmd_phone_overlay(a)
    sz = json.loads((Path(a.brand).parent / "safe-zones.json").read_text())
    caps = sz["verification"]["phone_captures"]
    assert len(caps) == 1 and caps[0]["platform"] == "instagram"
    assert caps[0]["state"] == "recorded_awaiting_human_confirmation"
    assert (Path(a.brand).parent.parent / caps[0]["overlay"]).exists()
    # an agent must not flip the status itself
    assert sz["status"] != "phone_confirmed"

def test_phone_overlay_rejects_non_9x16(mb, sandbox, tmp_path, capsys):
    a = sandbox()
    shot = tmp_path / "wide.png"
    Image.new("RGB", (1920, 1080), (30, 30, 30)).save(shot)
    a.image = str(shot)
    with pytest.raises(SystemExit) as e:
        mb.cmd_phone_overlay(a)
    assert e.value.code == 1
    assert "not 9:16" in capsys.readouterr().out
    sz = json.loads((Path(a.brand).parent / "safe-zones.json").read_text())
    assert not sz["verification"].get("phone_captures")

def test_shipped_safe_zone_is_not_claimed_as_phone_confirmed():
    sz = json.loads((Path(__file__).resolve().parents[3] / "05-brand" / "safe-zones.json").read_text())
    assert sz["status"] == "adopted_pending_phone_confirmation"


# ---- safe-zones.json must be the true intersection, not a hand-drawn box ----
def test_zone_intersection_matches_the_shipped_file(mb):
    sz = json.loads((Path(__file__).resolve().parents[3] / "05-brand" / "safe-zones.json").read_text())
    assert mb.check_zones(sz) == []
    rows = mb.zone_intersection(sz)
    assert len(rows) >= 2, "the intersection is stepped, not one box"
    assert all(r["x"][0] < r["x"][1] for r in rows)


def test_a_single_box_that_ignores_the_narrower_band_is_caught(mb):
    sz = json.loads((Path(__file__).resolve().parents[3] / "05-brand" / "safe-zones.json").read_text())
    rows = mb.zone_intersection(sz)
    widest = max(rows, key=lambda r: r["x"][1] - r["x"][0])
    sz["adopted"]["content_bands"] = [{"y": [rows[0]["y"][0], rows[-1]["y"][1]], "x": widest["x"]}]
    assert any("content_bands" in e for e in mb.check_zones(sz))


def test_caption_band_outside_the_intersection_is_caught(mb):
    sz = json.loads((Path(__file__).resolve().parents[3] / "05-brand" / "safe-zones.json").read_text())
    sz["adopted"]["caption_band"] = {"x": [0, 1080], "y": sz["adopted"]["caption_band"]["y"]}
    assert any("leaves the intersection" in e for e in mb.check_zones(sz))


def test_validate_fails_when_zones_drift(mb, sandbox, capsys):
    a = sandbox()
    p = Path(a.brand).parent / "safe-zones.json"
    sz = json.loads(p.read_text())
    sz["adopted"]["content_bands"][0]["x"][1] += 40
    p.write_text(json.dumps(sz))
    with pytest.raises(SystemExit):
        mb.cmd_validate(a)
    assert "content_bands" in capsys.readouterr().out


# ---- lint-copy covers currency and per-period prices in block defaults ----
@pytest.mark.parametrize("default", ["Only $9", "40 dollars", "9 per month", "12 a year", "5 bucks"])
def test_price_shaped_default_fails_lint_copy(mb, sandbox, capsys, default):
    a = sandbox()
    p = Path(a.root) / "lower-third" / "block.html"
    t = p.read_text()
    p.write_text(t.replace("Real check output, drawn as a terminal", default))
    with pytest.raises(SystemExit):
        mb.cmd_lint_copy(a)
    assert "lint-copy: FAIL" in capsys.readouterr().out


# ---- the unapproved name never reaches a built block ----
def test_brand_js_never_embeds_a_withheld_name(mb, brand):
    brand = dict(brand, name="Zephyrix", name_approved=False, product_name="Zephyrix")
    assert "Zephyrix" not in mb.brand_js(brand)
    brand["name_approved"] = True
    assert "Zephyrix" in mb.brand_js(brand)
