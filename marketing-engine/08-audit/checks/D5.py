"""D5: measure the final and independently replay two-pass loudnorm from hashed source and EDL bytes."""
import array
import json
import math
import os
import re
import sys
import tempfile
from pathlib import Path

from verify import checklib, daylib

MEASURED = {"measured_I": "input_i", "measured_TP": "input_tp", "measured_LRA": "input_lra",
            "measured_thresh": "input_thresh", "offset": "target_offset"}
KEYS = (*MEASURED.values(), "output_i", "output_tp")


def num(x):
    try:
        n = float(x)
        return n if math.isfinite(n) and not isinstance(x, bool) else None
    except (TypeError, ValueError):
        return None


def options(value, second=False):
    chain = str(value).split(",")
    if not chain[0].startswith("loudnorm=") or (chain[1:] and (not second or chain[1:] != ["aresample=48000"])):
        raise ValueError("unsupported loudnorm filter chain")
    opts = {}
    numeric = {"I", "TP", "LRA"} | (set(MEASURED) if second else set())
    for field in chain[0][len("loudnorm="):].split(":"):
        key, value = field.split("=", 1)
        if key in opts or key not in numeric | {"linear", "print_format"}:
            raise ValueError("unknown or duplicate loudnorm option")
        opts[key] = num(value) if key in numeric else value
    if any(opts.get(k) is None for k in numeric):
        raise ValueError("missing or non-finite loudnorm option")
    if opts["I"] != -14 or opts["TP"] > -1 or opts["LRA"] <= 0:
        raise ValueError("wrong loudnorm targets")
    if (second and opts.get("linear") != "true") or (not second and (opts.get("print_format") != "json" or "linear" in opts)):
        raise ValueError("wrong loudnorm mode")
    if "print_format" in opts and opts["print_format"] != "json":
        raise ValueError("wrong loudnorm measurement format")
    return opts


def ff(ctx, args):
    local = []
    for arg in map(str, args):
        if arg == "-i":
            local += ["-protocol_whitelist", "file,pipe"]
        local.append(arg)
    c = ctx.sh(["ffmpeg", "-nostdin", "-nostats", "-hide_banner", "-xerror", "-y", *local], timeout=600, cache=False)
    if not c.ok:
        raise ValueError("audio replay or decode failed")
    return c.out


def audio_stream(ctx, path):
    c = ctx.sh(["ffprobe", "-protocol_whitelist", "file,pipe", "-v", "error", "-show_streams", "-of", "json", str(path)], timeout=120)
    streams = [s for s in c.json().get("streams", []) if s.get("codec_type") == "audio"] if c.ok else []
    if len(streams) != 1:
        raise ValueError("exactly one audio stream is required; additional tracks have no two-pass proof")
    return streams[0]


def audio_layout(audio):
    channels = audio.get("channels")
    layout = audio.get("channel_layout") or {1: "mono", 2: "stereo"}.get(channels)
    if type(channels) is not int or channels <= 0 or not isinstance(layout, str) or layout == "unknown":
        raise ValueError("audio channel count or layout is missing or invalid")
    return channels, layout


def measure(ctx, path):
    audio_stream(ctx, path)
    loud_out = ff(ctx, ["-i", path, "-map", "0:a:0", "-vn", "-af",
                        "ebur128=metadata=1,ametadata=print:file=-", "-f", "null", "-"])
    # Measure LUFS at the native rate; oversample separately for precise peaks.
    # astats retains six decimal places in dB instead of ebur128's rounded summary.
    out = ff(ctx, ["-i", path, "-map", "0:a:0", "-vn", "-af",
                   "aresample=192000:osf=dbl,ebur128=peak=true:metadata=1,astats=metadata=1:reset=0,ametadata=print:file=-",
                   "-f", "null", "-"])
    loud = [num(x) for x in re.findall(r"^lavfi\.r128\.I=(\S+)$", loud_out, re.M)]
    peaks = [num(x) for x in re.findall(r"^lavfi\.astats\.Overall\.Peak_level=(\S+)$", out, re.M) if x != "-inf"]
    true_peaks = [num(x) for x in re.findall(r"^lavfi\.r128\.true_peak=(\S+)$", out, re.M)]
    if not loud or not peaks or not true_peaks or any(x is None for x in loud + peaks + true_peaks):
        raise ValueError("missing or non-finite full-decode loudness/peak metadata")
    if max(true_peaks) <= 0:
        raise ValueError("no finite true peak")
    return {"lufs": loud[-1], "true_peak": max(max(peaks), 20 * math.log10(max(true_peaks)))}


