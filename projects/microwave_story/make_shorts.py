"""Write the 6 Microwave Shorts (projects/short_micro_*/short.json + upload.json) from the reviewed long-form images.
Every line comes from the fact-checked, owner-approved long script (same hedges: "about", "reportedly");
hooks are 8 words or fewer; reactions sit after a line, never over speech.
Shorts are uploaded PRIVATE with no publishAt (owner rule 2026-12-16): the owner publishes them.
usage: python projects/microwave_story/make_shorts.py   (reads the long video's id from projects/microwave_story/uploaded.json)"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_up = os.path.join(ROOT, "microwave_story", "uploaded.json")
LONG = f"https://youtu.be/{json.load(open(_up))['youtube_id']}" if os.path.exists(_up) else None
LONG_TITLE = "How a Melted Candy Bar Gave Us the Microwave"
R = lambda after, text, sfx, rot=-6, color="#e63946": {"type": "react", "text": text, "after": after, "sfx": f"voice/{sfx}", "rot": rot, "color": color}
SHORTS = {
 "short_micro_candy": dict(
  title="A Melted Candy Bar Invented the Microwave", hook=["IT MELTED", "IN HIS POCKET?!"], top_title="HOW THE MICROWAVE WAS BORN",
  segs=[("A melted candy bar gave you the microwave.", ["n038_1_a.png"]),
        ("Near the end of the war, engineer Percy Spencer was testing a radar part called a magnetron.", ["n036_0_a.png", "n036_0_a~close.png"]),
        ("Then he felt something warm in his pocket. His candy bar had melted.", ["n037_0_a.png", "n035_1_a.png", "n038_0_a.png"]),
        ("He didn't grab a napkin. He grabbed an experiment.", ["n039_0_a.png"]),
        ("He held popcorn kernels near the magnetron... Pop. Pop pop pop!", ["n040_0_a.png", "n041_0_a.png"]),
        ("Popcorn, flying all over the lab. Maybe the first microwave popcorn in history.", ["n042_0_a.png", "n042_1_a.png"])],
  react=[R(0, "WHAT?!", "what_m"), R(4, "WOWWW!", "wow_m", 6, "#2a9d8f")],
  desc="Near the end of World War II, Percy Spencer was testing a radar magnetron when the candy bar in his pocket melted. Instead of wiping it off, he tried popcorn next... and the microwave oven was on its way.",
  tags=["microwave", "percy spencer", "invention", "history", "shorts"], hashtags="#microwave #inventions #history #science #shorts"),
 "short_micro_egg": dict(
  title="This Egg Exploded in a Scientist's Face", hook=["THE EGG", "EXPLODED?!"], top_title="THE MICROWAVE EGG TEST",
  segs=[("This egg exploded right in a scientist's face.", ["n045_1_a.png"]),
        ("Percy Spencer had just found that microwaves could pop popcorn.", ["n042_1_a.png"]),
        ("So he put an egg in a kettle and aimed the microwaves at it.", ["n043_0_a.png", "n043_1_a.png"]),
        ("A doubtful colleague leaned in for a closer look...", ["n044_0_a.png", "n044_0_a~close.png"]),
        ("And the egg exploded. Right in his face.", ["n045_0_a.png", "n045_1_a.png"]),
        ("The microwaves heated the inside so fast that steam built up, with nowhere to go. Bang.", ["d_egg.png", "n045_0_a.png"])],
  react=[R(0, "OMGG!", "omg_m"), R(4, "WHAT?!", "what_m", 6)],
  desc="One of the first microwave cooking tests: Percy Spencer aimed a magnetron at an egg in a kettle. A curious colleague leaned in... and the egg exploded in his face. Here's why.",
  tags=["microwave", "egg", "percy spencer", "science", "shorts"], hashtags="#microwave #science #history #inventions #shorts"),
 "short_micro_bonus": dict(
  title="He Invented the Microwave and Got $2", hook=["TWO", "DOLLARS?!"], top_title="THE MICROWAVE PATENT",
  segs=[("His reward for the microwave? Reportedly, two dollars.", ["n050_0_a.png"]),
        ("Percy Spencer had just shown that microwaves could cook food.", ["n047_0_a.png"]),
        ("On October the eighth, nineteen forty-five, Raytheon filed a patent for cooking food with microwaves.", ["d_patent.png", "n048_1_a.png"]),
        ("The company usually gave a small bonus for each patent. Reportedly... two dollars.", ["d_bonus.png", "n049_1_a.png"]),
        ("Two dollars. For the microwave oven.", ["n050_0_a.png"]),
        ("He never got rich from it. But he earned well over a hundred patents, and a place in the National Inventors Hall of Fame.", ["n093_0_a.png", "d_hall.png"])],
  react=[R(0, "WHAT?!", "what_m"), R(4, "OMGG!", "omg_m", 6)],
  desc="Raytheon filed the microwave oven patent on October 8, 1945. Percy Spencer's reward, reportedly: the company's usual $2 patent bonus. He never got rich from it, but he ended up in the National Inventors Hall of Fame.",
  tags=["microwave", "percy spencer", "patent", "history", "shorts"], hashtags="#microwave #inventions #history #facts #shorts"),
 "short_micro_monster": dict(
  title="The First Microwave Weighed 750 Pounds", hook=["750", "POUNDS?!"], top_title="THE FIRST MICROWAVE OVEN",
  segs=[("Early microwaves weighed about seven hundred fifty pounds.", ["n053_0_a.png"]),
        ("They were called Radaranges. About six feet tall. As heavy as four grown men.", ["d_name.png", "d_heavy.png", "n054_1_a.png"]),
        ("The magnetron ran so hot that the oven needed plumbing, with water flowing through to cool it.", ["n055_0_a.png"]),
        ("And they cost thousands of dollars. More than a brand-new car.", ["d_price.png", "n056_1_a.png"]),
        ("In nineteen sixty-seven, a small one finally fit on a kitchen counter, for four hundred and ninety-five dollars.", ["n060_0_a.png", "d_495.png"]),
        ("From a seven-hundred-pound monster... to a box you can carry with one hand.", ["d_shrink.png", "n063_1_a.png"])],
  react=[R(0, "WHAT?!", "what_m"), R(3, "OMGG!", "omg_m", 6)],
  desc="The first Radarange microwave ovens of the late 1940s were about six feet tall, weighed around 750 pounds, needed water pipes to cool them and cost more than a new car.",
  tags=["microwave", "radarange", "history", "inventions", "shorts"], hashtags="#microwave #history #inventions #facts #shorts"),
 "short_micro_chocolate": dict(
  title="Measure the Speed of Light With Chocolate", hook=["SPEED OF LIGHT", "WITH CHOCOLATE?!"], top_title="KITCHEN SCIENCE",
  segs=[("Measure the speed of light with chocolate.", ["n080_0_a.png"]),
        ("Take the turntable out of your microwave, so nothing spins.", ["n081_0_a.png"]),
        ("Put in a flat bar of chocolate, and heat it for just a few seconds.", ["n081_1_a.png"]),
        ("You'll see melted spots. The gap between them is about six centimetres. That's half of one microwave.", ["n082_0_a.png", "d_choc.png"]),
        ("So one wave is about twelve centimetres. Multiply by two point four five billion waves a second...", ["d_math.png"]),
        ("About three hundred thousand kilometres per second. The speed of light!", ["d_light.png", "n084_1_a.png"])],
  react=[R(0, "WHAT?!", "what_m"), R(5, "WOWWW!", "wow_m2", 6, "#2a9d8f")],
  desc="A classic physics trick: melt a chocolate bar in a microwave with the turntable removed, measure the gap between the melted spots, and multiply by the oven's 2.45 billion waves a second. You get roughly the speed of light.",
  tags=["speed of light", "microwave", "chocolate", "science experiment", "shorts"], hashtags="#science #physics #microwave #experiment #shorts"),
 "short_micro_grape": dict(
  title="Two Grape Halves Make a Fireball", hook=["GRAPE", "PLASMA?!"], top_title="THE WEIRDEST MICROWAVE TRICK",
  segs=[("Two grape halves can make a tiny fireball.", ["n087_0_a.png"]),
        ("Put two halves of a grape side by side in a microwave...", ["n086_0_a.png", "n086_0_a~close.png"]),
        ("And they make plasma. A tiny glowing fireball, like a mini lightning bolt.", ["n087_0_a.png", "n087_0_a~close.png"]),
        ("Scientists published a whole study about it in twenty nineteen.", ["d_grape.png"]),
        ("The grape halves trap the microwaves between them, until the energy bursts out as plasma.", ["n086_0_a~close.png", "n087_0_a.png"]),
        ("Please don't try it at home. It can wreck your microwave.", ["n089_0_a.png"])],
  react=[R(2, "WOWWW!", "wow_m", -6, "#2a9d8f")],
  desc="Two grape halves in a microwave can trap the waves between them until the energy bursts out as a tiny ball of plasma. Scientists studied it in a 2019 paper. Please don't try it: it can wreck your microwave.",
  tags=["grape plasma", "microwave", "physics", "science", "shorts"], hashtags="#science #physics #microwave #plasma #shorts"),
}
for name, S in SHORTS.items():
    d = os.path.join(ROOT, name); os.makedirs(d, exist_ok=True)
    assert len(S["segs"][0][0].split()) <= 8, (name, "hook longer than 8 words")
    json.dump({"title": S["title"], "src": "../microwave_story/scenes_qwen", "hook": S["hook"], "top_title": S["top_title"],
               "segments": [{"text": t, "imgs": i} for t, i in S["segs"]], "overlays": S["react"]}, open(os.path.join(d, "short.json"), "w"), indent=1)
    link = f"Full story on the channel: \"{LONG_TITLE}\": {LONG}\n\n" if LONG else ""
    desc = (f"{S['desc']}\n\n{link}Subscribe to ByteSized AI for big stories in small bytes.\n\n"
            "Illustrations: original AI-assisted stickman art plus hand-drawn diagrams. Voiceover is AI-generated; music is original synthesis.\n\n"
            + S["hashtags"])
    json.dump({"title": S["title"] + " #shorts", "description": desc, "tags": S["tags"], "privacyStatus": "private"},
              open(os.path.join(d, "upload.json"), "w"), indent=1)
    print(name, sum(len(t.split()) for t, _ in S["segs"]), "words", "" if LONG else "(no long-video link yet)")
