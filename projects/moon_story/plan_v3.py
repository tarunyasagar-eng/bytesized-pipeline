"""Revision 3 image plan: script.json (make_script_v3.py) + words.json -> qshots_v3_part1/2.json (new images only) + picks.json.
Reused images keep their file names; "@@word" anchors become "img.png@word" picks (build_edit_long.py syncs the cut to that word).
Lines whose pictures would hold longer than --max-hold get local crops of their own frames (never Qwen camera edits).
usage: python projects/moon_story/plan_v3.py [--max-hold 3.0] [--dry]"""
import argparse, json, os, re
D = os.path.dirname(os.path.abspath(__file__)); P = lambda f: os.path.join(D, f)
ap = argparse.ArgumentParser(); ap.add_argument("--max-hold", type=float, default=3.0); ap.add_argument("--dry", action="store_true")
ap.add_argument("--shots-only", action="store_true", help="write the Qwen batches before the voiceover exists")
a = ap.parse_args()
S = json.load(open(P("script.json")))["segments"]
if a.shots_only:   # fake timing: only the shot list is written
    W = {"seg_t": list(range(len(S))), "total": float(len(S))}
else:
    W = json.load(open(P("words.json")))
    assert len(W["seg_t"]) == len(S), "words.json is not from this script"
seg_t = W["seg_t"] + [W["total"]]
CROPS = ["close", "right", "left", "top"]
shots, picks = [], {}
for i, seg in enumerate(S):
    imgs, last_new = [], None
    for j, code in enumerate(seg["shots"]):
        code, _, anchor = code.partition("@@")
        kind, body = code.split(":", 1); body = body.strip()
        if kind == "R":
            name = body
        elif kind == "D":
            name = body.split("|")[0].strip() + ".png"
        else:
            sid = f"n{i:03d}_{j}"; sh = {"id": sid, "prompt": body, "seg": i}
            if kind == "E": sh["from"] = last_new
            elif kind == "B": sh["ref"] = "byte1"
            elif kind == "C": sh["ref"], sh["prompt"] = body.split("|", 1)[0].strip(), body.split("|", 1)[1].strip()
            else:   # a scene prompt with no person in it gets no stickman reference (v3: crowds appeared in 9 space shots)
                sh["ref"] = "stick1" if re.search(r"\b(stickm[ae]n|astronauts?|people walk|Galileo|Leonardo|someone)\b", body, re.I) and "no people" not in body.lower() else "blank"
            shots.append(sh); last_new = sid; name = f"{sid}_a.png"
        imgs.append(name + (f"@{anchor.strip()}" if anchor else ""))
    dur = seg_t[i + 1] - seg_t[i]
    frames = [x.split("@")[0] for x in imgs if not x.startswith("d_")]
    k = 0
    while frames and dur / len(imgs) > a.max_hold:
        base = frames[k % len(frames)].replace(".png", "")
        base = base.split("~")[0]
        used = {x.split("@")[0] for x in imgs}
        kind = next((c for c in CROPS if f"{base}~{c}.png" not in used), None)
        k += 1
        if kind is None:
            if k > 4 * len(frames): break
            continue
        imgs.append(f"{base}~{kind}.png")
    picks[f"g{i+1:03d}"] = imgs
n = len(shots); half = n // 2
cut = next(j for j in range(half, n) if "from" not in shots[j])
holds = [(seg_t[i + 1] - seg_t[i]) / len(picks[f"g{i+1:03d}"]) for i in range(len(S))]
print(f"{n} new images (part1 {cut}, part2 {n - cut}); {sum(len(v) for v in picks.values())} pictures; "
      f"avg hold {W['total'] / sum(len(v) for v in picks.values()):.2f} s, longest {max(holds):.2f} s")
if not a.dry:
    json.dump(shots[:cut], open(P("qshots_v3_part1.json"), "w"), indent=0)
    json.dump(shots[cut:], open(P("qshots_v3_part2.json"), "w"), indent=0)
    if not a.shots_only: json.dump(picks, open(P("picks.json"), "w"), indent=0)
