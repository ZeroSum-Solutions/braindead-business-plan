"""A4: the folder map, indexes, .gitignore and the stack and routing documents."""
from html.parser import HTMLParser
import mimetypes
import re
import shutil
import struct

from verify import checklib


PLACEHOLDER = re.compile(r"<|NN|vN|YYYY|Www|\*")
OUTPUT_MEDIA = set(".aac .aif .aiff .alac .ass .avi .avif .bmp .dfxp .flac .gif .heic .heif .jpeg .jpg .m2ts .m4a .m4v "
                   ".mkv .mov .mp3 .mp4 .mpeg .mpg .mts .mxf .oga .ogg .ogv .opus .png .svg .tif .tiff .ts "
                   ".sbv .scc .smi .srt .ssa .stl .sub .sup .ttml .vtt .wav .webm .webp .wma .wmv".split())
MARKDOWN = re.compile(r"(?P<ticks>`+)(?P<code>.*?)(?P=ticks)"
                      r"|(?<!\w)(?P<mark>\*\*|__|~~|\*|_)(?P<style>\S(?:.*?\S)?)(?P=mark)(?!\w)"
                      r"|\[(?P<label>[^\]]+)\]\([^)]+\)")
IGNORE_PROBES = {"data/engine.sqlite": "data/engine.sqlite", "assets/raw/": "assets/raw/day-01/x.mp4",
                 "assets/renders/": "assets/renders/x/out.mp4", "04-agents/judges/*/anchors-private/": "04-agents/judges/script/anchors-private/a.json",
                 "anchors-private frames (png)": "04-agents/judges/script/anchors-private/frames/a.png",
                 "anchors-private notes": "04-agents/judges/script/anchors-private/notes.md"}


def _spec_map(spec, kinds):
    """(required paths, runtime paths) parsed from the SPEC 9 code block. Runtime paths are what a pipeline run
    writes (07-outputs/ beyond acceptance-01, data/ state files); placeholders are reduced to their fixed parent."""
    i = spec.find("## 9. Folder map")
    if i < 0:
        return [], []
    blk = spec[i:]
    a = blk.find("```")
    b = blk.find("```", a + 3)
    if a < 0 or b < 0:
        return [], []
    req, runtime = [], []
    kinds.clear()
    for ln in blk[a + 3:b].strip().splitlines():
        m = re.match(r"\$ME/(\S+)\s*(.*)", ln.strip())
        if not m:
            continue
        top = m.group(1)
        req.append(top.rstrip("/"))
        kinds[top.rstrip("/")] = "dir" if top.endswith("/") else "file"
        for it in (x.strip() for x in re.split(r",\s*(?![^()]*\))", m.group(2)) if x.strip()):
            ignored = "(ignored)" in it
            it = re.sub(r"\s*\(.*?\)", "", it).strip()
            if not it:
                continue
            path = (top.rstrip("/") + "/" + it).rstrip("/")
            kind = "dir" if it.endswith("/") else ("file" if "." in it.rsplit("/", 1)[-1] else None)
            if PLACEHOLDER.search(path):
                path = path[:PLACEHOLDER.search(path).start()].rsplit("/", 1)[0]
                kind = "dir"
            if ignored or (top.startswith("07-outputs") and not path.startswith("07-outputs/acceptance-01")) \
                    or (top.startswith("data") and "." in path.rsplit("/", 1)[-1]):
                runtime.append(path)
            elif path not in req:
                req.append(path)
                if kind:
                    kinds[path] = kind
    return req, runtime


def _asset_files(root):
    pending, seen = [root], set()
    while pending:
        d = pending.pop()
        resolved = d.resolve()
        if not d.is_dir() or resolved in seen:
            continue
        seen.add(resolved)
        for f in sorted(d.iterdir()):
            if f.is_dir():
                pending.append(f)
            elif f.is_file():
                yield f


