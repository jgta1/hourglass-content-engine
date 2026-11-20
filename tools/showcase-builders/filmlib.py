"""Shared helpers for building the three showcase films from real provider word timings."""
import json, os, re, hashlib, shutil, html

PACK = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


class Film:
    def __init__(self, slug, offset=0.15, narration="narration-provider-original.mp3", timings="word-timings.json", timing_label=None):
        self.slug = slug
        self.narration = "assets/audio/generated/" + narration
        self.timings_file = "assets/audio/generated/" + timings
        self.dir = os.path.join(PACK, "projects", slug)
        self.offset = offset
        rawj = json.load(open(os.path.join(self.dir, self.timings_file)))
        raw = rawj["words"]
        self.timing_source = rawj.get("source", "provider_character_alignment")
        self.timing_label = timing_label or ("Take B provider alignment" if self.timing_source == "provider_character_alignment" else "local transcription of recovered Take B provider audio")
        self.words = [dict(w, start=round(w["start"] + offset, 3), end=round(w["end"] + offset, 3)) for w in raw]
        self.events = []
        self.sfx_starts = {}

    def t(self, i):
        return self.words[i]["start"]

    def e(self, i):
        return self.words[i]["end"]

    def find(self, word, after=0):
        for i in range(after, len(self.words)):
            if re.sub(r"[^\w'-]", "", self.words[i]["word"]).lower() == re.sub(r"[^\w'-]", "", word).lower():
                return i
        raise KeyError(word)

    def ev(self, id, time, desc):
        self.events.append({"id": id, "visual_time_sec": round(time, 3), "description": desc})
        return time

    # ---------------- captions: explicit phrase wraps from provider timings
    def captions(self, breaks, max_line=26):
        """breaks: word indices where a new caption starts (0 implied). Two balanced lines at most."""
        starts = sorted(set([0] + breaks))
        chunks = []
        for k, s in enumerate(starts):
            e = (starts[k + 1] if k + 1 < len(starts) else len(self.words)) - 1
            idx = list(range(s, e + 1))
            words = [self.words[i]["word"] for i in idx]
            lines = [idx]
            if len(" ".join(words)) > max_line:
                best = None
                for cut in range(1, len(words)):
                    a, b = " ".join(words[:cut]), " ".join(words[cut:])
                    score = max(len(a), len(b))
                    if best is None or score < best[0]:
                        best = (score, [idx[:cut], idx[cut:]])
                lines = best[1]
            start = self.t(s)
            end = self.t(starts[k + 1]) if k + 1 < len(starts) else self.e(len(self.words) - 1) + 0.5
            end = min(end, self.e(e) + 0.9)
            text_lines = [" ".join(self.words[i]["word"] for i in ln) for ln in lines]
            chunks.append({"text": " / ".join(text_lines), "lines": text_lines, "line_idx": lines, "start": round(start, 3), "end": round(end, 3)})
        self.caps = chunks
        return chunks

    def caption_html(self):
        out = []
        for i, c in enumerate(self.caps):
            spans = "".join('<span class="ln">' + " ".join(f'<span class="w" data-hg-word>{html.escape(self.words[j]["word"])}</span>' for j in ln) + '</span>' for ln in c["line_idx"])
            out.append(f'<p class="caption" id="cap-{i}">{spans}</p>')
        return "\n".join(out)

    def caption_js(self):
        rows = []
        for i, c in enumerate(self.caps):
            ws = ",".join(f"{self.t(j):.3f}" for ln in c["line_idx"] for j in ln)
            rows.append(f"HG.wordCaption(tl,'#cap-{i}',{{start:{c['start']},end:{c['end']},words:[{ws}]}});")
        return "\n".join(rows)

    # ---------------- media
    def vo_node(self):
        last = self.words[-1]["end"]
        dur = round(last - self.offset + 0.6, 3)
        self.vo = {"file": self.narration, "data_start": self.offset, "data_media_start": 0, "data_duration": dur}
        return f'<audio id="vo" src="{self.narration}" data-start="{self.offset}" data-duration="{dur}" data-media-start="0" data-volume="1" data-audio-group="voiceover"></audio>'

    def music_node(self, track, duration, volume, segments=None, fade_in=1.2, fade_out=2.4, track_offset=0.0):
        """segments: [(start, end, fade_in, fade_out)] in film seconds; the track keeps its own clock across a drop-out."""
        src_cache = os.path.join(PACK, ".work/music-cache", track + ".mp3")
        dst = os.path.join(self.dir, "assets/audio/music", track + ".mp3")
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        if not os.path.exists(dst):
            shutil.copyfile(src_cache, dst)
        segments = segments or [(0, duration, fade_in, fade_out)]
        self.music = {"track": track, "file": f"assets/audio/music/{track}.mp3", "volume": volume, "segments": segments, "track_offset": track_offset}
        nodes = []
        for k, seg in enumerate(segments):
            a, b, fi, fo = seg[:4]
            vol = seg[4] if len(seg) > 4 else volume  # per-section level; sections of one track crossfade over a short overlap
            nid = "music" if k == 0 else f"music-{k + 1}"
            nodes.append(f'<audio id="{nid}" src="assets/audio/music/{track}.mp3" data-start="{a}" data-duration="{round(b - a, 3)}" data-media-start="{round(a + track_offset, 3)}" data-fade-in="{fi}" data-fade-out="{fo}" data-volume="{vol}" data-audio-group="music"></audio>')
        return "\n".join(nodes)

    def sfx_nodes(self, volumes=None):
        cue = json.load(open(os.path.join(self.dir, "music-cue-sheet.json")))
        nodes = []
        evmap = {e["id"]: e["visual_time_sec"] for e in self.events}
        for s in cue["sfx"]:
            start = round(evmap[s["visible_action_id"]], 3)
            s["start"] = start
            vol = (volumes or {}).get(s["id"], 1.0)
            nodes.append(f'<audio id="{s["id"]}" src="{s["file"]}" data-start="{start}" data-duration="{s["duration"]}" data-volume="{vol}" data-audio-group="sfx"></audio>')
        json.dump(cue, open(os.path.join(self.dir, "music-cue-sheet.json"), "w"), indent=2, ensure_ascii=False)
        self.cue = cue
        return "\n".join(nodes)

    # ---------------- records
    def write_records(self, duration, shots_camera, timing_note=""):
        d = self.dir
        json.dump({"source": self.timing_source, "offset_sec": self.offset,
                   "note": f"{self.timing_label} shifted by the narration placement offset; cue on word starts.",
                   "words": self.words}, open(os.path.join(d, "word-timings.json"), "w"), indent=1, ensure_ascii=False)
        sm = {"project_id": self.slug,
              "timing_source": f"{self.timings_file} ({self.timing_label}) + {self.offset} s placement offset. {timing_note}",
              "duration_sec": duration, "narration_placement": self.vo,
              "captions": [{"text": c["text"], "start": c["start"], "end": c["end"]} for c in self.caps],
              "events": sorted(self.events, key=lambda e: e["visual_time_sec"])}
        json.dump(sm, open(os.path.join(d, "sync-map.json"), "w"), indent=1, ensure_ascii=False)
        # visual-story shot cameras: keep subjects, update camera entries to the built framing
        vs = json.load(open(os.path.join(d, "visual-story.json")))
        vs["shots"] = shots_camera
        json.dump(vs, open(os.path.join(d, "visual-story.json"), "w"), indent=2, ensure_ascii=False)

    def write_ledger(self, music_meta, illustration_desc, media=(), policy=None, paid_calls=1, approved_on="2026-11-11"):
        d = self.dir
        assets = []
        vo = os.path.join(d, self.vo["file"])
        intent = json.load(open(os.path.join(d, "assets/audio/generated/generation-intent.json")))
        assets.append({"id": "A01", "type": "narration", "file": self.vo["file"], "sha256": sha(vo),
                       "source": "ElevenLabs eleven_v4, Hourglass Signal AU 01",
                       "usage_basis": "Narration produced for this film",
                       "provider_receipt_sha256": intent.get("audio_sha256")})
        sp = getattr(self, "splice", None)
        if sp:  # a provider pickup spliced into the original take: describe the splice and register the pickup's own original
            pk_dir = os.path.join(d, sp["pickup_dir"])
            pk_intent = json.load(open(os.path.join(pk_dir, "generation-intent.json")))
            assets[-1].update(source=(f"Spliced locally with ffmpeg from two ElevenLabs eleven_v4 Take B generations (voice 8NHcqrc9YdLfrfDMi8tb): the original take "
                                      f"up to {sp['cut_at_sec']} s, inside the pause before "
                                      f"'{sp['first_words']}', then the ending pickup from {sp['pickup_from_sec']} s. "
                                      f"No gain change (both segments -17.8 LUFS); re-encoded MP3 192 kb/s. Word timings: both provider alignments ({self.timings_file})."),
                              usage_basis="Original narration and ending pickup produced for this film",
                              provider_receipt_sha256=[intent.get("audio_sha256"), pk_intent.get("audio_sha256")])
            assets.append({"id": "A02", "type": "narration_pickup_original", "file": sp["pickup_dir"] + "/narration-provider-original.mp3",
                           "sha256": sha(os.path.join(pk_dir, "narration-provider-original.mp3")),
                           "source": f"ElevenLabs eleven_v4, house preset Take B; request {pk_intent.get('request_id')}; {pk_intent.get('characters')} characters; receipt {sp['pickup_dir']}/generation-intent.json",
                           "usage_basis": "Spliced into A01; kept as the provider original", "provider_receipt_sha256": pk_intent.get("audio_sha256")})
        mf = os.path.join(d, self.music["file"])
        assets.append({"id": "MU1", "type": "music", "file": self.music["file"], "sha256": sha(mf), "source": music_meta["source"],
                       "usage_basis": "CC-BY-4.0; credit required: " + music_meta["credit"],
                       "distribution": "Credited with-music MP4 only; raw library file omitted from editable exports."})
        for s in self.cue["sfx"]:
            f = os.path.join(d, s["file"])
            assets.append({"id": s["id"], "type": "sfx", "file": s["file"], "sha256": sha(f),
                           "source": f"procedural: npm run sfx (recipe {s['recipe']}, seed {s['seed']})", "usage_basis": "Hourglass-generated locally"})
        for m in media:
            assets.append(dict(m, sha256=sha(os.path.join(d, m["file"]))))
        ledger = {"schema_version": 1, "project_id": self.slug,
                  "policy": policy or "All picture is original code illustration unless listed as media below.",
                  "assets": assets,
                  "illustration": {"id": "M10", "type": "code_illustration", "description": illustration_desc, "rights": "Hourglass-owned"},
                  "generated_media": [], "paid_media_calls": paid_calls}
        json.dump(ledger, open(os.path.join(d, "media-ledger.json"), "w"), indent=2, ensure_ascii=False)


