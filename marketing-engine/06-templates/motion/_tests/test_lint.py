"""The motion lint: each banned pattern must fail, the clean block must pass."""
import json, re
from pathlib import Path
import pytest

def wrap(js, css=""):
    return f"<style>{css}</style><script>{js}</script>"

def lint(mb, brand, js, css=""):
    return mb.lint_block("t", wrap(js, css), brand)[0]

CLEAN = 'tl.to("#a",{opacity:1,y:0,duration:0.7,ease:BRAND.motion.ease_arrive},0.2);'

def test_clean_passes(mb, brand):
    assert lint(mb, brand, CLEAN) == []

@pytest.mark.parametrize("bad", [
    'tl.to("#a",{x:10,duration:0.5,ease:"none"},0);',
    'tl.to("#a",{x:10,duration:0.5,ease:"linear"},0);',
])
def test_linear_tween_fails(mb, brand, bad):
    errs = lint(mb, brand, bad)
    assert any("linear tween" in e for e in errs)

def test_constant_motion_marker_allows_linear(mb, brand):
    assert lint(mb, brand, 'tl.to("#a",{x:10,duration:0.5,ease:"none"},0); // constant-motion progress bar') == []

def test_ease_in_outside_exit_fails(mb, brand):
    errs = lint(mb, brand, 'tl.to("#a",{opacity:1,duration:0.5,ease:"power3.in"},0);')
    assert any("ease-in outside an exit" in e for e in errs)

def test_ease_in_inside_exit_passes(mb, brand):
    assert lint(mb, brand, 'tl.to("#a",{opacity:0,duration:0.35,ease:"power3.in"},3); /*exit*/') == []

def test_exit_token_outside_exit_fails(mb, brand):
    errs = lint(mb, brand, 'tl.to("#a",{opacity:1,duration:0.5,ease:BRAND.motion.ease_exit},0);')
    assert any("ease_exit token used outside" in e for e in errs)

def test_long_tween_fails_unless_marked(mb, brand):
    assert any("exceeds max_tween_s" in e for e in lint(mb, brand, 'tl.to("#a",{opacity:1,duration:2.5,ease:"expo.out"},0);'))
    assert lint(mb, brand, 'tl.to("#a",{opacity:1,duration:2.5,ease:"expo.out"},0); /*long*/') == []

def test_scale_zero_fails(mb, brand):
    assert any("scale(0)" in e for e in lint(mb, brand, 'tl.from("#a",{scale:0,opacity:0,duration:0.5,ease:"expo.out"},0);'))
    assert any("scale(0)" in e for e in lint(mb, brand, "", css="#a{transform:scale(0)}"))

def test_scale_zero_in_comment_ignored(mb, brand):
    assert lint(mb, brand, '// never scale:0\n' + CLEAN) == []

def test_loop_and_bounce_fail(mb, brand):
    assert any("repeat:-1" in e for e in lint(mb, brand, 'tl.to("#a",{x:5,repeat:-1,duration:1,ease:"expo.out"},0);'))
    assert any("bounce" in e for e in lint(mb, brand, 'tl.to("#a",{y:5,duration:1,ease:"bounce.out"},0);'))

def test_css_linear_and_transition_all_fail(mb, brand):
    assert any("linear CSS" in e for e in lint(mb, brand, "", css=".a{transition:opacity .3s linear}"))
    assert any("transition: all" in e for e in lint(mb, brand, "", css=".a{transition:all .3s ease}"))

def test_seam_glow_exempt_from_max_tween(mb, brand):
    assert lint(mb, brand, 'tl.to("#seam",{opacity:.5,duration:3,ease:"power2.inOut"},0);') == []

def test_every_shipped_block_is_clean(mb, brand):
    root = Path(mb.ROOT_DEFAULT)
    names = mb.blocks(root)
    assert len(names) == 14
    for n in names:
        errs, _ = mb.lint_block(n, (root / n / "block.html").read_text(), brand)
        assert errs == [], errs

def test_bad_brand_ease_token_fails(mb, sandbox, capsys):
    a = sandbox()
    b = json.loads(Path(a.brand).read_text())
    b["motion"]["ease_arrive"] = "linear"
    Path(a.brand).write_text(json.dumps(b))
    with pytest.raises(SystemExit) as e:
        mb.cmd_lint_motion(a)
    assert e.value.code == 1
    assert "motion.ease_arrive" in capsys.readouterr().out

def test_ease_in_on_non_exit_token_fails(mb, sandbox, capsys):
    a = sandbox()
    b = json.loads(Path(a.brand).read_text())
    b["motion"]["ease_move"] = "power2.in"
    Path(a.brand).write_text(json.dumps(b))
    with pytest.raises(SystemExit):
        mb.cmd_lint_motion(a)