def _file_mime(ctx, f):
    result = ctx.sh(["file", "--brief", "--mime-type", "-E", "--", str(f.resolve())])
    mime = result.out.strip()
    if not result.ok or not re.fullmatch(r"[\w.+-]+/[\w.+-]+", mime):
        raise checklib.MeasureError(f"cannot identify media: {ctx.rel(f)}")
    return mime


def _output_media(ctx, f):
    if f.suffix.lower() in OUTPUT_MEDIA or (mimetypes.guess_type(f.name)[0] or "").startswith(("audio/", "image/", "video/")):
        return True
    if _file_mime(ctx, f).startswith(("audio/", "image/", "video/")):
        return True
    tmp = checklib.tempdir("a4-probe-")
    try:
        source = tmp / "output"  # Probe the bytes without filename-based format hints.
        shutil.copyfile(f, source)
        with source.open("rb") as media:
            header = media.read(20)
        demuxer = "concat" if header.startswith(b"ffconcat version 1.0") else "hls" if header.startswith(b"#EXTM3U") else None
        options = ["-f", demuxer] if demuxer else []
        if demuxer:
            source = f.resolve()  # Playlists resolve segments relative to their own location.
        if demuxer == "concat":
            options += ["-safe", "0"]
        result = ctx.sh(["ffprobe", "-v", "quiet", "-protocol_whitelist", "file,pipe", "-show_streams", "-show_error",
                         "-of", "json", *options, str(source)], timeout=120)
    finally:
        checklib.rmtree(tmp)
    failure = f"cannot inspect output streams: {ctx.rel(f)}"
    if result.timed_out or result.truncated or result.rc not in (0, 1):
        raise checklib.MeasureError(failure)
    try:
        probe = result.json()
    except ValueError as exc:
        raise checklib.MeasureError(failure) from exc
    if isinstance(probe, dict):
        streams, error = probe.get("streams"), probe.get("error")
        if result.ok and not error and isinstance(streams, list) and all(isinstance(s, dict) for s in streams):
            return any(s.get("codec_type") in ("audio", "video", "subtitle") for s in streams)
        # AVERROR_INVALIDDATA identifies non-media bytes, unlike a failed measurement.
        if result.rc == 1 and streams in (None, []) and isinstance(error, dict) and error.get("code") == -1094995529:
            return False
    raise checklib.MeasureError(failure)


def _ds_store(data):
    """Validate the buddy allocator and every DSDB tree record before exempting metadata."""
    def reader(start, size):
        end = start + size
        if start < 0 or size < 0 or end > len(data):
            raise ValueError("metadata block out of bounds")

        def read(n):
            nonlocal start
            if n < 0 or start + n > end:
                raise ValueError("truncated metadata")
            value = data[start:start + n]
            start += n
            return value
        return read

    def uint(read):
        return int.from_bytes(read(4), "big")

    try:
        magic, signature, offset, size, duplicate, _ = struct.unpack(">I4sIII16s", data[:36])
        if magic != 1 or signature != b"Bud1" or offset != duplicate:
            return False
        read = reader(offset + 4, size)
        count, _ = uint(read), uint(read)
        addresses = struct.unpack(f">{((count + 255) & ~255)}I", read(4 * ((count + 255) & ~255)))[:count]
        spans = [(a & ~31, (a & ~31) + (1 << (a & 31))) for a in addresses if a]
        if not spans or any(a < 32 or a % (b - a) or b + 4 > len(data) for a, b in spans):
            return False
        spans.sort()
        if any(b > c for (_, b), (c, _) in zip(spans, spans[1:])) or any(data[spans[-1][1] + 4:]):
            return False
        if not addresses[0] or addresses[0] & ~31 != offset or size > 1 << (addresses[0] & 31):
            return False

        def block(index):
            if not 0 <= index < len(addresses) or not addresses[index]:
                raise ValueError("missing metadata block")
            address = addresses[index]
            return reader((address & ~31) + 4, 1 << (address & 31))

        toc = {}
        for _ in range(uint(read)):
            name = read(int.from_bytes(read(1), "big"))
            if name in toc:
                return False
            toc[name] = uint(read)
        for width in range(32):
            free = read(4 * uint(read))
            if any(a[0] % (1 << width) for a in struct.iter_unpack(">I", free)):
                return False
        if set(toc) != {b"DSDB"}:
            return False
        read = block(toc[b"DSDB"])
        root, levels, records, nodes, page = (uint(read) for _ in range(5))
        if page < 32 or page & (page - 1) or levels > len(addresses):
            return False
        pending, seen, total = [root], {0, toc[b"DSDB"]}, 0
        while pending:
            index = pending.pop()
            if index in seen:
                return False
            read = block(index)
            if 1 << (addresses[index] & 31) < page:
                return False
            seen.add(index)
            following, count = uint(read), uint(read)
            if following:
                pending.append(following)
            for _ in range(count):
                if following:
                    pending.append(uint(read))
                read(2 * uint(read)).decode("utf-16be")
                read(4)  # record code
                kind = read(4)
                if kind in (b"blob", b"ustr"):
                    value = read(uint(read) * (2 if kind == b"ustr" else 1))
                    if kind == b"ustr":
                        value.decode("utf-16be")
                elif kind in (b"bool", b"long", b"shor", b"type", b"comp", b"dutc"):
                    value = read(1 if kind == b"bool" else 8 if kind in (b"comp", b"dutc") else 4)
                    if kind == b"bool" and value not in (b"\0", b"\1"):
                        return False
                else:
                    return False
                total += 1
        return total == records and len(seen) - 2 == nodes and seen == {i for i, a in enumerate(addresses) if a}
    except (ValueError, struct.error):
        return False