def compare_audio(ctx, norm, expected, final, tmp):
    streams = [audio_stream(ctx, path) for path in (norm, expected, final)]
    formats = [(audio_layout(s), s.get("sample_rate")) for s in streams]
    if any(f != formats[0] for f in formats[1:]):
        raise ValueError("final audio channel layout or sample rate differs from the two-pass replay")
    channels = formats[0][0][0]
    samples = []
    for i, path in enumerate((norm, expected, final)):
        pcm = tmp / f"decoded-{i}.f32"
        ff(ctx, ["-v", "error", "-i", path, "-map", "0:a:0", "-c:a", "pcm_f32le", "-f", "f32le", pcm])
        data = array.array("f", pcm.read_bytes())
        if sys.byteorder != "little":
            data.byteswap()
        samples.append(data)
    lengths = [len(s) for s in samples]
    if not min(lengths) or max(lengths) - min(lengths) > 1024 * channels:
        raise ValueError("final audio duration differs from the two-pass replay")
    for s in samples:
        s.extend([0.] * (max(lengths) - len(s)))
    reference, encoded, actual = samples
    energy = math.fsum(x * x for x in reference)
    noise = math.fsum((x - y) ** 2 for x, y in zip(reference, encoded))
    error = math.fsum((x - y) ** 2 for x, y in zip(encoded, actual))
    codec_gain = math.fsum(x * y for x, y in zip(reference, encoded)) / energy if energy else 0
    gain = math.fsum(x * y for x, y in zip(reference, actual)) / energy if energy else 0
    # Bound differences from the encoded replay by its measured codec loss, with
    # the same RMS floor and SNR cap; allow at most 0.02 dB gain beyond that replay.
    if (not all(math.isfinite(x) for x in (energy, noise, error, codec_gain, gain)) or energy <= 0 or codec_gain <= 0 or gain <= 0
            or error > min(energy * .001, max(noise * 4, energy * .0001)) or abs(20 * math.log10(gain / codec_gain)) > .02):
        raise ValueError("final audio differs from the independently replayed two-pass chain")


