"""daily-v1 builder: HG7 on every text route, stale approvals, output safety, captions, duplicates, footage, --proof.

Fast tests build projects without rendering. Two tests run real tools (hyperframes check, tesseract)."""
import json, shutil, subprocess, sys
from pathlib import Path
import pytest
from conftest import HERE, ME, set_brand, make_clip


def build_into(build, plan_file, out, brand_dir):
    return build.build(plan_file, out, brand_path=brand_dir / "brand.json")


def rejected(build, plan_file, out, brand_dir):
    with pytest.raises(SystemExit) as e:
        build_into(build, plan_file, out, brand_dir)
    return str(e.value)


def withheld(brand_dir, name="Alpha Labs"):
    set_brand(brand_dir, name=name, name_approved=False)


def plant(plan, route, text):
    if route == "hook":
        plan["hook"] = text
    elif route == "caption":
        plan["captions"][0]["w"] = text
    elif route == "lower-third":
        next(b for b in plan["blocks"] if b["block"] == "lower-third")["vars"]["line"] = text
    elif route == "end-question":
        next(b for b in plan["blocks"] if b["block"] == "end-question").setdefault("vars", {})["question"] = text
    elif route == "name-reveal":
        next(b for b in plan["blocks"] if b["block"] == "name-reveal").setdefault("vars", {})["name"] = text
    return plan


# ---------- HG7: a planted name or price fails through every text route ----------
@pytest.mark.parametrize("route", ["hook", "caption", "lower-third", "end-question", "name-reveal"])
def test_planted_name_fails_on_every_route(build, plan, write_plan, brand_dir, tmp_path, route):
    withheld(brand_dir, "Alpha")
    msg = rejected(build, write_plan(plant(plan, route, "Alpha")), tmp_path / "out", brand_dir)
    assert "plan rejected" in msg and ("Alpha" in msg or "name_approved" in msg)
    assert not (tmp_path / "out").exists(), "nothing may be written when the plan is rejected"


def test_name_candidate_is_withheld_too(build, plan, write_plan, brand_dir, tmp_path):
    set_brand(brand_dir, name_candidates=["Nimbus"])
    assert "withheld product name" in rejected(build, write_plan(plant(plan, "lower-third", "Meet Nimbus")), tmp_path / "o", brand_dir)


def test_name_split_over_caption_cues_is_caught(build, plan, write_plan, brand_dir, tmp_path):
    set_brand(brand_dir, name_candidates=["Alpha Labs"])
    plan["captions"][0]["w"], plan["captions"][1]["w"] = "Alpha", "Labs"
    assert "withheld product name" in rejected(build, write_plan(plan), tmp_path / "o", brand_dir)


def test_name_disguised_with_punctuation_is_caught(build, plan, write_plan, brand_dir, tmp_path):
    set_brand(brand_dir, name_candidates=["Alpha Labs"])
    assert "withheld product name" in rejected(build, write_plan(plant(plan, "hook", "A.l.p.h.a L-abs is here")), tmp_path / "o", brand_dir)


def test_name_is_allowed_once_approved(build, plan, write_plan, brand_dir, tmp_path):
    set_brand(brand_dir, name="Alpha", name_approved=True)
    out = build_into(build, write_plan(plant(plan, "lower-third", "Alpha")), tmp_path / "o", brand_dir)
    assert (out / "index.html").exists()


@pytest.mark.parametrize("route,text", [("hook", "Only $9 a month"), ("caption", "$19"), ("lower-third", "It costs 40 dollars"), ("end-question", "Is 9 per month fair?")])
def test_planted_price_fails_on_every_route(build, plan, write_plan, brand_dir, tmp_path, route, text):
    msg = rejected(build, write_plan(plant(plan, route, text)), tmp_path / "out", brand_dir)
    assert "shows a price" in msg
    assert not (tmp_path / "out").exists()


def test_price_allowed_once_price_approved(build, plan, write_plan, brand_dir, tmp_path):
    set_brand(brand_dir, price_approved=True)
    assert (build_into(build, write_plan(plant(plan, "lower-third", "Only $9 a month")), tmp_path / "o", brand_dir) / "index.html").exists()