def _asset_metadata(ctx, f, rel, index_ok):
    if rel == "INDEX.json":
        metadata = index_ok
    elif rel == "audio/LICENCES.md":
        ctx.sha(f)
        metadata = _file_mime(ctx, f).startswith("text/")
    elif f.name == ".gitkeep":
        return f.stat().st_size == 0
    elif f.name == ".DS_Store":
        ctx.sha(f)
        metadata = _ds_store(f.read_bytes())
    else:
        return False
    if not metadata:
        return False
    result = ctx.sh(["ffprobe", "-v", "quiet", "-protocol_whitelist", "file,pipe", "-show_streams", "-show_error",
                     "-of", "json", str(f.resolve())], timeout=120)
    if result.timed_out or result.truncated or result.rc not in (0, 1):
        return False
    try:
        probe = result.json()
    except ValueError:
        return False
    if not isinstance(probe, dict):
        return False
    streams, error = probe.get("streams"), probe.get("error")
    if result.ok:
        return not error and isinstance(streams, list) and all(isinstance(s, dict) and
            s.get("codec_type") not in ("audio", "video", "subtitle") for s in streams)
    # AVERROR_INVALIDDATA is expected for genuine metadata, not a failed measurement.
    return streams in (None, []) and isinstance(error, dict) and error.get("code") == -1094995529


