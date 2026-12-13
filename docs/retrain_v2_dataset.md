# Retrain v2: dataset plan and review log

**Training date:** Saturday 2026-12-12, after the Kaggle reset. The owner moved it from 5 Dec so that more
Antigravity images can be added; Antigravity's quota resets on 6 Dec.

## Sources (every image reviewed at large size before it goes in)

| Source | Raw | Kept | Notes |
|---|---|---|---|
| Owner's v3 set (`tarunyasagar/quill-daily-v3-training-dataset`) | 231 | 68 | 24 originals plus 44 square crops of them. See below. |
| Antigravity v4 (`tarunyasagar/quill-daily-v4-training-dataset`, Byte) | 78 | 69 | Reviewed 2026-12-12. 8 plain backgrounds + 1 artifact rejected. |
| Byte pose library (`cast/library/byte`) | 46 | 46 | Already reviewed. Composite them on varied backgrounds for training. |
| Background-detail batch (`projects/train_bg`) | 40 | 35 | Reviewed 2026-12-10. 28 empty scenes + 12 one-stickman scenes; 5 rejected for text/scale. |
| Money video, clean Qwen frames with Byte | about 15 | TBD | Only frames that passed review. |

## v3 review (2026-12-01)
- 231 images: 77 originals at 1376x768, plus 154 square 1024x1024 crops (exactly 2 per original).
- **Kept:** 24 originals: 002, 005, 011, 019, 020, 021, 022, 028, 029, 032, 040, 041, 042, 048, 051, 057, 058, 061,
  064, 065, 070, 072, 074, 075.
  Plus their 44 crops where nothing important is cut off. Saved locally in `projects/fast_lora/v3_clean`
  (not in git, too large); the list is in `v3_clean/review.json`.
- **Rejected (163):**
  - Text in the image: speech bubbles, labels, blueprints, signs, "CRUSHING PRESSURE", "CENSORED".
    The model would learn to draw garbled text, which our clean-frame rule forbids. This was by far the main reason.
  - Human-style faces: Mozart (030), the mother (052), the world-cultures crowd (071), detailed faces (069, 070, 034, 036, 056).
  - Broken anatomy: six arms (046), a realistic human hand (024, 063).
  - Crops that cut a character in half, and crops of rejected originals.
- **Captions:** "quill_daily style" replaced with "bytesized style". The v3 images are the owner's own Antigravity
  generations, so they are fine to use.
- **Style mix warning:** v3 mixes several looks: xkcd-style line art, painted backgrounds and our cel-shaded look.
  Kept images lean towards the cel-shaded look. Weight v3 lower than the Byte data so the model's style stays ours.

## Before training (by 12 Dec)
1. The owner uploads the Antigravity originals as a private Kaggle dataset.
2. Review every Antigravity image at large size, and fix captions whose pose doesn't match.
3. Add clean money-video Byte frames, and pose-library cut-outs on varied backgrounds.
4. Captions: Byte images start with the trigger `bytesz`, Byte's fixed outfit, then the pose and setting.
5. Upload the combined set as one private dataset, run `train_fast_lora.py` with an extra Byte gate
   (on-model, exactly one Byte, no clones), and compare side by side with Qwen. Use in production only if it passes.

## Owner requirement (2026-12-07): highly detailed backgrounds
- **Every training image must have a richly detailed background.** In the canned-food video some backgrounds were
  detailed and others were simple 2D drawings with little detail. The next model must produce high-quality, detailed
  backgrounds consistently.
- **Root cause found:** the production style prompt in `pipeline/qwen_gen.py` asked for "simple clean background
  scenery". `qwen_gen.py --detail` now swaps that for a rich-background instruction (layered depth, many props,
  textured surfaces, atmospheric lighting) and adds "plain/simple/empty background" to the negative prompt.
- **Dataset rule:** when curating, reject (or down-weight) any image whose background is plain, flat or sparse, even if
  the characters are clean. This applies to the owner's v3 set, the Antigravity batches and our own frames.
  Pose-library cut-outs go on detailed backgrounds only.
- **Captions:** describe the background in detail as well (setting, props, lighting), so the model learns to follow it.
- **Background batch:** `projects/train_bg/qshots_bg.json`: 40 shots (28 empty environments, 12 with one stickman in
  a detailed setting), run with `--detail` on the GPU hours left after the video (owner: about 5 h; this batch is
  about 4 h at ~5.5 min/image, leaving about 1 h spare). Every image is reviewed at large size before it is added:
  - the background must be genuinely detailed;
  - no text, letters, signs or watermarks;
  - stickman rule and the clean-frame rules apply.
  The review log goes below.