def test_banned_claim_fails_even_when_approved(build, plan, write_plan, brand_dir, tmp_path):
    set_brand(brand_dir, price_approved=True, name_approved=True, name="Alpha")
    assert "banned phrase" in rejected(build, write_plan(plant(plan, "hook", "Guaranteed results")), tmp_path / "o", brand_dir)


def test_hook_over_seven_words_rejected(build, plan, write_plan, brand_dir, tmp_path):
    assert "longer than 7 words" in rejected(build, write_plan(plant(plan, "hook", "one two three four five six seven eight")), tmp_path / "o", brand_dir)


def test_shipped_plan_passes_the_gate(build, plan, write_plan, brand_dir, tmp_path):
    out = build_into(build, write_plan(plan), tmp_path / "o", brand_dir)
    assert json.loads((out / "manifest.json").read_text())["hg7_text_strings_scanned"] > 10


# ---------- stale approval flags ----------
def test_revoked_approval_cannot_survive_in_a_rebuild(build, plan, write_plan, brand_dir, tmp_path):
    pf = write_plan(plan)
    set_brand(brand_dir, name="Alpha", name_approved=True)
    out = build_into(build, pf, tmp_path / "o", brand_dir)
    assert '"name_approved":true' in (out / "compositions" / "name-reveal.html").read_text()
    set_brand(brand_dir, name="Alpha", name_approved=False)          # the person revokes; the block files in 06-templates are untouched
    out = build_into(build, pf, tmp_path / "o", brand_dir)
    for f in (out / "compositions").glob("*.html"):
        t = f.read_text()
        assert '"name_approved":false' in t, f.name
        assert "Alpha" not in t, f.name


def test_withheld_name_is_not_embedded_in_blocks(build, plan, write_plan, brand_dir, tmp_path):
    set_brand(brand_dir, name="Alpha", name_approved=False)
    out = build_into(build, write_plan(plan), tmp_path / "o", brand_dir)
    assert all("Alpha" not in f.read_text() for f in (out / "compositions").glob("*.html"))


# ---------- output directory safety ----------
@pytest.mark.parametrize("target", ["MOTION", "ME", "HERE", "BRANDDIR", "HOME", "ROOT"])
def test_out_may_not_be_or_contain_a_source_tree(build, plan, write_plan, brand_dir, target):
    path = {"MOTION": build.MOTION, "ME": build.ME, "HERE": build.HERE, "BRANDDIR": build.BRAND.parent, "HOME": Path.home(), "ROOT": Path("/")}[target]
    before = sorted(p.name for p in build.MOTION.iterdir())
    with pytest.raises(SystemExit) as e:
        build.safe_out(path)
    assert "refusing" in str(e.value)
    assert sorted(p.name for p in build.MOTION.iterdir()) == before


def test_out_inside_the_repo_outside_assets_is_refused(build):
    with pytest.raises(SystemExit):
        build.safe_out(build.ME / "06-templates" / "some-out")


def test_unmarked_nonempty_out_is_never_deleted(build, plan, write_plan, brand_dir, tmp_path):
    out = tmp_path / "precious"
    out.mkdir()
    (out / "keep.txt").write_text("x")
    assert "refusing" in rejected(build, write_plan(plan), out, brand_dir)
    assert (out / "keep.txt").read_text() == "x"


def test_symlinked_out_is_refused(build, plan, write_plan, brand_dir, tmp_path):
    real = tmp_path / "real"
    real.mkdir()
    link = tmp_path / "link"
    link.symlink_to(real)
    assert "symlink" in rejected(build, write_plan(plan), link, brand_dir)


def test_rejected_plan_leaves_the_previous_marked_build_alone(build, plan, write_plan, brand_dir, tmp_path):
    out = build_into(build, write_plan(plan), tmp_path / "o", brand_dir)
    before = (out / "index.html").read_text()
    bad = dict(plan, hook="one two three four five six seven eight")
    rejected(build, write_plan(bad), out, brand_dir)
    assert (out / "index.html").read_text() == before


