"""Generate consistent-cast scenes with Qwen-Image-Edit-2509 on Kaggle (free GPU).
usage: python pipeline/qwen_gen.py projects/<name>/qshots.json [--variants 1] [--slug bytesized-qwen-edit] [--dtype bf16|fp16|mixed]
qshots.json: [{"id":"s01","ref":"byte","prompt":"..."}, {"id":"s02","from":"s01","prompt":"same scene, ..."}]
Cast sheets are cast/<name>_ref.png."""
import re, json, os, sys, time, shutil, base64, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_scenes import kaggle, OWNER, ROOT

STYLE = ("2D cartoon illustration, clean thin black outlines, soft cel shading, simple clean background scenery, warm muted natural colors. "
         "Draw ONLY the characters the description mentions, no extra people and no background crowds unless the description asks for them. "
         "EVERY character, including historical figures and any background figures, is a stickman with a plain round white head, "
         "dot eyes and a small mouth (hats, wigs, beards and costumes are fine); never draw realistic humans or human faces. "
         "Characters wear exactly the clothes the description gives them. "
         "Frame it like a wide film shot: every character is fully inside the picture with clear empty space above the head "
         "and hat, nothing cut off at the edges. No writing or letters anywhere")
NEG = ("photorealistic, 3d render, text, watermark, extra limbs, deformed hands, blurry, messy lines, gore, "
       "realistic human, human face, detailed face, nose, wrinkles, anime face, portrait of a person, old man face, "
       "duplicate characters, identical twins, cloned people, faceless, blank face, missing eyes, missing mouth, "
       "crowd of people, background people, realistic people in background, letters, words, garbled text, signature, caption, "
       "cropped, cut off, out of frame, head cut off, hat cut off, head touching the top edge, extreme close-up")

STYLE_EMPTY = ("2D cartoon illustration, clean thin black outlines, soft cel shading, warm muted natural colors. "
               "A scene of objects and scenery only. No writing or letters anywhere")
NEG_EMPTY = ", person, people, man, woman, child, stickman, character, figure, crowd, face, head, silhouette"
DETAIL = ("richly detailed background with layered depth (foreground, middle ground and far background), many environment props "
          "and small details, textured surfaces (wood grain, stone, fabric, metal), atmospheric lighting and soft shadows, "
          "a full, lived-in setting; still clean 2D cel-shaded cartoon line art")
POSE_STYLE = ("clean flat 2D cartoon character art, thin black outlines, flat colors, the whole body visible from head to feet, "
              "centered, plain pure white background, no scenery, no floor, no shadow, no text. Keep the character's design exactly as in "
              "the reference: plain round white head, dot eyes, same clothes and colors")

