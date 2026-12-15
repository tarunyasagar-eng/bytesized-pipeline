"""Write the 6 Moon Shorts (projects/short_moon_*/short.json + upload.json) from revision 3's reviewed images.
Every line comes from the fact-checked long script; hooks are 8 words or fewer; reactions sit after a line, never over speech.
usage: python projects/moon_story/make_shorts.py"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LONG = "https://youtu.be/GzcBmYK4ES4"
LONG_TITLE = "What If the Moon Disappeared Tonight?"
R = lambda after, text, sfx, rot=-6, color="#e63946": {"type": "react", "text": text, "after": after, "sfx": f"voice/{sfx}", "rot": rot, "color": color}
SHORTS = {
 "short_moon_fundy": dict(
  title="This Sea Climbs Four Storeys, Twice a Day", hook=["FOUR STOREYS", "OF SEA?!"], top_title="THE BIGGEST TIDES ON EARTH",
  segs=[("This sea climbs four storeys, twice a day.", ["n027_0_a.png"]),
        ("It's the Bay of Fundy in Canada, home of the biggest tides on the planet.", ["n027_1_a.png", "n028_0_a.png"]),
        ("About a hundred billion tonnes of seawater rush in and out. More than every river on Earth put together.", ["d_rivers.png", "n028_0_a~close.png"]),
        ("Boats that float at breakfast are sitting on the mud by lunch.", ["n029_1_a.png", "c024_0_a.png"]),
        ("And what's pulling all that water? The Moon.", ["d_bulge.png"]),
        ("Without it, these giant tides would shrink dramatically. The racing water would be mostly a memory.", ["n031_0_a.png", "d_tide_bars.png"])],
  react=[R(0, "WHAT?!", "what_m"), R(2, "OMGG!", "omg_m", 6), R(3, "WOWWW!", "wow_m2", -6, "#2a9d8f")],
  desc="The Bay of Fundy has the biggest tides on Earth: about 100 billion tonnes of seawater in and out, twice a day. And the Moon is doing the pulling.",
  tags=["bay of fundy", "tides", "moon", "science", "shorts"], hashtags="#tides #moon #science #facts #shorts"),
 "short_moon_eclipse": dict(
  title="The Moon Fits the Sun Perfectly. By Accident.", hook=["A PERFECT", "ACCIDENT?!"], top_title="THE ECLIPSE COINCIDENCE",
  segs=[("The Moon fits the Sun perfectly. By accident.", ["n022_1_a.png"]),
        ("The Sun is about four hundred times wider than the Moon.", ["d_400.png"]),
        ("But it's also about four hundred times farther away.", ["n021_0_a.png"]),
        ("So from here, they look exactly the same size.", ["d_eclipse.png"]),
        ("That's why the Moon can cover the Sun so perfectly in a total solar eclipse.", ["n022_0_a.png", "n021_0_a~right.png"]),
        ("And it won't last forever. The Moon drifts a little farther away every year.", ["c062_0_a.png"])],
  react=[R(0, "WOWWW!", "wow_m", -6, "#2a9d8f"), R(2, "WHAT?!", "what_m", 6), R(3, "OMGG!", "omg_m")],
  desc="The Sun is about 400 times wider than the Moon, and about 400 times farther away. That coincidence is why total solar eclipses look so perfect.",
  tags=["solar eclipse", "moon", "sun", "space", "shorts"], hashtags="#eclipse #moon #space #facts #shorts"),
 "short_moon_earthrock": dict(
  title="A Piece of Earth Was Found on the Moon", hook=["EARTH ROCK", "ON THE MOON?!"], top_title="APOLLO 14'S SECRET",
  segs=[("Earth rock may be hiding on the Moon.", ["n076_1_a.png"]),
        ("Apollo astronauts brought back three hundred and eighty-two kilograms of Moon rock.", ["n069_0_a.png", "n075_0_a.png"]),
        ("One rock from Apollo fourteen holds a tiny piece that may have come from Earth itself.", ["n076_0_a.png", "n075_0_a~close.png"]),
        ("Blasted off our planet around four billion years ago...", ["n077_0_a.png"]),
        ("...and kept safe on the Moon ever since.", ["n077_1_a.png"]),
        ("Here on Earth, rocks that old have mostly been melted or washed away. The Moon kept a copy.", ["n074_1_a.png", "n073_0_a.png"])],
  react=[R(0, "WHAT?!", "what_m"), R(2, "WOWWW!", "wow_m2", 6, "#2a9d8f"), R(4, "OMGG!", "omg_m")],
  desc="A rock brought back by Apollo 14 holds a tiny fragment that may have come from Earth, blasted off about four billion years ago and kept safe on the Moon.",
  tags=["apollo 14", "moon rock", "moon", "space", "shorts"], hashtags="#apollo #moon #space #facts #shorts"),
 "short_moon_arctic": dict(
  title="Billions of Sea Creatures Follow the Moon", hook=["THEY FOLLOW", "THE MOON?!"], top_title="THE ARCTIC'S MOONLIGHT MIGRATION",
  segs=[("Billions of sea creatures follow the Moon.", ["n038_1_a.png"]),
        ("In the Arctic winter, the sun doesn't rise for months.", ["n037_0_a.png", "n037_1_a.png"]),
        ("So these tiny creatures take their cue from the Moon instead.", ["n038_0_a.png"]),
        ("When the Moon is bright, they dive deep to hide from hungry fish.", ["d_plankton.png", "n039_1_a.png"]),
        ("When it fades, they drift back up. A migration the size of an ocean.", ["n039_2_a.png", "n038_0_a~close.png"]),
        ("No Moon... and that giant underwater dance loses its beat.", ["n040_0_a.png", "n041_3_a.png"])],
  react=[R(0, "WOWWW!", "wow_m2", -6, "#2a9d8f"), R(4, "WOWWW!", "wow_m", 6, "#2a9d8f")],
  desc="In the Arctic winter the sun doesn't rise for months, so billions of tiny sea creatures rise and sink by moonlight instead: a migration the size of an ocean.",
  tags=["arctic", "ocean", "moon", "nature", "shorts"], hashtags="#arctic #ocean #moon #nature #shorts"),
 "short_moon_earthshine": dict(
  title="Leonardo da Vinci Solved This Moon Mystery", hook=["WHY IS IT", "GLOWING?!"], top_title="EARTHSHINE",
  segs=[("Look at the dark part of the Moon.", ["n078_0_a.png"]),
        ("On a thin crescent, it's faintly glowing.", ["n078_1_a.png"]),
        ("That's sunlight bouncing off the Earth, hitting the Moon, and coming back to you.", ["d_earthshine.png"]),
        ("Leonardo da Vinci figured that out five hundred years ago.", ["n079_1_a.png", "n079_1_a~close.png"]),
        ("So you're literally seeing Earth's reflection.", ["n080_0_a.png"]),
        ("It's called earthshine. Look for it at the next crescent Moon.", ["n080_0_a~close.png"])],
  react=[R(0, "WHAT?!", "what_m"), R(4, "WOWWW!", "wow_m", 6, "#2a9d8f")],
  desc="The faint glow on the dark part of a crescent Moon is earthshine: sunlight bouncing off the Earth, onto the Moon and back to you. Leonardo da Vinci worked it out about 500 years ago.",
  tags=["earthshine", "leonardo da vinci", "moon", "space", "shorts"], hashtags="#moon #space #leonardodavinci #facts #shorts"),
 "short_moon_leaving": dict(
  title="The Moon Is Slowly Running Away From Us", hook=["THE MOON", "IS LEAVING?!"], top_title="3.8 CM A YEAR",
  segs=[("The Moon is slowly running away from us.", ["c062_0_a.png"]),
        ("It drifts about three point eight centimetres farther away every year.", ["c063_0_a.png"]),
        ("Roughly as fast as your fingernails grow.", ["d_fingernail.png"]),
        ("Long ago, it was so close it would have looked more than ten times wider in your sky.", ["n084_0_a.png"]),
        ("And a whole day lasted just a few hours.", ["n084_1_a.png"]),
        ("Don't worry. You've got hundreds of millions of years before it makes any real difference.", ["d_drift.png", "c063_0_a~close.png"])],
  react=[R(0, "WHAT?!", "what_m"), R(3, "WOWWW!", "wow_f", 6, "#2a9d8f")],
  desc="The Moon drifts about 3.8 cm farther from Earth every year, roughly as fast as your fingernails grow. Right after it formed, it would have looked more than ten times wider in the sky.",
  tags=["moon", "space", "lunar laser ranging", "science", "shorts"], hashtags="#moon #space #science #facts #shorts"),
}
for name, S in SHORTS.items():
    d = os.path.join(ROOT, name); os.makedirs(d, exist_ok=True)
    assert len(S["segs"][0][0].split()) <= 8, (name, "hook longer than 8 words")
    json.dump({"title": S["title"], "src": "../moon_story/scenes_qwen", "hook": S["hook"], "top_title": S["top_title"],
               "segments": [{"text": t, "imgs": i} for t, i in S["segs"]], "overlays": S["react"]}, open(os.path.join(d, "short.json"), "w"), indent=1)
    desc = (f"{S['desc']}\n\nFull story on the channel: \"{LONG_TITLE}\": {LONG}\n\nSubscribe to ByteSized AI for big stories in small bytes.\n\n"
            "Illustrations: original AI-assisted stickman art plus hand-drawn diagrams. Voiceover is AI-generated; music is original synthesis.\n\n"
            + S["hashtags"])
    json.dump({"title": S["title"] + " #shorts", "description": desc, "tags": S["tags"], "privacyStatus": "private"},
              open(os.path.join(d, "upload.json"), "w"), indent=1)
    print(name, sum(len(t.split()) for t, _ in S["segs"]), "words")