def test_marked_out_is_rebuilt(build, plan, write_plan, brand_dir, tmp_path):
    pf = write_plan(plan)
    out = build_into(build, pf, tmp_path / "o", brand_dir)
    (out / "stale.txt").write_text("old")
    build_into(build, pf, out, brand_dir)
    assert not (out / "stale.txt").exists()


def test_block_names_are_restricted_to_the_catalog(build, plan, write_plan, brand_dir, tmp_path):
    for bad in ("../../../etc/passwd", "hook-title/../x", "nope", "Hook-Title"):
        p = dict(plan, blocks=plan["blocks"] + [{"block": bad, "start": 0, "dur": 1}])
        assert "unknown block" in rejected(build, write_plan(p), tmp_path / "o", brand_dir)


def test_unknown_and_oversized_vars_rejected(build, plan, write_plan, brand_dir, tmp_path):
    p = plant(json.loads(json.dumps(plan)), "lower-third", "x" * 200)
    assert "maxLength" in rejected(build, write_plan(p), tmp_path / "o", brand_dir)
    p = json.loads(json.dumps(plan))
    next(b for b in p["blocks"] if b["block"] == "lower-third")["vars"]["evil"] = "x"
    assert "unknown variable" in rejected(build, write_plan(p), tmp_path / "o", brand_dir)


# ---------- caption cues ----------
def cue_plan(plan, cues):
    p = json.loads(json.dumps(plan))
    p["captions"] = cues
    return p


@pytest.mark.parametrize("cues,needle", [
    ([{"w": "Hi", "s": 3.5, "e": 3.5}], "must be after"),
    ([{"w": "Hi", "s": 4.0, "e": 3.6}], "must be after"),
    ([{"w": "Hi", "s": 4.0, "e": 4.5}, {"w": "there", "s": 3.6, "e": 3.9}], "before the previous cue"),
    ([{"w": "Hi", "s": 4.0, "e": 5.0}, {"w": "there", "s": 4.5, "e": 5.2}], "overlaps"),
    ([{"w": "Hi", "s": 8.0, "e": 9.5}], "after its slot ends"),
    ([{"w": "Hi", "s": 1.0, "e": 1.5}], "no word-caption slot"),
    ([{"w": "Hi", "s": float("nan"), "e": 4.5}], "finite"),
    ([{"w": "Hi", "s": float("inf"), "e": 4.5}], "finite"),
    ([{"w": "", "s": 4.0, "e": 4.5}], "one word"),
    ([{"w": "two words", "s": 4.0, "e": 4.5}], "one word"),
    ([{"w": "Hi", "s": "4", "e": 4.5}], "finite"),
    ([{"w": "Hi", "s": 4.0}], "needs exactly"),
])
def test_bad_cues_are_rejected(build, plan, write_plan, brand_dir, tmp_path, cues, needle):
    assert needle in rejected(build, write_plan(cue_plan(plan, cues)), tmp_path / "o", brand_dir)


def test_chunks_never_exceed_two_lines_at_the_caption_width(build, plan, brand_dir):
    brand = json.loads((ME / "05-brand" / "brand.json").read_text())
    words = "configuration documentation authentication implementation Three friends. One company.".split()
    cues = [{"w": w, "s": 4 + i * 0.4, "e": 4.3 + i * 0.4} for i, w in enumerate(words)]
    marked, errs = build.group_cues(cues, brand)
    assert errs == []
    font, width = build.caption_font(brand), build.chunk_width_px()
    chunks, cur = [], []
    for c in marked:
        if c.get("b") and cur:
            chunks.append(cur)
            cur = []
        cur.append(c["w"])
    chunks.append(cur)
    assert all(build.line_count(ch, font, width) <= 2 for ch in chunks), chunks
    assert len(chunks[0]) < 4, "four 430-490 px words cannot share one chunk"


def test_a_word_wider_than_the_box_is_rejected(build):
    brand = json.loads((ME / "05-brand" / "brand.json").read_text())
    _, errs = build.group_cues([{"w": "Pneumonoultramicroscopicsilicovolcanoconiosis", "s": 0, "e": 1}], brand)
    assert errs and "wider than" in errs[0]