def match_to_root(out, shots):
    """Qwen edits ("from") drift in colour and contrast (owner 2026-12-14: 'the contrast suddenly jumps in the
    same scene'). Transfer each edit's LAB mean/std onto its root's so cuts within a scene keep one look."""
    import cv2, numpy as np
    by = {s["id"]: s for s in shots}
    for s in shots:
        if "from" not in s: continue
        r = s
        while "from" in r and r["from"] in by: r = by[r["from"]]
        for f in sorted(os.listdir(out)):
            if not (f.startswith(s["id"] + "_") and f.endswith(".png")): continue
            v = f[len(s["id"]) + 1:]
            ref = os.path.join(out, f"{r['id']}_{v}") if os.path.exists(os.path.join(out, f"{r['id']}_{v}")) else os.path.join(out, f"{r['id']}_a.png")
            if not os.path.exists(ref): continue
            e = cv2.cvtColor(cv2.imread(os.path.join(out, f)), cv2.COLOR_BGR2LAB).astype(np.float32)
            g = cv2.cvtColor(cv2.imread(ref), cv2.COLOR_BGR2LAB).astype(np.float32)
            for c in range(3):
                e[..., c] = (e[..., c] - e[..., c].mean()) / (e[..., c].std() + 1e-6) * g[..., c].std() + g[..., c].mean()
            cv2.imwrite(os.path.join(out, f), cv2.cvtColor(np.clip(e, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR))
            print("colour-matched", f, "to", os.path.basename(ref))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("shots"); ap.add_argument("--variants", type=int, default=1)
    ap.add_argument("--slug", default="bytesized-qwen-edit"); ap.add_argument("--machine", default="NvidiaTeslaT4")
    ap.add_argument("--dtype", default="bf16"); ap.add_argument("--quant", default="Q4_K_M")
    ap.add_argument("--no-lightning", action="store_true")
    ap.add_argument("--seed", type=int, default=1234, help="change for repair runs so failures get a fresh draw")
    ap.add_argument("--debug-nan", action="store_true")
    ap.add_argument("--attach", action="store_true", help="don't push; just poll and download an existing run")
    ap.add_argument("--detail", action="store_true", help="richly detailed backgrounds instead of simple scenery")
    ap.add_argument("--dry", action="store_true", help="print the final prompts and exit")
    ap.add_argument("--vertical", action="store_true", help="576x1024 full-screen pictures for Shorts (owner's market review, 2026-12-29)")
    ap.add_argument("--pose", action="store_true", help="pose-library mode: 768x768 cut-out character on plain white")
    a = ap.parse_args()
    shots = json.load(open(a.shots))
    cast = {s["ref"] for s in shots if "ref" in s}
    refs = {c: base64.b64encode(open(os.path.join(ROOT, "cast", f"{c}_ref.png"), "rb").read()).decode() for c in cast}
    by_id = {sh["id"]: sh for sh in shots}
    for sh in shots:
        root = sh
        while "from" in root and root["from"] in by_id: root = by_id[root["from"]]
        if root.get("ref") == "blank":
            # empty scenes: the character sentence in STYLE and the word "people" both invite figures, so drop them
            if "from" not in sh:
                sh["prompt"] = re.sub(r",?\s*no (other )?people( visible)?", "", sh["prompt"]) + ", an empty scene showing only objects and scenery"
            sh["style"] = STYLE_EMPTY; sh["negative"] = NEG + NEG_EMPTY
            continue
        if "from" not in sh and not any(w in sh["prompt"].lower() for w in ("crowd", "tiny distant", "figures")):
            sh["prompt"] += ", nothing else in the background"
        if root.get("ref") == "byte1" and "from" not in sh:
            # "the only stickman in an orange cap" implied other stickmen; say Byte is alone unless the line names others
            sh["prompt"] = sh["prompt"].replace("Byte (the only stickman in an orange cap and teal hoodie)", "Byte, a stickman in an orange cap and teal hoodie,")
            if not re.search(r"\b(stickm[ae]n|seller|cook|chef|king|waiter|friend|someone)\b", sh["prompt"].split("hoodie,", 1)[-1], re.I):
                sh["prompt"] += ". Byte is the only character in the whole picture, exactly one Byte"
                sh["negative"] = NEG + ", second character, other people, background people, two Bytes, twin, duplicate character"
        elif root.get("ref") not in (None, "byte1", "byte", "stick1", "stick") and "from" not in sh:
            # a named recurring character (shot code "C: nova | ..."): alone and identical to the reference sheet
            if not re.search(r"\b(stickm[ae]n|people|crowd|friend|someone|Byte)\b", re.sub(r"^[^,]+, a stickm[ae]n \w+", "", sh["prompt"]), re.I):
                sh["prompt"] += ". This is the only character in the whole picture, exactly one of them, same outfit as the reference"
                sh["negative"] = NEG + ", second character, other people, background people, twin, duplicate character, orange cap, teal hoodie"
        elif root.get("ref") in ("stick1", "stick") and "orange cap" not in sh["prompt"]:
            sh["negative"] = NEG + ", orange cap, orange baseball cap, teal hoodie, hoodie, beard, moustache, nose"
    # money only when the line asks for it: a "coins" phrase in the shared style put stray coins and dollar signs into
    # 6 of 17 canned-food test frames (2026-12-06)
    MONEY = re.compile(r"\b(coins?|money|cash|francs?|pounds|notes|purse|prize|reward|gold|price|paid|pay)\b", re.I)
    for sh in shots:
        if MONEY.search(sh["prompt"]):
            sh["style"] = sh.get("style", STYLE) + ", coins and notes have plain simple designs with no symbols"
        else:
            sh["negative"] = sh.get("negative", NEG) + ", coins, money, banknotes, dollar sign, gold"
    SPACE = re.compile(r"\b(from space|in space|in outer space)\b", re.I)
    def in_space(sh):
        r = sh
        while "from" in r and r["from"] in by_id: r = by_id[r["from"]]
        return bool(SPACE.search(r["prompt"]))
    for sh in shots:   # "detail" put a desert floor with crates under every planet (moon_story c044-c062)
        if in_space(sh):
            if "from" not in sh: sh["prompt"] += ", seen from deep space, only black space and stars all around, no ground, no landscape, no horizon"
            sh["negative"] = sh.get("negative", NEG) + ", ground, desert, sand, rocks, crates, boxes, furniture, table, landscape, horizon, lake, planet surface, face on planet"
    if a.detail:   # owner 2026-12-07: backgrounds must be richly detailed, not simple 2D drawings
        for sh in [s for s in shots if not in_space(s)]:
            sh["style"] = sh.get("style", STYLE).replace("simple clean background scenery, ", "") + ". " + DETAIL
            sh["negative"] = sh.get("negative", NEG) + ", plain background, empty background, simple flat background, blank wall, minimal scenery"
    for sh in shots:   # repair batches: a per-shot "neg_add" appends to whatever negative the rules above chose
        if sh.get("neg_add"):
            sh["negative"] = sh.get("negative", NEG) + ", " + sh.pop("neg_add")
    if a.vertical:
        for sh in shots:
            sh["style"] = sh.get("style", STYLE).replace("Frame it like a wide film shot: every character is fully inside the picture with clear empty space above the head and hat",
                "Tall vertical phone-screen picture: the characters are large, in the middle of the picture and fully inside it, acting out the moment, with scenery and clear empty space above the head and hat")
            sh["prompt"] += ". Tall vertical composition that fills the whole picture from top to bottom"
            sh["negative"] = sh.get("negative", NEG) + ", landscape format, black bars, borders, split panels, comic panels, picture in picture"
    if a.dry:
        for sh in shots: print(sh["id"], "|", sh["prompt"], "| NEG+" if sh.get("negative") else "", "| EMPTY" if sh.get("style") else "")
        return
    cfg = dict(style=STYLE, negative=NEG, variants=a.variants, seed=a.seed, steps=28, true_cfg=4.0, dtype=a.dtype,
               lightning=not a.no_lightning, gguf_repo="QuantStack/Qwen-Image-Edit-2509-GGUF", gguf_quant=a.quant, debug_nan=a.debug_nan)
    if a.pose:
        cfg.update(style=POSE_STYLE, negative=NEG + ", background, scenery, room, landscape, floor, cropped body", height=768, width=768)
    if a.vertical: cfg.update(height=1024, width=576)
    work = f"/tmp/kaggle_push_{a.slug}"
    shutil.rmtree(work, ignore_errors=True); os.makedirs(work)
    src = open(os.path.join(ROOT, "kaggle", "qwen_edit_template.py")).read()
    src = src.replace("__SHOTS_JSON__", json.dumps(shots)).replace("__CONFIG_JSON__", json.dumps(cfg)).replace("__REFS_JSON__", json.dumps(refs))
    if len(src) > 950_000 and not a.dry:   # Kaggle answers a bigger script with a bare "400 Bad Request" (microwave part 1, 2026-12-19)
        sys.exit(f"kernel script is {len(src)/1e6:.2f} MB (limit about 1 MB): shrink the cast/*_ref.png files "
                 "(PIL quantize to 256 colours) or split the batch so it carries fewer reference sheets")
    open(f"{work}/generator.py", "w").write(src)
    json.dump({"id": f"{OWNER}/{a.slug}", "title": a.slug.replace("-", " ").title(), "code_file": "generator.py",
               "language": "python", "kernel_type": "script", "is_private": True, "enable_gpu": True,
               "enable_internet": True, "dataset_sources": [], "machine_shape": a.machine},
              open(f"{work}/kernel-metadata.json", "w"), indent=1)
    pr = "" if a.attach else kaggle("kernels", "push", "-p", work); print(pr)
    if "push error" in pr.lower():   # the CLI exits 0 even when Kaggle rejects the push
        raise SystemExit("push rejected: " + pr.strip().splitlines()[-1])
    ref = f"{OWNER}/{a.slug}"; t0 = time.time()
    while True:
        time.sleep(180)   # 30 s polling hit Kaggle API 429s (2026-12-07)
        st = kaggle("kernels", "status", ref, check=False)
        print(f"[{(time.time()-t0)/60:.1f} min] {st.strip().splitlines()[-1] if st.strip() else ''}", flush=True)
        if any(s in st.lower() for s in ("complete", "error", "cancel")):
            break
    out = os.path.join(os.path.dirname(os.path.abspath(a.shots)), "scenes_qwen")
    os.makedirs(out, exist_ok=True)
    print(kaggle("kernels", "output", ref, "-p", out, check=False)[-1500:])
    match_to_root(out, shots)
    print("images:", len([f for f in os.listdir(out) if f.endswith(".png")]), "->", out)

if __name__ == "__main__":
    main()