HEAD = """<!DOCTYPE html>
<html lang="en" data-resolution="portrait"><head>
<meta charset="utf-8"><meta name="viewport" content="width=1080,height=1920">
<title>{title}</title>
<script src="assets/gsap.min.js"></script>
<script src="assets/hourglass-motion.js"></script>
<style>
@font-face{{font-family:Instrument;src:url('assets/hourglass-instrument-serif-400-latin.woff2')}}
@font-face{{font-family:Hanken;src:url('assets/hourglass-hanken-grotesk-latin.woff2')}}
@font-face{{font-family:Plex;src:url('assets/hourglass-ibm-plex-mono-400-latin.woff2')}}
*{{box-sizing:border-box}}html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:{bg}}}
#root{{position:relative;width:100%;height:100%;color:#f7f6f2;overflow:hidden;background:{bg}}}
.abs{{position:absolute}}
#picture{{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden}}
#world{{position:absolute;left:0;top:0;width:{ww}px;height:{wh}px}}
#world svg{{display:block}}
.serif{{font-family:Instrument,serif}}.mono{{font-family:Plex,monospace}}.sans{{font-family:Hanken,sans-serif}}
#band{{position:absolute;left:0;top:1150px;width:1080px;height:770px;background:linear-gradient(180deg,rgba(10,20,18,0) 0%,rgba(10,20,18,.88) 9%,{bg} 20%)}}
#rail{{left:86px;top:1366px;font:20px/1.3 Plex,monospace;color:#9fb3a6;letter-spacing:.4px;width:820px}}
.caption{{position:absolute;left:86px;top:1196px;width:830px;margin:0;font:600 52px/1.22 Hanken,sans-serif;letter-spacing:-.4px;opacity:0}}
.caption .ln{{display:block}}.caption .w{{display:inline-block;will-change:transform}}
{extra_css}
</style></head><body>
"""