def test_built_caption_cues_carry_chunk_marks(build, plan, write_plan, brand_dir, tmp_path):
    out = build_into(build, write_plan(plan), tmp_path / "o", brand_dir)
    import html as _h, re
    idx = (out / "index.html").read_text()
    m = re.search(r'data-composition-id="mb-word-caption"[^>]*data-variable-values=\'([^\']*)\'', idx)
    cues = json.loads(json.loads(_h.unescape(m.group(1)))["cues"])
    assert cues[0].get("b") is True and any(c.get("b") for c in cues[1:])
    assert all(isinstance(c["s"], float) or isinstance(c["s"], int) for c in cues)


# ---------- duplicate blocks ----------
def test_two_lower_thirds_get_their_own_files_and_ids(build, plan, write_plan, brand_dir, tmp_path):
    p = json.loads(json.dumps(plan))
    p["blocks"].append({"block": "lower-third", "start": 13.0, "dur": 2.0, "vars": {"label": "Again", "line": "A second line"}})
    p["blocks"].sort(key=lambda b: b["start"])
    out = build_into(build, write_plan(p), tmp_path / "o", brand_dir)
    comps = sorted(f.name for f in (out / "compositions").glob("lower-third*.html"))
    assert comps == ["lower-third-1.html", "lower-third.html"]
    first, second = ((out / "compositions" / c).read_text() for c in comps[::-1])
    assert 'window.__timelines["mb-lower-third"]' in first and 'window.__timelines["mb-lower-third-1"]' in second
    assert 'data-composition-id="mb-lower-third-1"' in second and 'data-duration="2"' in second
    idx = (out / "index.html").read_text()
    import re
    ids = re.findall(r'<div id="(slot-[^"]+)"', idx)
    assert len(ids) == len(set(ids)) and "slot-lower-third-1" in ids