def test_shipped_tokens_pass(mb, sandbox, capsys):
    a = sandbox()
    mb.cmd_lint_motion(a)
    assert "lint-motion: PASS" in capsys.readouterr().out

def test_planted_linear_tween_in_a_block_fails(mb, sandbox, capsys):
    a = sandbox()
    p = Path(a.root) / "counter" / "block.html"
    t = p.read_text()
    marker = "tl.to("
    i = t.rindex(marker)
    p.write_text(t[:i] + 'tl.to("#root",{x:4,duration:0.5,ease:"none"},0);\n' + t[i:])
    with pytest.raises(SystemExit):
        mb.cmd_lint_motion(a)
    assert "linear tween on a UI element" in capsys.readouterr().out


# ---- computed durations and eases cannot hide a long or ease-in tween ----
@pytest.mark.parametrize("js", [
    'tl.to("#a",{opacity:1,duration:D*3},0);',
    'tl.to("#a",{opacity:1,duration:someFn(),ease:BRAND.motion.ease_arrive},0);',
    'tl.to("#a",{opacity:1,duration:0.5,ease:pick()},0);',
    'tl.to("#a",{opacity:1,duration:0.5,ease:cond?"power2.in":"power2.out"},0);',
])
def test_computed_duration_or_ease_fails(mb, brand, js):
    assert lint(mb, brand, js)


def test_long_arithmetic_duration_over_the_cap_fails(mb, brand):
    assert any("max" in e or "1.4" in e or "long" in e for e in lint(mb, brand, 'tl.to("#a",{opacity:1,duration:0.7*3,ease:BRAND.motion.ease_arrive},0);'))


def test_long_marker_allows_a_long_computed_duration(mb, brand):
    assert lint(mb, brand, 'tl.to("#a",{opacity:1,duration:0.7*3 /*long*/,ease:BRAND.motion.ease_arrive},0);') == []


def test_second_literal_duration_is_checked_not_only_the_first(mb, brand):
    js = 'tl.to("#a",{opacity:1,duration:0.4,ease:BRAND.motion.ease_arrive},0);tl.to("#a",{x:1,duration:3,ease:BRAND.motion.ease_arrive},1);'
    assert lint(mb, brand, js)


# ---- a param clamped under a literal ceiling is statically bounded (match-push's push_s) ----
def test_math_min_ceiling_within_cap_passes(mb, brand):
    assert lint(mb, brand, 'tl.to("#a",{scale:1.05,duration:Math.min(0.6, PUSH),ease:"power3.out"},0);') == []


def test_math_min_ceiling_over_cap_fails(mb, brand):
    assert any("exceeds max_tween_s" in e for e in lint(mb, brand, 'tl.to("#a",{scale:1.05,duration:Math.min(3, PUSH),ease:"power3.out"},0);'))


def test_unclamped_param_duration_still_fails(mb, brand):
    assert any("cannot be resolved" in e for e in lint(mb, brand, 'tl.to("#a",{scale:1.05,duration:PUSH,ease:"power3.out"},0);'))


def test_math_max_is_not_a_ceiling(mb, brand):
    assert lint(mb, brand, 'tl.to("#a",{scale:1.05,duration:Math.max(0.2, PUSH),ease:"power3.out"},0);')


def test_math_min_with_trailing_arithmetic_is_not_bounded(mb, brand):
    assert lint(mb, brand, 'tl.to("#a",{scale:1.05,duration:Math.min(0.6, PUSH) * (10),ease:"power3.out"},0);')


@pytest.mark.parametrize("bad", ["Math.min(1.2.3, PUSH)", "Math.min(., PUSH)", "Math.min(0.6., PUSH)"])
def test_malformed_math_min_number_is_unresolved_not_a_crash(mb, brand, bad):
    errs = lint(mb, brand, f'tl.to("#a",{{scale:1.05,duration:{bad},ease:"power3.out"}},0);')
    assert any("cannot be resolved" in e for e in errs), errs


@pytest.mark.parametrize("shadow", ["const Math = { min: () => 9 };", "let Math = window.M;", "function f(Math) { return 1; }"])
def test_shadowed_math_turns_the_clamp_off(mb, brand, shadow):
    errs = lint(mb, brand, shadow + '\ntl.to("#a",{scale:1.05,duration:Math.min(0.6, PUSH),ease:"power3.out"},0);')
    assert any("cannot be resolved" in e for e in errs), errs


def test_math_min_accepts_a_leading_dot_number(mb, brand):
    assert lint(mb, brand, 'tl.to("#a",{scale:1.05,duration:Math.min(.6, PUSH),ease:"power3.out"},0);') == []