def replay(ctx, v, p1, first, tmp, target_bitrate):
    pack = ctx.path(daylib.rel(v))
    final = pack / "final-9x16.mp4"
    audio = audio_stream(ctx, final)
    channels, layout = audio_layout(audio)
    channel_args = ["-ac", str(channels), "-channel_layout", layout]
    bitrate = num(audio.get("bit_rate"))
    if audio.get("codec_name") != "aac" or str(audio.get("sample_rate")) != "48000" or bitrate is None or bitrate <= 0:
        raise ValueError("replay requires 48 kHz AAC with a measured bitrate")
    man = ctx.json(pack / "manifest.json", {})
    inputs = [i for i in man.get("inputs", []) if isinstance(i, dict) and i.get("role") == "source-footage"]
    if len(inputs) != 1 or not isinstance(inputs[0].get("path"), str) or not inputs[0]["path"]:
        raise ValueError("one hashed source-footage input is required")
    source = Path(os.path.abspath(pack / inputs[0]["path"]))
    if Path(os.path.abspath(ctx.root)) not in source.parents or not ctx.sha(source) or ctx.sha(source) != inputs[0].get("sha256"):
        raise ValueError("source footage is missing, outside the engine, or changed")
    edl_path = pack / "edl.json"
    cuts = [i for i in man.get("outputs", []) if isinstance(i, dict) and i.get("path") == "edl.json"]
    if len(cuts) != 1 or not ctx.sha(edl_path) or cuts[0].get("sha256") != ctx.sha(edl_path):
        raise ValueError("EDL is missing or changed since the manifest")
    edl = ctx.json(edl_path, {})
    segments = edl.get("segments")
    if not isinstance(segments, list) or not segments:
        raise ValueError("no source cuts")

    # Reproduce ingest's automatic stream selection and AAC conversion before cutting.
    probe = ctx.sh(["ffprobe", "-protocol_whitelist", "file,pipe", "-v", "error", "-show_streams", "-of", "json", str(source)], timeout=120)
    if not probe.ok:
        raise ValueError("source footage probe failed")
    pr = probe.json()
    video = checklib.video_stream(pr)
    audios = [s for s in pr.get("streams", []) if s.get("codec_type") == "audio"]
    if not video or not audios:
        raise ValueError("source footage must have video and audio")
    audio = audios[0]
    fps = checklib.fps({"avg_frame_rate": video.get("r_frame_rate")})
    native = (video.get("codec_name") == "h264" and video.get("width") == 1080 and video.get("height") == 1920
              and video.get("pix_fmt") == "yuv420p" and fps is not None and abs(fps - 30) < .01
              and audio.get("codec_name") == "aac" and str(audio.get("sample_rate")) == "48000" and audio_layout(audio) == (channels, layout))
    if not native:
        converted = tmp / "ingest.mp4"
        ff(ctx, ["-i", source, "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1",
                 "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-pix_fmt", "yuv420p",
                 "-c:a", "aac", "-b:a", "192k", "-ar", "48000", *channel_args, converted])
        source = converted
    decoded, cut, norm = (tmp / n for n in ("source.wav", "cut.wav", "norm.wav"))
    ff(ctx, ["-i", source, "-vn", *channel_args, "-ar", "48000", "-c:a", "pcm_s16le", decoded])
    chains, labels, at = [], [], 0.
    for i, sg in enumerate(segments):
        start, stop, out_in, out_out = (num(sg.get(k)) for k in ("src_in", "src_out", "out_in", "out_out"))
        end = num(sg.get("audio_until", stop))
        if any(x is None for x in (start, stop, out_in, out_out, end)) or not 0 <= start < end <= stop or out_out <= out_in or abs(out_in - at) > 1e-6:
            raise ValueError("invalid source cut times")
        duration, keep = round(out_out - out_in, 6), round(end - start, 6)
        chain = (f"[0:a:0]atrim=start={start:.6f}:end={end:.6f},asetpts=PTS-STARTPTS,"
                 f"afade=t=in:st=0:d=0.008,afade=t=out:st={max(0, keep - .008):.6f}:d=0.008")
        if keep < duration - 1e-6:
            chain += f",apad=whole_dur={duration:.6f}"
        chains.append(chain + f"[a{i}]")
        labels.append(f"[a{i}]")
        at = out_out
    chains.append("".join(labels) + f"concat=n={len(labels)}:v=0:a=1,aresample=48000[a]")
    ff(ctx, ["-i", decoded, "-filter_complex", ";".join(chains), "-map", "[a]", *channel_args, "-c:a", "pcm_s16le", cut])
    target = ":".join(f"{k}={first[k]}" for k in ("I", "TP", "LRA"))
    out = ff(ctx, ["-i", cut, "-map", "0:a:0", "-af", f"loudnorm={target}:print_format=json", "-f", "null", "-"])
    docs = re.findall(r'\{[^{}]*"input_i"[^{}]*\}', out, re.S)
    measured = json.loads(docs[0]) if len(docs) == 1 else {}
    if any(num(measured.get(k)) is None or num(measured[k]) != num(p1.get(k)) for k in KEYS):
        raise ValueError("pass-1 statistics do not match the reconstructed source cut")
    filt = "loudnorm=" + target + ":" + ":".join(f"{k}={measured[v]}" for k, v in MEASURED.items()) + ":linear=true,aresample=48000"
    ff(ctx, ["-i", cut, "-map", "0:a:0", "-af", filt, *channel_args, "-c:a", "pcm_s16le", norm])
    expected = tmp / "expected.mp4"
    ff(ctx, ["-i", final, "-i", norm, "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac",
             "-b:a", str(target_bitrate), "-ar", "48000", *channel_args, "-movflags", "+faststart", "-shortest", expected])
    compare_audio(ctx, norm, expected, final, tmp)