def enforce_min_font(svg, mins, default=27):
    """Raise essential label sizes per set so they render >= 27 px (9 px on a 360-px phone).
    mins: {'A': world_min, ...}; chunks are split on '<!-- SET ' comments."""
    import re
    parts = svg.split('<!-- SET ')
    out = [parts[0]]
    for chunk in parts[1:]:
        m = re.search(r'<g id="set([A-Z])"', chunk)
        mn = mins.get(m.group(1) if m else None, default)
        def bump_tag(tag):
            fm = re.search(r'font-size="([\d.]+)"', tag)
            if not fm or float(fm.group(1)) >= mn:
                return tag
            old = float(fm.group(1))
            tag = tag.replace(fm.group(0), f'font-size="{mn}"')
            if mn / old > 1.2:
                tag = re.sub(r'letter-spacing="[\d.]+"', 'letter-spacing="1"', tag)
            return tag
        chunk = re.sub(r'<text[^>]*data-hg-essential[^>]*>', lambda k: bump_tag(k.group(0)), chunk)
        chunk = re.sub(r'<g id="(credits|ctx2)"[^>]*>', lambda k: bump_tag(k.group(0)), chunk)
        out.append(chunk)
    return '<!-- SET '.join(out)


def allow_overlap(svg, ids, reason):
    """Mark every <text> inside the named groups as intentional layering (the audit does not inherit it)."""
    import re
    for gid in ids:
        start = svg.index(f'<g id="{gid}"')
        depth, i = 0, start
        for m in re.finditer(r'<g[\s>]|</g>', svg[start:]):
            depth += 1 if m.group(0) != '</g>' else -1
            if depth == 0:
                end = start + m.end(); break
        block = svg[start:end].replace('<text ', f'<text data-layout-allow-overlap="{reason}" ')
        svg = svg[:start] + block + svg[end:]
    return svg