def _visible_md(text):
    class Visible(HTMLParser):
        void = set("area base br col embed hr img input link meta param source track wbr".split())
        hidden = set("script style template head noscript iframe noembed noframes title".split())
        blocks = set("article aside blockquote div footer h1 h2 h3 h4 h5 h6 header li ol p section ul".split())

        def __init__(self):
            super().__init__(convert_charrefs=False)
            self.stack, self.parts = [], []

        def handle_starttag(self, tag, attrs):
            attrs = dict(reversed(attrs))
            style = re.sub(r"/\*.*?\*/", "", attrs.get("style") or "", flags=re.S)
            hidden = (self.stack and self.stack[-1][1]) or tag in self.hidden or "hidden" in attrs or bool(re.search(
                r"(?:^|;)\s*(?:display\s*:\s*none|visibility\s*:\s*(?:hidden|collapse))\s*(?:!important\s*)?(?:;|$)", style, re.I))
            if tag not in self.void:
                self.stack.append((tag, bool(hidden)))
            self.parts.append("\n" * self.get_starttag_text().count("\n") + ("\n\n" if tag in self.blocks else ""))

        handle_startendtag = handle_starttag  # HTML ignores self-closing syntax on non-void elements.

        def handle_endtag(self, tag):
            for i in range(len(self.stack) - 1, -1, -1):
                if self.stack[i][0] == tag:
                    if not any(t in self.hidden for t, _ in self.stack[i + 1:]):
                        del self.stack[i:]
                    break
            if tag in self.blocks:
                self.parts.append("\n\n")

        def handle_data(self, data):
            self.parts.append("\n" * data.count("\n") if self.stack and self.stack[-1][1] else data)

        def handle_comment(self, data):
            self.parts.append("\n" * data.count("\n"))

        def handle_entityref(self, name):
            self.handle_data(f"&{name};")

        def handle_charref(self, name):
            self.handle_data(f"&#{name};")

    parser = Visible()
    code = re.compile(r"\\[^\n]|^ {0,3}(?P<fence>`{3,}(?=[^`\n]*(?:\n|$))|~{3,})[^\n]*(?:\n|$)"
                      r"|(?<!`)(?P<ticks>`+)(?!`)(?:(?!\n[ \t]*\n).)*?(?<!`)(?P=ticks)(?!`)", re.M | re.S)
    pos = 0
    while match := code.search(text, pos):
        parser.feed(text[pos:match.start()])
        end = match.end()
        # Code is literal text, except inside real HTML attributes, comments or hidden elements.
        if (match["fence"] or match["ticks"]) and not parser.rawdata and not (parser.stack and parser.stack[-1][1]):
            if fence := match["fence"]:
                close = re.search(r"^ {0,3}" + re.escape(fence[0]) + "{" + str(len(fence)) + r",}[ \t]*(?:\n|$)",
                                  text[end:], re.M)
                end = end + close.end() if close else len(text)
            parser.handle_data(text[match.start():end])
        else:
            parser.feed(match.group())
        pos = end
    parser.feed(text[pos:])
    # Unclosed HTML remains buffered and cannot supply documentation.
    return "".join(parser.parts)


def _readme_entries(text):
    """Keep table rows, paragraphs and complete list items separate."""
    entry, indent, blank, table = [], None, False, False
    lines = _visible_md(text).expandtabs().splitlines()
    for n, line in enumerate(lines):
        stripped = line.strip()
        if not stripped:
            blank, table = True, False
            continue
        marker = re.match(r"^(\s*)(?:[-+*]|\d+[.)])\s+", line)
        depth = len(line) - len(line.lstrip())
        table = "|" in stripped and (stripped.startswith("|") or (not marker and (table or (n + 1 < len(lines) and
            re.fullmatch(r"\|?\s*:?-{3,}:?\s*(?:\|\s*:?-{3,}:?\s*)+\|?", lines[n + 1].strip())))))
        standalone = table or re.match(r"^#{1,6}\s", stripped)
        boundary = standalone or (marker and (indent is None or depth <= indent)) \
            or (blank and (indent is None or depth <= indent))
        if entry and boundary:
            yield " ".join(entry)
            entry, indent = [], None
        if marker and indent is None:
            indent = depth
        entry.append(stripped)
        if standalone:
            yield " ".join(entry)
            entry, indent = [], None
        blank = False
    if entry:
        yield " ".join(entry)


