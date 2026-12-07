# Retrain v2: dataset plan and review log

**Training date:** Saturday 2026-12-12, after the Kaggle reset. The owner moved it from 5 Dec so that more
Antigravity images can be added; Antigravity's quota resets on 6 Dec.

## Sources (every image reviewed at large size before it goes in)

| Source | Raw | Kept | Notes |
|---|---|---|---|
| Owner's v3 set (`tarunyasagar/quill-daily-v3-training-dataset`) | 231 | 68 | 24 originals plus 44 square crops of them. See below. |
| Antigravity batches (Byte) | 45 so far, ~90 expected | 5 reviewed so far | All 5 clean. 2 captions fixed to match the pose. |
| Byte pose library (`cast/library/byte`) | 46 | 46 | Already reviewed. Composite them on varied backgrounds for training. |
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
- **Gate:** the side-by-side gate adds a background-detail check: new-model backgrounds must be at least as detailed
  as the best Qwen frames.
