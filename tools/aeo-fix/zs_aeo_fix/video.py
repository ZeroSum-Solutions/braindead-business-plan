"""Video answers (ZAB-130): YouTube metadata and VideoObject markup that answer the same questions as the pages.

Input: one video record (video.json) the owner approves:
  {"question": "How are sgraffito mugs made?", "youtube_id": "abc123XYZ_0", "page": "https://site/page",
   "upload_date": "2026-11-20", "duration_seconds": 214, "summary": "A 40-60 word direct answer, approved",
   "chapters": [["0:00", "Throwing the mug"], ["1:12", "Carving"]], "transcript": "optional full text",
   "thumbnail": "https://..."}
Output: a YouTube title (the question itself, which is what people and engines search), a description that opens
with the approved answer and links the page, chapters in the format YouTube reads, and VideoObject JSON-LD with
key moments (Clip) for the page that embeds the video. No copy is invented: the answer comes from `summary`.
"""
import re

TIME = re.compile(r"^(?:(\d+):)?(\d{1,2}):([0-5]\d)$")


class VideoError(ValueError):
    pass


def seconds(t):
    m = TIME.match(t.strip())
    if not m:
        raise VideoError(f"chapter time {t!r} must look like 0:00 or 1:02:03")
    h, mi, s = int(m.group(1) or 0), int(m.group(2)), int(m.group(3))
    if m.group(1) and mi > 59:
        raise VideoError(f"chapter time {t!r} has more than 59 minutes")
    return h * 3600 + mi * 60 + s


def iso_duration(sec):
    h, rem = divmod(int(sec), 3600)
    m, s = divmod(rem, 60)
    return "PT" + (f"{h}H" if h else "") + (f"{m}M" if m else "") + f"{s}S"


def build(v, facts):
    for k in ("question", "youtube_id", "page", "upload_date", "duration_seconds", "summary"):
        if not v.get(k):
            raise VideoError(f"video.json needs {k}")
    try:
        duration = int(v["duration_seconds"])
    except (TypeError, ValueError):
        raise VideoError("duration_seconds must be a whole number") from None
    words = len(v["summary"].split())
    rows = v.get("chapters") or []
    if not isinstance(rows, list) or not all(isinstance(c, (list, tuple)) and len(c) == 2 for c in rows):
        raise VideoError("chapters is a list of [time, title] pairs")
    chapters = [(seconds(str(t)), str(title)) for t, title in rows]
    if any(s >= duration for s, _ in chapters):
        raise VideoError("a chapter starts after the end of the video")
    if chapters and chapters[0][0] != 0:
        raise VideoError("YouTube needs the first chapter at 0:00")
    if any(b[0] - a[0] < 10 for a, b in zip(chapters, chapters[1:])):
        raise VideoError("YouTube chapters must be at least 10 seconds apart")
    if 0 < len(chapters) < 3:
        raise VideoError("YouTube needs at least 3 chapters, or none")
    title = v["question"].strip()[:100]
    url = f"https://www.youtube.com/watch?v={v['youtube_id']}"
    desc = [v["summary"].strip(), "", f"More: {v['page']}", ""]
    if chapters:
        desc += [f"{t} {title_}" for (t, title_) in v["chapters"]] + [""]
    desc.append(f"{facts['name']} · {facts['url']}/")
    node = {"@context": "https://schema.org", "@type": "VideoObject", "name": title, "description": v["summary"].strip(),
            "thumbnailUrl": v.get("thumbnail") or f"https://i.ytimg.com/vi/{v['youtube_id']}/hqdefault.jpg",
            "uploadDate": v["upload_date"], "duration": iso_duration(duration),
            "embedUrl": f"https://www.youtube.com/embed/{v['youtube_id']}", "contentUrl": url,
            "publisher": {"@type": "Organization", "name": facts["name"], "url": facts["url"] + "/"}}
    if v.get("transcript"):
        node["transcript"] = v["transcript"]
    if chapters:
        ends = [c[0] for c in chapters[1:]] + [duration]
        node["hasPart"] = [{"@type": "Clip", "name": t, "startOffset": s, "endOffset": e, "url": f"{url}&t={s}s"}
                           for (s, t), e in zip(chapters, ends)]
    notes = [] if 40 <= words <= 60 else [f"summary is {words} words; 40-60 reads best as the opening answer"]
    return {"youtube": {"title": title, "description": "\n".join(desc)}, "jsonld": node, "notes": notes}