- **Background batch review (2026-12-10): 35 of 40 kept.** Ran on Kaggle (`bytesized-train-bg` v2) after sitting in
  the queue most of 8 Dec; it used the rest of the week's GPU (31.0 of 30 h; resets 12 Dec 00:00 UTC).
  - qc_frames flagged 6 as NO_FACE (t002, t005, t028, t030, t031, t038). All were false positives: the empty scenes
    have no faces, and the stickmen all have dot eyes and a mouth.
  - Every image reviewed on 768 px sheets, with suspect areas (signs, clocks, papers) checked at 2x.
  - **Rejected (5):** t001 (scale: foreground mugs as big as the barrels; mirrored twin forges), t007 (scribbled
    pseudo-text on a wall plaque), t023 (garbled Roman numerals on the clock), t028 (garbled text on the bakery sign),
    t034 (pseudo-text on the jar and tin labels). Text is still the main failure mode, even with "no text" in the prompt.
  - **Kept (35):** t000, t002-t006, t008-t022, t024-t027, t029-t033, t035-t039. All have genuinely detailed,
    layered backgrounds; the 10 kept stickmen (t029-t033, t035-t039) follow the stickman rule (plain white head, dot
    eyes, small mouth, one character).
  - **Captions:** start with "bytesized style", then the scene, then either "empty environment, no characters" or
    "a single stickman with a plain round white head and dot eyes", then the background-detail phrase. 7 captions
    were corrected where the image differs from the prompt (t006, t013, t021, t022, t025, t026, t033).
  - **Files:** `projects/train_bg/review.json` (keep/reject list and captions), captions as `projects/train_bg/kept/*.txt`.
    The PNGs are not in git (too large); the originals stay downloadable from the `bytesized-train-bg` kernel output
    (`qwen_gen.py ... --attach`), then copy the kept ids into `kept/`.
- **Gate:** the side-by-side gate adds a background-detail check: new-model backgrounds must be at least as detailed
  as the best Qwen frames.

## v4 Antigravity review (2026-12-12)
- 78 images at 1376x768 with captions; the owner chose to train now rather than wait a week for 20-25 more.
- Every image reviewed on 768 px sheets; the flagged frame checked at full size.
- **Rejected (9):** 011, 031, 041, 050, 060, 073, 074, 075 (plain flat peach background; 031 also has a hand over the
  eye that reads as a giant black eye), 058 (smeared grey floor tiles, legs passing through a booth).
- **Kept (69).** Byte is on-model in all of them (orange cap, teal hoodie, white head, dot eyes, mouth), one Byte per
  image, no text problems. qc_frames flagged 23 as NO_FACE; all were false positives (cap brim and close-ups).
- **Backgrounds:** clean flat-cartoon settings (bedroom, diner, market, museum, snowy town, street, beach, classroom).
  They are moderately detailed, not as rich as the train_bg batch. 11 sparser ones (026, 030, 033, 034, 036, 037, 045,
  049, 054, 056, 063) get weight 1; the rest weight 2.
- **Captions:** "quill_daily style" -> "bytesz, bytesized style" (trigger first); 004's pose fixed to "smiling with both
  hands on his belly". The others match their images.

## Combined training set: `tarunyasagar/bytesized-train-v2` (private, uploaded 2026-12-12)
| Part | Images | Weight | Entries |
|---|---|---|---|
| v4 Byte (detailed / sparse) | 58 / 11 | 2 / 1 | 127 |
| Background-detail batch (train_bg) | 35 | 2 | 70 |
| v3 originals (square crops left out: training is 1024x576) | 24 | 1 | 24 |
| **Total** | **128** | | **221** |
- Built in `projects/fast_lora/train_v2` (not in git). Pose-library cut-outs were left out: pasted cut-outs would teach
  a pasted look, and the v4 set already covers Byte's poses on real backgrounds.
- Gate prompts: `docs/fast_model_gate/evalset_v2.json` (12 Byte scenes, 6 empty detailed scenes, 6 single stickmen,
  all with the background-detail phrase). Run: `python pipeline/train_fast_lora.py docs/fast_model_gate/evalset_v2.json
  --dataset tarunyasagar/bytesized-train-v2 --slug bytesized-fast-lora-v2`.

## Gate result: bytesized-fast-lora-v2 (2026-12-13) — FAIL, Qwen stays in production

Trained on Kaggle (2x T4, 221 entries, 2000 steps, 55 min; checkpoints 800/1400/2000). Eval: the 24 prompts in
`docs/fast_model_gate/evalset_v2.json`, fast mode (L8, 8 steps, 3.5 s/image) and full mode (F28, 28 steps, 15 s/image).

| Group | Result |
|---|---|
| Byte (b00-b11) | **Fail.** Colours swap (orange hoodie, teal cap) in about half; Byte duplicated in b04, b08, b10; melted or missing faces. Full mode is worse: black heads in b00, b01, b03. |
| Empty scenes (e00-e05) | Good detailed backgrounds, but objects drift (two lighthouses in e00, a nonsense observatory in e01). |
| Stickmen (s00-s05) | Mostly fine (professor, farmer, chef); the astronaut has oversized eyes. |

Sheets: `gate_v2_byte_fast.jpg`, `gate_v2_byte_full.jpg`, `gate_v2_empty.jpg`, `gate_v2_stick.jpg`.

Conclusion: the extra Antigravity images taught richer backgrounds, but SDXL plus a LoRA still can't hold Byte's
design (colours, one Byte per frame, face). Byte frames stay on Qwen with the reference sheet. Not worth more GPU
hours on this route unless the character problem is solved another way (for example, inpainting Byte from the pose library onto fast backgrounds).