@pytest.mark.slow
def test_duplicate_blocks_pass_hyperframes_check(build, plan, write_plan, brand_dir, tmp_path):
    p = json.loads(json.dumps(plan))
    p["blocks"] = [b for b in p["blocks"] if b["block"] != "name-reveal"]      # free the slot so the two lower-thirds do not share the screen
    p["blocks"].append({"block": "lower-third", "start": 13.0, "dur": 2.0, "vars": {"label": "Again", "line": "A second line"}})
    out = build_into(build, write_plan(p), tmp_path / "o", brand_dir)
    r = subprocess.run(["npx", "--yes", build.HF, "check", str(out), "--no-cache"], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout[-1500:] + r.stderr[-500:]


# ---------- footage ----------
@pytest.fixture()
def tmp_here(build, tmp_path, monkeypatch):
    here = tmp_path / "daily"
    (here / "footage").mkdir(parents=True)
    monkeypatch.setattr(build, "HERE", here)
    return here


def swap(build, clip, plan_file, out, kind="phone"):
    import argparse
    build.cmd_swap(argparse.Namespace(clip=str(clip), plan=str(plan_file), out=str(out), kind=kind))


def test_swap_rejects_footage_shorter_than_the_plan(build, tmp_here, plan, write_plan, tmp_path):
    clip = make_clip(tmp_path / "short.mp4", 5)
    pf = write_plan(plan)
    before = pf.read_text()
    with pytest.raises(SystemExit) as e:
        swap(build, clip, pf, tmp_path / "o")
    assert "needs 21 s" in str(e.value)
    assert pf.read_text() == before and not list((tmp_here / "footage").iterdir())


def test_swap_rejects_non_video(build, tmp_here, plan, write_plan, tmp_path):
    junk = tmp_path / "junk.mp4"
    junk.write_bytes(b"not video")
    with pytest.raises(SystemExit) as e:
        swap(build, junk, write_plan(plan), tmp_path / "o")
    assert "not readable video" in str(e.value)


def test_swap_is_content_addressed_and_never_overwrites(build, tmp_here, plan, write_plan, tmp_path):
    a = make_clip(tmp_path / "a.mp4", 22)
    b = make_clip(tmp_path / "b.mp4", 22, 540, 960)
    plan_a, plan_b = write_plan(plan), write_plan(plan)
    swap(build, a, plan_a, tmp_path / "oa")
    swap(build, b, plan_b, tmp_path / "ob")
    fa, fb = (json.loads(p.read_text())["footage"] for p in (plan_a, plan_b))
    assert fa["src"] != fb["src"] and len(fa["sha256"]) == 64
    files = sorted(p.name for p in (tmp_here / "footage").iterdir())
    assert len(files) == 2
    assert build.sha256_file(tmp_here / fa["src"]) == fa["sha256"]            # plan A still points at A's bytes after B was swapped in
    ff = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=width,height,r_frame_rate:format=duration", "-of", "json", str(tmp_here / fa["src"])], capture_output=True, text=True)
    info = json.loads(ff.stdout)
    assert (info["streams"][0]["width"], info["streams"][0]["height"]) == (1080, 1920) and abs(float(info["format"]["duration"]) - 21) < 0.1


def test_build_refuses_footage_that_changed_after_the_plan(build, tmp_here, plan, write_plan, brand_dir, tmp_path):
    clip = make_clip(tmp_path / "a.mp4", 22)
    pf = write_plan(plan)
    swap(build, clip, pf, tmp_path / "o")
    f = tmp_here / json.loads(pf.read_text())["footage"]["src"]
    f.write_bytes(f.read_bytes() + b"x")
    assert "sha256" in rejected(build, pf, tmp_path / "o2", brand_dir)


# ---------- --proof and dispatch ----------
@pytest.mark.parametrize("cmd,fn", [("check", "cmd_check"), ("render", "cmd_render"), ("snap", "cmd_snap"), ("build", None), (None, "cmd_render")])
def test_proof_dispatches_the_requested_command(build, monkeypatch, cmd, fn):
    calls = []
    for n in ("cmd_check", "cmd_render", "cmd_snap"):
        monkeypatch.setattr(build, n, lambda a, n=n: calls.append((n, a.plan)))
    monkeypatch.setattr(build, "build", lambda plan, out, **k: calls.append(("build", plan)))
    monkeypatch.setattr(sys, "argv", ["build.py"] + ([cmd] if cmd else []) + ["--proof"])
    build.main()
    assert len(calls) == 1 and calls[0][1].endswith("plan.proof.json")
    assert calls[0][0] == (fn or "build")


def test_proof_with_swap_footage_is_rejected(build, monkeypatch):
    monkeypatch.setattr(sys, "argv", ["build.py", "swap-footage", "x.mp4", "--proof"])
    with pytest.raises(SystemExit):
        build.main()


# ---------- rendered-frame gate ----------
def frame_video(path, text):
    from PIL import Image, ImageDraw, ImageFont
    im = Image.new("RGB", (1080, 1920), (5, 5, 5))
    ImageDraw.Draw(im).text((120, 800), text, font=ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 120), fill=(255, 255, 255))
    png = path.with_suffix(".png")
    im.save(png)
    r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-i", str(png), "-t", "2", "-r", "30", "-pix_fmt", "yuv420p", str(path)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return path


@pytest.mark.skipif(shutil.which("tesseract") is None, reason="tesseract not installed")
def test_ocr_gate_catches_a_name_and_a_price_in_rendered_frames(build, brand_dir, tmp_path):
    set_brand(brand_dir, name="Zephyrix", name_approved=False)
    bad = frame_video(tmp_path / "bad.mp4", "ZEPHYRIX")
    f, n, engine = build.qc_video(bad, 1.0, brand_dir / "brand.json")
    assert n >= 1 and any("withheld product name" in x for x in f)
    price = frame_video(tmp_path / "price.mp4", "$29 today")
    f, _, _ = build.qc_video(price, 1.0, brand_dir / "brand.json")
    assert any("price" in x for x in f)
    ok = frame_video(tmp_path / "ok.mp4", "Day one")
    f, _, _ = build.qc_video(ok, 1.0, brand_dir / "brand.json")
    assert f == []


def test_ocr_gate_fails_closed_without_an_engine(build, brand_dir, tmp_path, monkeypatch):
    import hg7
    monkeypatch.setattr(hg7, "ocr_available", lambda: False)
    f, n, engine = hg7.ocr_gate(tmp_path / "none.mp4", hg7.load_policy(brand_dir / "brand.json"))
    assert f and "unavailable" in f[0] and n == 0
