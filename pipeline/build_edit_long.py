"""Build edit.json for a long-form video from script.json + words.json + picks.json.
picks.json: {"g001": ["g001_a.png", "g001_c.png"], ...}
Default (SDXL): best 1-2 images per shot, best first; long segments get both picks (a cut halfway).
--sequence (Qwen pose swaps): every listed image is used in order, the segment split evenly between them, hard cuts,
one shared slow camera drift per segment. Keys g001.. map to segment 0.. when there is no shots.json.
Chapter cards are automatic; number callouts come from callouts.json ([["regex", "TEXT"], ...]) if present.
usage: python pipeline/build_edit_long.py projects/<name> [--sequence] [--scene-dir scenes_qwen]"""
import json, os, re, sys, argparse
ap = argparse.ArgumentParser(); ap.add_argument("proj"); ap.add_argument("--sequence", action="store_true")
ap.add_argument("--scene-dir", default="scenes_long"); a = ap.parse_args()
proj = a.proj; P = lambda f: os.path.join(proj, f)
S = json.load(open(P("script.json"))); Wd = json.load(open(P("words.json")))
picks = json.load(open(P("picks.json")))
from zoomcrop import make as _crop   # "<frame>~close.png" camera variants are cut from their frame here
for _v in picks.values():
    for _im in _v:
        if "~" in _im: _crop(os.path.join(proj, a.scene_dir), _im.split("@", 1)[0])
# safety: the voiceover must say every script line exactly once, in order (catches repeated/missing TTS clips)
_n = lambda t: [w for w in (re.sub(r"[^a-z0-9']", "", x.lower().replace("\u2019", "'")).strip("'") for x in re.split(r"[\s\-\u2014]+", t)) if w]
_bad = [i for i, seg in enumerate(S["segments"]) if _n(seg["text"]) != _n(" ".join(w["w"] for w in Wd["words"] if w.get("seg") == i))]
if _bad: sys.exit(f"voiceover does not match the script in segments {_bad}; re-run qwen_vo.py")
seg_t = Wd["seg_t"] + [Wd["total"] + 0.5]
by_seg = {}
if os.path.exists(P("shots.json")):
    for sh in json.load(open(P("shots.json"))): by_seg.setdefault(sh["seg"], []).append(sh["id"])
else:
    for gid in picks: by_seg.setdefault(int(gid[1:]) - 1, []).append(gid)
MOVES = ["drift", "drift_r", "drift", "drift_l"] if a.sequence else ["push", "right", "pull", "left", "up", "push", "down"]
out_shots, overlays, m = [], [], 0
for i, seg in enumerate(S["segments"]):
    t0, t1 = seg_t[i], seg_t[i + 1]
    imgs = [im for sid in by_seg.get(i, []) for im in picks.get(sid, [])]
    if not imgs:
        continue
    if a.sequence:
        # sync (owner 2026-12-14): "img.png@word" starts that image on the first matching word of the line
        # (from the previous anchor on), so the picture changes exactly when the narrator names its subject.
        # Images without an anchor share the time between anchors evenly.
        words = [w for w in Wd["words"] if w.get("seg") == i]
        starts, last = [None] * len(imgs), t0
        for k, im in enumerate(imgs):
            if "@" in im:
                key = _n(im.split("@", 1)[1])[0]
                hit = next((w for w in words if w["t"] >= last - 0.01 and _n(w["w"])[:1] == [key]), None)
                if hit is None: sys.exit(f"segment {i}: anchor word '{key}' not found in: {seg['text']}")
                starts[k] = last = max(t0, hit["t"] - 0.12)
        starts[0] = t0 if starts[0] is None else starts[0]
        bounds = [k for k, v in enumerate(starts) if v is not None] + [len(imgs)]
        for b0, b1 in zip(bounds, bounds[1:]):
            end = starts[b1] if b1 < len(imgs) else t1
            for k in range(b0 + 1, b1):
                starts[k] = starts[b0] + (k - b0) * (end - starts[b0]) / (b1 - b0)
        for k, im in enumerate(imgs):
            out_shots.append({"img": im.split("@", 1)[0], "at": round(starts[k], 3), "move": MOVES[m % len(MOVES)],
                              "group": i, **({"transition": "cut"} if k else {})})
        m += 1
    else:
        use = imgs[:2] if (t1 - t0) > 5.0 and len(imgs) > 1 else imgs[:1]
        for k, im in enumerate(use):
            out_shots.append({"img": im, "at": round(t0 + k * (t1 - t0) / len(use), 3), "move": MOVES[m % len(MOVES)]})
            m += 1
    ch = seg.get("ch")
    if ch and i > 0:
        kicker, _, title = ch.partition(":")
        if not title: kicker, title = "CHAPTER", ch
        overlays.append({"type": "chapter", "kicker": kicker.strip().upper(), "text": title.strip().upper(), "at": t0 + 0.2, "until": t0 + 3.6})