def _readme_pairs(text, ids):
    if not ids:
        return set()
    names = "|".join(re.escape(i) for i in sorted(ids, key=len, reverse=True))
    token = re.compile(r"(?<![\w./\\-])(?P<id>" + names + r")(?![\w/\\-]|\.(?!\s|$))"
                       r"|(?<![\w-])(?P<sha>[0-9a-fA-F]{64})(?![\w-])")
    pairs = set()
    lines, prose, columns = _visible_md(text).splitlines(), [], None
    for n, line in enumerate(lines):
        table_line = "|" in line and not re.match(r"^\s*(?:[-+*]|\d+[.)]|#{1,6})\s+", line)
        if table_line and n + 1 < len(lines) and re.fullmatch(
                r"\|?\s*:?-+:?\s*(?:\|\s*:?-+:?\s*)+\|?", lines[n + 1].strip()):
            headers = [re.sub(r"[\s-]+", "", c.lower()) for c in _md_cells(line)]
            id_cols = [i for i, c in enumerate(headers) if c in ("id", "assetid")]
            hash_cols = [i for i, c in enumerate(headers) if c == "assetsha256"] or [
                i for i, c in enumerate(headers) if c == "sha256"]
            columns = (id_cols[0], hash_cols[0]) if len(id_cols) == len(hash_cols) == 1 else ()
        elif columns is not None and table_line:
            cells = _md_cells(line)
            if columns and max(columns) < len(cells):
                asset_id, digest = (cells[i] for i in columns)
                if asset_id in ids and re.fullmatch(r"[0-9a-fA-F]{64}", digest):
                    pairs.add((asset_id, digest.lower()))
        else:
            columns = None
            prose.append(line)
            continue
        prose.append("")
    for entry in (clause for block in _readme_entries("\n".join(prose)) for clause in _md_text(block).split(";")):
        matches = list(token.finditer(entry))
        roles = [m.lastgroup for m in matches]
        for i, match in enumerate(matches):
            if roles[i] == "id" and re.fullmatch(r"[0-9a-fA-F]{64}", match.group()):
                label = re.search(r"\b(sha[- ]?256|(?:asset[- ]?)?id)\s*[:=]?\s*$", entry[:match.start()], re.I)
                roles[i] = ("sha" if label[1].lower().startswith("sha") else "id") if label else None
        if len(matches) == 2:
            for i in range(2):
                if roles[i] is None:
                    other = roles[1 - i]
                    roles[i] = ("sha" if other == "id" else "id") if other else ("id" if i == 0 else "sha")
        pending, kind = set(), None
        for match, role in zip(matches, roles):
            role = role or match.lastgroup
            current = match.group().lower() if role == "sha" else match.group()
            if pending and kind != role:
                if len(pending) == 1:
                    value = next(iter(pending))
                    pairs.add((value, current) if kind == "id" else (current, value))
                pending, kind = set(), None
            else:
                pending.add(current)
                kind = role
    return pairs


def _md_text(text):
    return MARKDOWN.sub(lambda m: m["code"] if m["code"] is not None else _md_text(m["style"] or m["label"]), text).strip()


def _md_cells(line):
    cells = [""]
    for token in re.findall(r"\\.|[^\\|]+|\||\\$", line.strip()):
        if token == "|":
            cells.append("")
        else:
            cells[-1] += "|" if token == r"\|" else token
    if not cells[0]:
        cells.pop(0)
    if cells and not cells[-1]:
        cells.pop()
    return [_md_text(c) for c in cells]


def _md_rows(text, fields=None, *, named=False):
    """Rows of tables with a Fallback column: (selected or named cells, fallback cell)."""
    rows, fb, selected = [], None, []
    lines = _visible_md(text).splitlines()
    for n, ln in enumerate(lines):
        if "|" not in ln:
            fb = None
            continue
        cells = _md_cells(ln)
        if fb is None:
            if n + 1 == len(lines) or not re.fullmatch(r"\|?\s*:?-+:?\s*(?:\|\s*:?-+:?\s*)*\|?", lines[n + 1].strip()):
                continue
            low = [c.lower() for c in cells]
            fb = low.index("fallback") if "fallback" in low else -1
            selected = [i for i, c in enumerate(low) if i != fb and (fields is None or c in fields)]
            continue
        if fb < 0 or set("".join(cells)) <= set("-: "):
            continue
        values = {low[i]: cells[i] for i in selected if i < len(cells)} if named else [cells[i] for i in selected if i < len(cells)]
        rows.append((values, cells[fb] if fb < len(cells) else ""))
    return rows


