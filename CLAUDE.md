# ByteSized AI pipeline: standing rules from the channel owner

- **Stickman characters only.** Every character in every scene must be a stickman with a plain round white head and dot eyes,
  including historical figures, crowds and extras. Hats, wigs, beards and costumes are fine; realistic or human-style faces are not.
  - Enforced in `pipeline/qwen_gen.py` STYLE/NEG.
  - During curation, **reject any image with a human-style face** (e.g. clock_story c041, d057, d058, d062, d063, d064 would fail).
- Recurring cast from `characters.json` (Byte, Nova, Boss, Gramps); keep continuity.
- White captions. Energetic voice. Long-form gets the longer description format with chapters and sources.
- **Voice (owner's pick, 2026-12-30: voice A, "dry storyteller")** for long videos and Shorts:
  - `python pipeline/qwen_vo.py projects/<name> [projects/<name2> ...]` (Qwen3-TTS on a Kaggle GPU; one run can voice several projects).
    It is an original designed voice (`assets/voice_refs/dry_storyteller.flac` + `.txt`), nobody's clone. Never clone a real person's voice.
  - Shorts: `make_short_from_long.py <short> --script-only` for each, one `qwen_vo.py ... --short --tempo 1.08` run for all, then `make_short_from_long.py <short>`.
  - Names: a name the voice says wrong gets a phonetic spelling in `assets/voice_refs/say.json` ("Bazalgette" was spoken "Bazal-get").
    Speech-to-text hides this by writing the correct spelling, so check every unusual name in a new script separately, before the render.
  - It speaks at about 173 words a minute: a 10-minute long video is about 1,600 words.
  - Older voices (Kokoro Michael, Chatterbox) are only a fallback if the owner agrees.
    Never use the edge voice through this environment's proxy: WebSockets get cut off, which repeated and dropped lines.
- **Narration and music (owner-approved, money video, 2026-11-29):**
  - Add short re-hook lines at chapter ends.
  - Music: `music_explainer.py --style groove` (original synthesis).
  - Mix: `music_volume` 0.075, `vo_volume` 1.15 (set in `build_edit_long.py`). The owner does not like the synthwave bed.
  - Every voiceover must pass the script-vs-spoken-words check. `build_edit_long.py` refuses to build if it doesn't.
- **Narration style (owner):**
  - Talk to the viewer in the second person ("Imagine you walk into..."). Make the first 30 seconds a hook with open questions
    and a teaser of the weirdest payoffs.
  - Keep re-hooks between chapters; never dry.
  - Byte is the on-screen "you", but the narration speaks to the viewer.
  - Long-form target is **about 10 minutes** (word count: see Voice).
- **Visuals match the narration exactly:** show what the line says. Add no extra characters unless the line mentions people.
- **Movie-style continuity (owner, 2026-12-12):** plan each video like a movie.
  - Add characters only when the script demands them (a person the narration talks about). Never add cast members
    (Nova, Gramps, extras) just for company.
  - A character who appears in more than one shot must look identical every time (face, clothes, colours, hair, props)
    unless the scene demands a change. The canned video's candy maker changed slightly between shots and looked off: never again.
    Give such a character a fixed descriptor and a reference sheet (`cast/<name>_ref.png`, shot code `C: name | ...`).
  - Reuse recurring locations, and use more distinct scenes (not just zooms of one image).
- Free services only (no paid APIs or tools) until the channel is monetised. Kaggle GPU budget is about 30 h/week; plan with `plan_qshots.py` (3.2 s holds).
- Remove unclean images: garbled text, watermarks, duplicate Byte in one frame, blank faces, extra limbs.
- **Clean-frame process (owner requirement: every frame clean, no mistakes):**
  1. Use as many characters as the scene really needs; no limit (owner: more are fine when the story calls for it). Never add filler characters.
     Describe each character differently (clothes, colour, hat, pose) so nobody looks like a copy, and give every face
     "dot eyes and a small mouth", facing the camera or 3/4. Byte at most once per frame.
     The hard rule is quality: no missing eyes or mouths, no clones, no broken characters.
  2. Run `pipeline/qc_frames.py` (flags clones, faceless heads, duplicate Byte, EDGE_CUT). It is a coarse aid with false positives.
  - **Everything fits in the frame (owner, 2026-12-29):** no head or hat may be cut off by the frame edge.
    Prompts ask for wide framing with space above heads; regenerate any EDGE_CUT image in the repair run.
    `pipeline/framing.py` keeps every head and hat inside the camera box in `assemble.py` and in `zoomcrop.py` crops;
    run `python pipeline/framing.py projects/<name>` before the render, and check rendered frames for cut-off heads.
    Objects that must stay whole (a sun, a raised jar, a bonnet the detector misses) go in the project's `keep.json` (see `framing.source_keep`).
  3. Then review EVERY image at large size (its 2x2 review sheets at 768 px), never on tiny contact sheets.
  4. Keep about 20% of the week's GPU for a repair run: regenerate failures with a new seed and a fixed prompt.
     If a frame still fails, swap in a pose-library composite or drop it (hold the previous frame).
- Shorts:
  - Hook card plus impact SFX in the first second, and a meme reaction voice by about 1 s.
  - First line is a short hook (8 words or fewer) that pulls the viewer in.
  - Reactions on key moments (`react` overlays; CC0 clips in `assets/sfx/voice`, 1.6 s or shorter).
    **Never over speech** (owner, 2026-12-01).
    - Anchor each reaction with `{"after": <segment>}`. `make_short_from_long.py` adds a pause to that line, plays the reaction
      right after its last word, and refuses to build if a reaction would overlap the next line.
    - The first reaction comes right after the hook line.
  - No profanity (no "WTF"), to protect monetisation.
- Sound effects/music: only original synthesis or CC0/clearly licensed for commercial use. No Content-ID evasion.
- Uploads:
  - **Long-form:** always private, with 3 owner checkpoints (topic pick, script approval, final video). The owner publishes, or tells me to schedule.
  - **Shorts (owner, 2026-12-16):** from the batch after the Moon Shorts, upload every Short **private only**, with no `--publish-at`
    and no scheduling. **The owner publishes them.** Send the owner the links. You may suggest times from `pipeline/short_slots.py`
    (1 per day, at least 12 h apart), but never set `publishAt` unless the owner asks for that batch.
    The Moon Shorts (Dec 19-24) were scheduled under the old auto-publish approval and stay as they are.
  - Shorts must still follow every rule here (stickman-only, clean images, no profanity, licensed audio).
    If one fails a check, fix it or skip it; never upload a doubtful one.
  - Each weekly long video should yield 5-7 Shorts.
  - Never commit secrets; YouTube credentials live in env vars.
- **Weekly cycle** (Saturday, after the Kaggle reset):
  1. Send 3 topic ideas and the owner picks one.
  2. Script, and the owner approves.
  3. Kaggle images overnight.
  4. Curate, assemble the long video plus Shorts.
  5. Private upload of the long video and the Shorts (none scheduled), and send all the links to the owner.
