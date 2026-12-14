"""Turn script.json shot codes (B:/S:/E:) into Kaggle qshots, adding pose/zoom swaps so no image holds longer than --max-hold s.
usage: python pipeline/plan_qshots.py projects/<name> [--max-hold 3.2] [--parts 2]
       [--segs 48-90 --prefix d --out qshots_part2b.json]   (re-plan a segment range only; updates those picks)
writes qshots_partN.json and picks.json (segment -> ordered image list).
Budget: ~5 min/image on Kaggle T4 x2 (~30 free GPU h/week). 3.2 s holds ~= 130 images for a 6.5 min video."""
import json, os, sys, argparse
ap = argparse.ArgumentParser(); ap.add_argument("proj"); ap.add_argument("--max-hold", type=float, default=3.2); ap.add_argument("--parts", type=int, default=2)
ap.add_argument("--segs"); ap.add_argument("--prefix", default="c"); ap.add_argument("--out")
a = ap.parse_args(); P = lambda f: os.path.join(a.proj, f)
S = json.load(open(P("script.json"))); D = json.load(open(P("words.json")))
seg_t = D["seg_t"] + [D["total"]]
# Padding for long lines. Camera variants are local crops ("Z:", pipeline/zoomcrop.py), never Qwen edits:
# Qwen "same scene, camera closer" edits drifted in colour/contrast and dropped objects (owner 2026-12-14).
EXTRA = ["E: same scene and camera, the main character now looks straight at the viewer with raised eyebrows",
         "Z: close",
         "E: same scene and camera, the main character gestures with one open hand as if explaining",
         "Z: right"]
EXTRA_EMPTY = ["Z: close", "Z: left", "Z: right", "Z: top"]
shots, picks, k = [], {}, 0
lo, hi = (map(int, a.segs.split("-")) if a.segs else (0, len(S["segments"]) - 1))
for i, seg in enumerate(S["segments"]):
    if not lo <= i <= hi: continue
    dur = seg_t[i + 1] - seg_t[i]
    codes = list(seg["shots"])
    # D: diagram card (scenes_qwen/<name>.png), K: Byte pose composite (k_<seg>_<pose>.png), M: map clip (<name>.mp4).
    # These are made locally, not on Kaggle; extra pose/zoom swaps are only added to segments with a generated image.
    has_gen = any(c.split(":", 1)[0] in ("B", "S", "C") for c in codes)
    # character edits ("looks at the viewer", "gestures") on an empty scene invent a person (moon_story c013_2, c062_1)
    # or give an animal a human hand (c038_2): scenes with nobody in them only get camera moves
    has_char = any(c.split(":", 1)[0] in ("B", "C") or (c.startswith("S:") and "no people" not in c.lower()) for c in codes)
    pool = EXTRA if has_char else EXTRA_EMPTY
    while has_gen and dur / len(codes) > a.max_hold:
        codes.append(pool[k % len(pool)]); k += 1
    ids = []
    for j, c in enumerate(codes):
        kind, prompt = c.split(":", 1)
        name = prompt.split("|")[0].strip()
        if kind == "D": ids.append(f"{name}.png"); continue
        if kind == "K": ids.append(f"k_{i:03d}_{name.split('_')[0]}.png"); continue
        if kind == "M": ids.append(f"{name}.mp4"); continue
        if kind == "Z":   # local crop of the latest generated frame in this segment
            base = next(x for x in reversed(ids) if x.endswith("_a.png"))
            ids.append(base[:-4] + "~" + name + ".png"); continue
        sid = f"{a.prefix}{i:03d}_{j}"
        sh = {"id": sid, "prompt": prompt.strip(), "seg": i}
        if kind == "C":   # recurring character: "C: nova | prompt" uses cast/nova_ref.png (movie continuity, owner 2026-12-12)
            sh["ref"], sh["prompt"] = name, prompt.split("|", 1)[1].strip()
        elif kind == "B": sh["ref"] = "byte1"   # single-Byte sheet (the 3-Byte sheet caused cloned Bytes)
        elif kind == "S": sh["ref"] = "blank" if "no people" in prompt.lower() else "stick1"   # 1-stickman ref (the 3-stickman sheet caused trios)
        else: sh["from"] = shots[-1]["id"]
        shots.append(sh); ids.append(f"{sid}_a.png")
    picks[f"g{i+1:03d}"] = ids
if a.segs:   # partial re-plan: write one shot file, merge picks for that range
    json.dump(shots, open(P(a.out or "qshots_partial.json"), "w"), indent=0)
    allp = json.load(open(P("picks.json"))); allp.update(picks); json.dump(allp, open(P("picks.json"), "w"), indent=0)
    print(f"{len(shots)} images for segments {lo}-{hi}, avg hold {round((seg_t[hi+1]-seg_t[lo])/len(shots),2)} s"); sys.exit()
# split into parts at segment boundaries whose first shot is a fresh image (no cross-part "from")
n = len(shots); cuts = []
for p in range(1, a.parts):
    target = n * p // a.parts
    j = next(j for j in range(target, n) if "from" not in shots[j])
    cuts.append(j)
bounds = [0] + cuts + [n]
for p in range(a.parts):
    part = shots[bounds[p]:bounds[p + 1]]
    json.dump(part, open(P(f"qshots_part{p+1}.json"), "w"), indent=0)
    print(f"part{p+1}: {len(part)} images")
json.dump(picks, open(P("picks.json"), "w"), indent=0)
print("total", n, "images, avg hold", round(D["total"] / n, 2), "s")