def _filled(fallback):
    f = fallback.strip().strip("`").lower()
    return bool(f) and f not in ("?", "-", "n/a") and not re.search(
        r"\b(?:tbd|todo|unknown|to\s+be\s+(?:determined|decided|chosen|confirmed))\b", f)


def run(ctx):
    parts = []
    spec = ctx.text("01-plan/SPEC.md")
    kinds = {}
    req, runtime = _spec_map(spec, kinds)
    miss = [p for p in req if not ctx.path(p).exists()
            or (kinds.get(p) == "dir" and not ctx.path(p).is_dir()) or (kinds.get(p) == "file" and not ctx.path(p).is_file())]
    parts.append(("the SPEC 9 folder map exists (parsed from SPEC 9)", len(req) >= 10 and not miss,
                  f"{len(req)} paths, missing or the wrong type {miss}; runtime-only, not required: {[p for p in runtime if not ctx.path(p).exists()]}"))
    for extra in ("08-audit/gate-tests", "08-audit/judge-runs", "data/_rehearsal", "assets/INDEX.json", "README.md"):
        if extra not in req and not ctx.exists(extra):
            parts.append((f"{extra} exists", False, "missing"))
    idxd = ctx.json("assets/INDEX.json", {})
    items = idxd.get("assets") if isinstance(idxd, dict) else idxd
    items = [a for a in items if isinstance(a, dict)] if isinstance(items, list) else []
    ids_ok = bool(items) and all(a.get("id") and isinstance(a.get("sha256"), str) and re.fullmatch(r"[0-9a-f]{64}", a["sha256"])
                                 and isinstance(a.get("path"), str) for a in items) and len({a.get("id") for a in items}) == len(items)
    parts.append(("assets/INDEX.json lists each asset with a unique ID, a path and a SHA-256", ids_ok, f"{len(items)} entries"))
    # re-hash every indexed file here; a missing file fails
    bad, indexed = [], set()
    for a in items:
        f = (ctx.root / str(a.get("path", ""))).resolve()
        if not f.is_file():
            bad.append(f"{a.get('id')}: file missing")
            continue
        indexed.add(str(f))
        if ctx.sha(f) != a.get("sha256"):
            bad.append(f"{a.get('id')}: sha256 differs")
    parts.append(("every indexed asset file is present and re-hashes to its SHA-256", bool(items) and not bad,
                  "; ".join(bad[:3]) or f"{len(items)} re-hashed"))
    unindexed = set()
    for folder in ("assets", "07-outputs"):
        base = ctx.path(folder)
        for f in _asset_files(base):
            rel = f.relative_to(base).as_posix()
            if (folder == "assets" and not _asset_metadata(ctx, f, rel, ids_ok)
                    or folder == "07-outputs" and _output_media(ctx, f)) \
                    and str(f.resolve()) not in indexed:
                unindexed.add(folder + "/" + rel)
    unindexed = sorted(unindexed)
    parts.append(("every asset and output media file is indexed (excluding explicit metadata)", not unindexed,
                  f"{len(unindexed)} not indexed: {unindexed[:3]}"))
    av = ctx.engine("assets", "verify")
    try:
        avd = av.json()
    except ValueError:
        avd = {}
    avd = avd if isinstance(avd, dict) else {}
    parts.append(("engine assets verify agrees: every indexed file hashes right, none missing",
                  av.ok and avd.get("ok") is True and avd.get("missing") == 0 and avd.get("verified") == len(items) > 0,
                  f"verified {avd.get('verified')} of {len(items)}, missing {avd.get('missing')}"))
    readme = ctx.text("README.md")
    pairs = _readme_pairs(readme, {str(a.get("id")) for a in items})
    no_readme = [a.get("id") for a in items if (str(a.get("id")), a.get("sha256")) not in pairs]
    parts.append(("README.md indexes every asset by ID and SHA-256", bool(items) and not no_readme,
                  f"{len(no_readme)} of {len(items)} assets lack an entry pairing their ID and own SHA-256 in README.md: {no_readme[:3]}"))
    parts += _ignore_parts(ctx)
    stack = ctx.text("02-stack/STACK.md")
    routing = ctx.text("04-agents/ROUTING.md")
    rj = ctx.json("04-agents/routing.json", {})
    tools = sorted((ctx.json("02-stack/versions.lock.json", {}) or {}).get("tools", {}) or {})
    srows = _md_rows(stack, {"tool", "command", "choice", "lane"})
    no_tool = [t for t in tools if not any(_filled(fb) and any(re.search(r"(?<![\w.-])" + re.escape(t) + r"(?![\w.-])", c, re.I)
                                                                for c in cells) for cells, fb in srows)]
    parts.append(("STACK.md names every pinned tool in a row with a fallback", bool(tools) and not no_tool,
                  f"{len(tools)} tools; no fallback row for {no_tool}"))
    models = (rj.get("models") if isinstance(rj, dict) else None) or {}
    rrows = {cells["key"]: (cells, fb) for cells, fb in _md_rows(routing, named=True) if cells.get("key")}
    no_model = []
    for key, mdl in models.items():
        cells, fb = rrows.get(key, ({}, None))
        fb = ", ".join(c.strip() for c in fb.split(",")) if fb is not None else None
        want = ", ".join(mdl.get("fallback") or []) if isinstance(mdl, dict) else None
        identity_bad = [field for column, field in (("model", "name"), ("id", "model_id"))
                        if field in mdl and cells.get(column) != mdl[field]] if isinstance(mdl, dict) else ["model"]
        if identity_bad or fb is None or not _filled(fb) or (want and fb.strip() != want) or (want == "" and fb.strip().lower() != "none"):
            no_model.append(f"{key} (wrong or missing {identity_bad}; fallback {fb!r} vs {want!r})")
    parts.append(("ROUTING.md names every routing.json model with its fallback", bool(models) and not no_model,
                  f"{len(models)} models; wrong or missing: {no_model[:3]}"))
    return ctx.all_of(parts)