def two_pass_part(ctx, v, m):
    name = f"{v} two-pass loudnorm replay from hashed source and EDL matches the final audio"
    try:
        loud, peak = num((m or {}).get("lufs")), num((m or {}).get("true_peak"))
        if loud is None or peak is None or abs(loud + 14) > 1 or peak > -1:
            raise ValueError("final measurements do not meet the loudness and true-peak limits")
        rj = ctx.json(daylib.rel(v, "render.json"), {})
        ln, fsha = rj["loudnorm"], ctx.sha(daylib.rel(v, "final-9x16.mp4"))
        if not fsha or rj.get("final_sha256") != fsha or num(ln.get("target_i")) != -14:
            raise ValueError("render report is not bound to this final or target")
        audio = audio_stream(ctx, ctx.path(daylib.rel(v, "final-9x16.mp4")))
        # Older render reports use cut.render.mux's fixed AAC 192k target.
        encoder = rj.get("audio_encoder", {"codec": "aac", "bit_rate": 192000, "sample_rate": 48000, "channels": audio.get("channels")})
        if (not isinstance(encoder, dict) or set(encoder) != {"codec", "bit_rate", "sample_rate", "channels"}
                or encoder["codec"] != "aac" or any(type(encoder[k]) is not int for k in ("bit_rate", "sample_rate", "channels"))
                or encoder["bit_rate"] <= 0 or encoder["sample_rate"] != 48000 or encoder["channels"] <= 0
                or encoder["channels"] != audio.get("channels")):
            raise ValueError("unsupported or invalid render audio encoder settings")
        first, second = options(ln["pass1_filter"]), options(ln["pass2_filter"], True)
        if any(first[k] != second[k] for k in ("I", "TP", "LRA")) or any(second[k] != num(ln["pass1"].get(v)) for k, v in MEASURED.items()):
            raise ValueError("pass-2 targets or measurements differ from pass 1")
        with tempfile.TemporaryDirectory(prefix="d5-replay-") as tmp:
            replay(ctx, v, ln["pass1"], first, Path(tmp), encoder["bit_rate"])
        return name, True, "source cut, pass-1 statistics and decoded final audio independently verified"
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        return name, False, str(exc)


def run(ctx):
    vs = daylib.versions(ctx)
    parts = [("Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured)", "v1" in vs and "v2" in vs, str(vs))]
    for v in vs:
        p = ctx.path(daylib.rel(v, "final-9x16.mp4"))
        ctx.sha(p)
        try:
            m = measure(ctx, p)
        except (OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
            parts.append((f"{v} loudness measured (ebur128 decoded the whole file)", False, str(exc)))
            continue
        parts.append((f"{v} integrated loudness -14 +/- 1 LUFS", abs(m["lufs"] + 14) <= 1.0, f"{m['lufs']} LUFS"))
        parts.append((f"{v} true peak -1 dBTP or lower", m["true_peak"] is not None and m["true_peak"] <= -1.0, f"{m['true_peak']} dBTP"))
        parts.append(two_pass_part(ctx, v, m))
        parts.append(daylib.qc_part(ctx, v, "D5"))
    return ctx.all_of(parts)