# diagram cards with labels/plaques along the bottom would collide with the captions: hide captions while they show
def _busy_bottom(im):
    try:
        from PIL import Image; import numpy as np
        g = np.asarray(Image.open(os.path.join(proj, a.scene_dir, im)).convert("L").resize((1920, 1080))).astype(float)
        return g[860:1060].std() > 20
    except Exception:
        return False
for k, sh in enumerate(out_shots):
    if sh["img"].startswith("d_") and sh["img"].endswith(".png") and _busy_bottom(sh["img"]):
        end = out_shots[k + 1]["at"] if k + 1 < len(out_shots) else seg_t[-1]
        overlays.append({"type": "caption_move", "caption_y": 5000, "at": sh["at"], "until": end})
# number callouts: big pop-in text for key figures (per project)
CALL = json.load(open(P("callouts.json"))) if os.path.exists(P("callouts.json")) else []
for i, seg in enumerate(S["segments"]):
    first = [im for sid in by_seg.get(i, []) for im in picks.get(sid, [])][:1]
    if first and first[0].startswith("d"): continue   # diagram cards already show the number; no duplicate callout
    for pat, txt in CALL:
        if re.search(pat, seg["text"], re.I):
            overlays.append({"type": "tag", "text": txt, "at": seg_t[i] + 0.3, "until": seg_t[i + 1] - 0.1, "x": 960, "y": 760, "size": 120})
            break
# chapter cards sit top-left, right over a character's face (microwave preview 2026-12-19): when any image under the
# card has a character (its qshots ref is not "blank"), drop the card to the lower third, just above the captions
_refs = {}
for _f in os.listdir(proj):
    if _f.startswith("qshots") and _f.endswith(".json"):
        for _s in json.load(open(P(_f))): _refs.setdefault(_s["id"], _s.get("ref", ""))
_root = lambda im: re.sub(r"_[a-z](~\w+)?\.png$", "", im)
for o in overlays:
    if o["type"] != "chapter": continue
    under = [s["img"] for j, s in enumerate(out_shots) if s["at"] < o["until"] and (j + 1 == len(out_shots) or out_shots[j + 1]["at"] > o["at"])]
    if any(_refs.get(_root(im), "blank") not in ("blank", "") for im in under): o["y"] = 730
E0 = {"format": "long", "captions": True,
      "caption_style": {"y": 1000, "size": 64, "max_w": 1500, "words": 6, "highlight": False, "pop": False, "stroke": 14, "gap": 2.0}, "music_volume": 0.075, "vo_volume": 1.15, "scene_dir": a.scene_dir,
      "output": "final_long.mp4", "keywords": [], "shots": out_shots, "overlays": overlays}
if os.path.exists(P("hook.json")): E0["hook"] = json.load(open(P("hook.json")))   # {"lines": [l1, l2], "until": 2.8}
json.dump(E0, open(P("edit.json"), "w"), indent=1)
print(len(out_shots), "cuts,", len(overlays), "overlays, avg cut", round(seg_t[-1] / max(1, len(out_shots)), 2), "s")