def _ignore_parts(ctx):
    """Probe .gitignore in a temp repo (git refuses paths beneath symlinks), then check the required real paths."""
    out = []
    gi = ctx.path(".gitignore")
    if not gi.is_file():
        return [(".gitignore exists", False, "missing")]
    ctx.sha(gi)
    tmp = checklib.tempdir("a4-git-")
    try:
        shutil.copyfile(gi, tmp / ".gitignore")
        init = ctx.sh(["git", "-c", "init.defaultBranch=main", "init", "-q", str(tmp)], cache=False)
        for rule, probe in IGNORE_PROBES.items():
            r = ctx.sh(["git", "-C", str(tmp), "-c", "core.excludesFile=/dev/null", "check-ignore", "-v", "--no-index", probe], cache=False)
            src = r.out.strip().split("\t", 1)[0]
            pat = src.split(":", 2)[2] if src.count(":") >= 2 else ""
            ok = init.ok and r.rc == 0 and src.startswith(".gitignore:") and not pat.startswith("!")
            out.append((f".gitignore excludes {rule}", ok, f"git check-ignore exit {r.rc}: {src[:80]}"))
    finally:
        checklib.rmtree(tmp)
    anchors = sorted(p.relative_to(ctx.root).as_posix() for p in ctx.path("04-agents/judges").glob("*/anchors-private")
                     if p.is_dir()) if ctx.path("04-agents/judges").is_dir() else []
    out.append(("the repo has at least one private-anchor folder to protect", bool(anchors), f"{len(anchors)} folders"))
    asset_paths = ("assets",) if ctx.path("assets").is_symlink() else ("assets/raw/", "assets/renders/")
    for path in ("data/engine.sqlite", *asset_paths, *anchors):
        r = ctx.sh(["git", "check-ignore", "-q", path], cache=False)
        t = ctx.sh(["git", "ls-files", "--", path], cache=False)
        out.append((f"the repo ignores {path} and tracks nothing there", r.rc == 0 and t.ok and not t.out.strip(),
                    f"check-ignore exit {r.rc}; tracked {t.out.strip()[:60]}"))
    return out
