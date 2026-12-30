"""Make a vertical Short from already-generated long-form images (no GPU).
projects/<short>/short.json:
  {"title": "...", "voice": "en-US-BrianNeural", "src": "../clock_story/scenes_qwen",
   "hook": ["LINE 1", "LINE 2"], "top_title": "...", "keywords": [...],
   "segments": [{"text": "...", "imgs": ["c035_0_a.png", ...]}, ...]}
Steps: script.json -> tts.py (vo.wav, words.json) -> edit.json (every image used, segment split evenly, hard cuts,
one camera move per segment) -> music_curious.py.  Then: python pipeline/assemble.py projects/<short>
Channel voice: 1) --script-only for every Short  2) qwen_vo.py projects/<short1> projects/<short2> ... (one GPU run)  3) this script again.
usage: python pipeline/make_short_from_long.py projects/<short> [--script-only]"""
import argparse, json, os, subprocess, sys
ap = argparse.ArgumentParser(); ap.add_argument("proj"); ap.add_argument("--rate", default="+12%")
ap.add_argument("--script-only", action="store_true")
ap.add_argument("--engine", default="qwen", choices=["qwen", "kokoro", "edge"]); ap.add_argument("--voice", default="am_michael")
ap.add_argument("--pace", default="1.08"); ap.add_argument("--tempo", default="1.08", help="qwen voice: speed-up for Shorts"); a = ap.parse_args()
P = lambda f: os.path.join(a.proj, f)
S = json.load(open(P("short.json")))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zoomcrop import make as _crop   # "~close" crops are (re)cut here, so a repaired frame never ships with a stale crop
for seg in S["segments"]:
    for im in seg["imgs"]:
        if "~" in im: _crop(os.path.join(a.proj, S["src"]), im)
        assert os.path.exists(os.path.join(a.proj, S["src"], im)), im
import wave as _wave
VOICE_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "sfx")
def clip_len(name):
    with _wave.open(os.path.join(VOICE_DIR, name + ".wav")) as w: return w.getnframes() / w.getframerate()
REACT_AFTER = {o["after"]: o for o in S.get("overlays", []) if o.get("type") == "react" and "after" in o}
bad = [o for o in S.get("overlays", []) if o.get("type") == "react" and "after" not in o]
if bad: sys.exit("react overlays must use {'after': <segment index>} so they play in a gap, never over speech")
json.dump({"title": S["title"], "voice": S.get("voice", "en-US-BrianNeural"),
           "segments": [dict({"text": s["text"]}, **({"pause": round(clip_len(REACT_AFTER[i]["sfx"]) + 0.25, 2)} if i in REACT_AFTER else {}))
                        for i, s in enumerate(S["segments"])]}, open(P("script.json"), "w"), indent=1)
if a.script_only: sys.exit()
py = sys.executable; here = os.path.dirname(os.path.abspath(__file__))
tts_cmd = [py, os.path.join(here, "tts.py"), a.proj] + (["--engine", "kokoro", "--voice", a.voice, "--pace", a.pace] if a.engine == "kokoro" else ["--rate", a.rate])
if a.engine == "qwen":   # the channel voice: takes come from one GPU run for all Shorts, here they are only joined
    tts_cmd = [py, os.path.join(here, "qwen_vo.py"), a.proj, "--join", "--short", "--tempo", str(S.get("tempo", a.tempo))]
subprocess.run(tts_cmd, check=True)
Wd = json.load(open(P("words.json"))); seg_t = Wd["seg_t"] + [Wd["total"] + 0.5]
MOVES = ["push", "drift_r", "drift", "drift_l", "pull"]
shots = []
for i, seg in enumerate(S["segments"]):
    t0, t1 = seg_t[i], seg_t[i + 1]; n = len(seg["imgs"])
    for k, im in enumerate(seg["imgs"]):
        shots.append({"img": im, "at": round(t0 + k * (t1 - t0) / n, 3), "move": "punch" if i == 0 and k == 0 else MOVES[i % len(MOVES)],
                      "group": i, **({"transition": "cut"} if k or i else {})})
seg_end = {i: max(w["t"] + w["d"] for w in Wd["words"] if w["seg"] == i) for i in range(len(S["segments"]))}
reacts = []
for i, o in sorted(REACT_AFTER.items()):
    at = round(seg_end[i] + 0.06, 2); ln = clip_len(o["sfx"])
    if ln > 1.6: sys.exit(f"reaction clip {o['sfx']} is {ln:.1f}s; use a short one (<=1.6s) so the pause stays snappy")
    nxt = min([w["t"] for w in Wd["words"] if w["t"] > seg_end[i] + 0.01] or [1e9])
    if at + ln > nxt + 0.02: sys.exit(f"reaction after segment {i} would overlap the next line ({at + ln:.2f} > {nxt:.2f})")
    reacts.append(dict({k: v for k, v in o.items() if k != "after"}, at=at, dur=round(max(1.0, ln), 2)))
first_react = min([r["at"] for r in reacts if r["at"] < seg_end[0] + 0.2] or [None]) if 0 in REACT_AFTER else None
E0 = {"layout": "panel", "panel_y": 520, "scene_dir": S["src"], "output": "final_short.mp4", "captions": True,
      "caption_style": {"y": 1520, "size": 108, "max_w": 980, "words": 3, "highlight": False, "pop": True, "stroke": 22},
      "music_volume": 0.075, "vo_volume": 1.15, "hook": {"lines": S["hook"], "until": round(first_react, 2) if first_react else 2.6}, "top_title": S.get("top_title", ""),
      "keywords": S.get("keywords", []), "shots": shots,
      # overlays may be anchored to a segment: {"seg": 3, "off": 0.4, ...} -> absolute time after TTS
      "overlays": [dict({k: v for k, v in o.items() if k not in ("seg", "off", "dur")},
                        **({"at": round(seg_t[o["seg"]] + o.get("off", 0.3), 2)} if "seg" in o else {}),
                        **({"until": round(seg_t[o["seg"]] + o.get("off", 0.3) + o["dur"], 2)} if "dur" in o else {}))
                   for o in S.get("overlays", []) if o.get("type") != "react"] + reacts}
if S.get("full"):   # full-screen vertical art (market review 2026-12-29: breakout Shorts fill the screen; no blurred bars, no title strip)
    for k in ("layout", "panel_y", "top_title"): E0.pop(k)
    E0["caption_style"].update(y=1400, size=112, max_w=900)      # above the Shorts buttons and channel name
    if "hook_y" in S: E0["hook"]["y"] = S["hook_y"]
    for o in E0["overlays"]:
        if o["type"] == "react": o.setdefault("y", 285)   # the free space above the heads, where the hook card was
json.dump(E0, open(P("edit.json"), "w"), indent=1)
subprocess.run([py, os.path.join(here, "music_explainer.py"), P("music.wav"), "--seconds", str(round(Wd["total"] + 3, 1)), "--style", "groove"], check=True)
print(len(shots), "shots, avg", round(seg_t[-1] / len(shots), 2), "s, length", round(Wd["total"], 1), "s")