def atmosphere(dur, seed=7, glow="16,163,127", warm="224,164,58"):
    """Shared immersive layer (owner review 16 Nov 2026: films should feel atmospheric, not flat panes).
    Returns (back_html, front_html, css, js). Back sits behind #picture (breathing glow + drifting dust);
    front sits above it (film grain + vignette). All scenery: non-essential, no text."""
    import random
    rnd = random.Random(seed)
    dots = []
    for k in range(18):
        x, y, r = rnd.randint(40, 1040), rnd.randint(120, 1500), rnd.choice([1.6, 2.2, 2.8, 3.4])
        o = rnd.choice([.18, .26, .34])
        dots.append(f'<circle id="dust{k}" cx="{x}" cy="{y}" r="{r}" fill="rgba({glow},{o})"/>')
    back = ('<div id="atmoBack" data-hg-layer="scenery" aria-hidden="true">'
            '<div id="glowA"></div><div id="glowB"></div>'
            f'<svg id="dust" width="1080" height="1920" viewBox="0 0 1080 1920">{"".join(dots)}</svg></div>')
    front = ('<div id="atmoFront" data-hg-layer="scenery" aria-hidden="true">'
             '<svg id="grain" width="1080" height="1920"><filter id="grainF"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" stitchTiles="stitch"/>'
             '<feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .55 0"/></filter><rect width="1080" height="1920" filter="url(#grainF)"/></svg>'
             '<div id="vignette"></div></div>')
    css = (f"#atmoBack,#atmoFront{{position:absolute;left:0;top:0;width:1080px;height:1920px;pointer-events:none}}"
           f"#glowA{{position:absolute;left:-200px;top:-260px;width:1480px;height:1500px;background:radial-gradient(circle at 50% 50%,rgba({glow},.20),rgba({glow},0) 60%)}}"
           f"#glowB{{position:absolute;left:300px;top:700px;width:1100px;height:1000px;background:radial-gradient(circle at 50% 50%,rgba({warm},.07),rgba({warm},0) 62%)}}"
           f"#dust{{position:absolute;left:0;top:0}}#grain{{position:absolute;left:0;top:0;opacity:.07;mix-blend-mode:overlay}}"
           f"#vignette{{position:absolute;inset:0;background:radial-gradient(ellipse 75% 60% at 50% 40%,rgba(0,0,0,0) 55%,rgba(0,0,0,.5) 100%)}}")
    n = max(1, int(dur // 4))
    js = (f"tl.fromTo('#glowA',{{opacity:1,scale:1}},{{opacity:.62,scale:1.06,duration:4,repeat:{n},yoyo:true,ease:'sine.inOut',immediateRender:false}},0);"
          f"tl.fromTo('#glowB',{{opacity:.5,x:0}},{{opacity:1,x:-120,duration:{dur / 2:.2f},repeat:1,yoyo:true,ease:'sine.inOut',immediateRender:false}},0);"
          + "".join(f"tl.fromTo('#dust{k}',{{y:0,x:0}},{{y:{-rnd.randint(140, 320)},x:{rnd.randint(-40, 40)},duration:{dur:.2f},ease:'none',immediateRender:false}},0);" for k in range(18)))
    return back, front, css, js
