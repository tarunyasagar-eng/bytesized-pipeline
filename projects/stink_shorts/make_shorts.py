"""Six Great Stink Shorts rebuilt full-screen: complete stories, characters acting, 576x1024 art. Writes the two image
batches and projects/short_stinkv_<name>/short.json.  Facts beyond the approved long script: Faraday's hot-season warning and
'at every pier' (letter to The Times, July 1855), Snow's brewery (70+ men, free beer, own deep well: Snow 1855), Disraeli leaving
a committee room with papers in one hand and a handkerchief on his nose (press reports, summer 1858)."""
import json, os
D = os.path.dirname(os.path.abspath(__file__)); C = json.load(open(f"{D}/../stink_story/cast_descriptors.json"))
FA, SN, DI, BA = C["faraday"], C["snow"], C["disraeli"], C["bazalgette"]
F = "a plain round white head, dot eyes and a small mouth"
BY = "Byte (the only stickman in an orange cap and teal hoodie)"
RIV = "the murky brown River Thames in 1850s London, old brick warehouses and smoking chimneys along the banks"
CH = "a grand Victorian debating chamber with green leather benches, dark carved wood panelling and tall gothic windows"
MP1 = f"a stickman politician in a black top hat and black frock coat with {F}"
MP2 = f"a bald stickman politician in a brown suit with {F}"
OLD = "modern buildings, skyscrapers, cars"; WET = "blue water, clear water"; TXT = "text, letters, writing, numbers"
Q = {
 # Faraday
 "c0": ("faraday", f"{FA} leaning over the side of a small wooden boat with one arm stretched out, dropping a small white card into the water, curious face, on {RIV}", WET+", "+OLD),
 "c1": ("faraday", f"{FA} standing on a small wooden steamboat holding his nose with one hand, disgusted face, green stink lines rising from the water, on {RIV}", WET+", "+OLD),
 "c2": ("faraday", f"{FA} tearing a plain white card in half with both hands, little pieces of white card flying around him, determined face, on a wooden boat on {RIV}", WET+", "+OLD+", "+TXT),
 "c4": ("blank", f"looking down at thick murky brown river water, one small plain white card sinking and fading out of sight just under the surface, ripples, bright sunlight, the wooden side of a boat at the edge", WET+", "+TXT),
 "c5": ("faraday", f"{FA} with both hands on his cheeks and his mouth wide open in shock, looking down at empty murky brown water, on a wooden boat on {RIV}", WET+", "+OLD),
 "c6": ("faraday", f"{FA} writing a letter at a wooden desk with a quill pen, angry eyebrows, a candle and stacks of paper with wavy lines, a dark Victorian study", TXT),
 "c7": ("stick1", f"two Victorian stickman Londoners laughing out loud at an open newspaper, one stickman in a grey flat cap and green waistcoat, one stickman in a brown bowler hat and blue coat, each with {F}, a cobbled 1850s London street", TXT+", "+OLD),
 "c8": ("blank", "a huge blazing yellow sun over a drying murky brown river in 1858 London, cracked mud and rubbish on the banks, thick green stink clouds rising up past a gothic stone parliament building with a tall clock tower", WET+", "+OLD),
 # Snow
 "b0": ("stick1", f"two happy stickman brewery workers clinking big wooden mugs of foamy beer, one stickman in a brown leather apron and flat cap, one stickman in a green apron with a brown moustache, each with {F}, big oak barrels stacked behind them in a Victorian brewery", TXT),
 "b1": ("stick1", f"a sick stickman lying in a bed under a grey blanket with a cold cloth on his forehead, and a worried stickman woman in a blue bonnet and grey dress holding his hand, each with {F}, a small dim Victorian bedroom with a candle", "blood"),
 "b3": ("snow", f"{SN} knocking on a wooden front door with one hand and holding a small notebook in the other, serious face, a narrow 1850s London street with tall brick houses and gas lamps", TXT+", "+OLD),
 "b4": ("snow", f"{SN} leaning over a big paper street map on a table, drawing small black marks on it with a pencil, eyebrows raised, an oil lamp glowing, a dark Victorian study", TXT),
 "b5": ("snow", f"{SN} staring suspiciously at a tall old black iron water pump with a long curved handle on the pavement, one finger pointing at the pump, a narrow 1850s London street", TXT+", "+OLD),
 "b6": ("snow", f"{SN} on the left holding a notebook, talking to a round stickman brewer on the right in a white shirt, brown leather apron and red neckerchief with {F}, big oak barrels and a stone well in a Victorian brewery yard", TXT+", identical characters"),
 "b7": ("snow", f"{SN} holding up a glass of cloudy water to the light of a window and staring at it with wide eyes and an open mouth, a Victorian room with bottles on shelves", TXT),
 "b8": ("snow", f"{SN} proudly holding a long black iron pump handle up in the air like a trophy with one hand, standing beside an old black iron water pump, a narrow 1850s London street", TXT+", "+OLD),
 # Parliament
 "p0": ("stick1", f"two horrified stickman politicians holding white handkerchiefs over their noses, {MP1}, and {MP2}, green stink clouds floating in, in {CH}", TXT),
 "p1": ("blank", "a blazing hot sun over a murky brown sludgy river, cracked mud banks with rubbish and flies, green stink clouds, a gothic stone parliament building with tall towers right at the water's edge in 1858 London", WET+", "+OLD),
 "p2": ("stick1", f"{MP1} hurrying down a long gothic stone corridor with a white handkerchief pressed on his nose, eyes squeezed small, green smoke following behind him", TXT),
 "p3": ("stick1", f"a stickman servant in a black waistcoat and white shirt with {F} standing on a wooden ladder, hanging a huge dripping wet dark red curtain over a tall gothic window, a wooden bucket below, puddles on the floor", TXT),
 "p5": ("disraeli", f"{DI} running away through a big wooden doorway towards the viewer, loose papers flying from one hand, a white handkerchief pressed on his nose with the other hand, panicked eyes, green stink cloud behind him, dark panelled Victorian corridor", TXT),
 "p6": ("stick1", f"{MP1} sitting on a bulging suitcase to squash it shut, clothes and papers sticking out, worried face, in {CH}", TXT),
 "p8": ("disraeli", f"{DI} standing tall and holding a rolled-up paper scroll with a red ribbon high in the air, proud face, sunlight beams, in {CH}", TXT),
 # Bazalgette
 "k0": ("bazalgette", f"{BA} holding up a glowing lantern with one hand and twirling the end of his moustache with the other, standing in front of the round dark entrance of a huge red brick tunnel", TXT),
 "k2": ("bazalgette", f"{BA} unrolling an enormously long paper plan that rolls off a wooden desk and across the floor towards the viewer, excited face, a Victorian office with shelves of paper rolls", TXT),
 "k3": ("bazalgette", f"{BA} walking through a gigantic round red brick sewer tunnel holding a lantern, tiny compared to the tunnel, light glowing on the bricks, a shallow stream on the floor", TXT),
 "k4": ("stick1", f"a stickman engineer in a grey flat cap, white shirt and brown braces with {F} pulling a big lever in front of a gigantic black and brass steam engine with a huge flywheel, white steam, a tall decorated Victorian pumping hall", TXT+", train, locomotive"),
 "k5": ("stick1", f"two stickman bricklayers building the curved wall of a big brick tunnel, one stickman in a brown flat cap and blue shirt holding a trowel, one stickman in a red neckerchief and grey waistcoat carrying a stack of red bricks, each with {F}, lanterns and wooden scaffolding", TXT+", identical characters"),
 "k6": ("bazalgette", f"{BA} standing proudly with hands on hips on top of an enormous mountain of red bricks, a sunny Victorian building site in London with scaffolding and brick houses behind", TXT+", "+OLD),
 "k7": ("byte1", f"{BY} strolling happily with hands in his hoodie pocket along a modern riverside path beside the River Thames in London, trees, lamp posts and modern glass buildings", TXT),
 "k8": ("byte1", f"{BY} standing in a modern bathroom beside a white toilet, one hand on the flush button, looking down at the toilet with an amazed open mouth", TXT),
 # Twist
 "t0": ("stick1", f"a proud Victorian stickman gentleman in a grey top hat, red waistcoat and black coat with {F}, pinching his nose with one hand and giving a big thumbs up with the other, green stink clouds around him, an 1850s London street", TXT+", "+OLD),
 "t1": ("stick1", f"a terrified Victorian stickman woman in a blue bonnet and long purple dress with {F}, running towards the viewer away from a giant rolling green stink cloud, a narrow cobbled 1850s London street", TXT+", "+OLD),
 "t3": ("stick1", f"an embarrassed Victorian stickman doctor in a black top hat, black coat and round glasses with {F}, shrugging with both hands up, a sweat drop on his forehead, a Victorian study with books and medicine bottles", TXT),
 "t4": ("blank", "a big brass magnifying glass held over a glass of murky brown water on a wooden table, inside the magnifying glass many small green bean-shaped cartoon germs with little tails", TXT+", faces on germs"),
 "t5": ("stick1", f"a Victorian stickman boy in a grey flat cap and brown jacket with {F}, lifting a glass of murky brown water and looking at it doubtfully, beside an old black iron water pump on an 1850s London street", TXT+", "+OLD),
 "t6": ("stick1", f"a delighted Victorian stickman woman in a yellow bonnet and green dress with {F}, holding up a sparkling glass of perfectly clear water, a bright Victorian kitchen with a brass tap", TXT),
 "t8": ("bazalgette", f"{BA} scratching his head with one hand with a surprised crooked smile, standing in a big red brick tunnel with a lantern on the floor", TXT),
 # Sharks
 "s0": ("blank", "underwater view of a small slim grey shark swimming towards the viewer through green sunlit river water, bubbles, light rays from the surface above, weeds on the sandy bottom", TXT),
 "s1": ("blank", "a small grey shark fin and back at the surface of a wide calm river mouth opening to the sea, small sailing boats and a flat shore far away, big sky", TXT+", huge shark, open jaws"),
 "s2": ("blank", "a dead grey polluted river in 1950s London, white foam and floating rubbish, dead fish on the surface, smoking factory chimneys and cranes, dark cloudy sky", TXT+", blue water, modern skyscrapers"),
 "s3": ("stick1", f"a sad 1950s stickman scientist in a white lab coat and round glasses with {F}, standing on a wooden pier lifting a completely empty dripping fishing net out of a grey foamy river, factory chimneys behind", TXT),
 "s4": ("stick1", f"a cheerful stickman engineer in a yellow hard hat and orange safety vest with {F}, holding up a glass jar of clear water, standing by huge round water treatment tanks, blue sky", TXT),
 "s6": ("blank", "three fat grey seals lying lazily on a sandy mud bank beside a wide river, one seal looking at the viewer, city skyline far in the background, warm sunlight", TXT),
 "s7": ("blank", "underwater close-up of a small golden seahorse holding on to green seagrass with its tail in clear green water, light rays, tiny bubbles", TXT),
 "s9": ("stick1", f"a tiny stickman engineer in a white hard hat and orange safety vest with {F}, arms raised in joy inside a gigantic clean round concrete tunnel deep underground, bright lights along the walls", TXT),
}
A = [k for k in Q if k[0] in "cbs"]; B = [k for k in Q if k[0] in "pkt"]
for n, ks in (("a", A), ("b", B)):
    json.dump([dict(id=k, ref=Q[k][0], prompt=Q[k][1], neg_add=Q[k][2]) for k in ks], open(f"{D}/qshots_{n}.json", "w"), indent=1)
R, G = "#e63946", "#2a9d8f"
def react(after, text, sfx, rot, col): return dict(type="react", text=text, after=after, sfx="voice/" + sfx, rot=rot, color=col)
S = {
 "cards": ("He Tested a River With Paper Cards", ["CARDS VANISHED", "IN SECONDS?!"], [
   ("This scientist tested a river with paper cards.", ["c0"]),
   ("In eighteen fifty-five, Michael Faraday took a boat down the Thames. The water was brown, and it stank.", ["c1", "c1~close"]),
   ("So he tore up some white cards, wet them so they'd sink, and dropped them in at every pier.", ["c2", "c0"]),
   ("Bright white cards. In bright sunshine. And before they sank a single inch... they were gone.", ["c4", "c5"]),
   ("Faraday wrote to a newspaper with a warning. Ignore this, he said, and don't be surprised when a hot summer makes you sorry.", ["c6", "c6~close"]),
   ("People laughed. A magazine even drew a cartoon of him. And nobody cleaned the river.", ["c7", "c7~close"]),
   ("Three years later, the hot summer came. And London stank so badly that they called it the Great Stink.", ["c8", "c5~close"])],
   [react(0, "WHAT?!", "what_m", -6, R), react(3, "OMGG!", "omg_m", 6, R)]),
 "beer": ("These Workers Drank Beer and Dodged Cholera", ["BEER BEAT", "CHOLERA?!"], [
   ("These workers drank beer, and dodged cholera.", ["b0"]),
   ("It's eighteen fifty-four. In one small part of London, hundreds of people die in a few weeks. Doctors blame bad air.", ["b1", "b1~close"]),
   ("But one doctor, John Snow, isn't buying it. He knocks on doors, and marks every death on a map.", ["b3", "b4"]),
   ("The marks crowd around one water pump, on Broad Street.", ["b5"]),
   ("But right next to that pump is a brewery. More than seventy men work there. And almost none of them get sick.", ["b0~close", "b6"]),
   ("Why? They get free beer. And the brewery has its own well, so nobody needs the pump.", ["b6~close", "b0"]),
   ("That was the clue. It was never the air. It was the water.", ["b7"]),
   ("So Snow got the pump's handle taken off. No handle, no water.", ["b8"])],
   [react(0, "WHAT?!", "what_m", -6, R), react(6, "WOWWW!", "wow_m", 6, G)]),
 "parliament": ("A Smell Made Parliament Panic", ["TOO SMELLY", "TO WORK?!"], [
   ("One smell made the whole Parliament panic.", ["p0"]),
   ("It's the summer of eighteen fifty-eight. London's river is full of sewage, and the heat is cooking it.", ["p1", "p1~close"]),
   ("And Parliament sits right on the bank.", ["p2"]),
   ("They soak the curtains in chemicals to block the stink. It doesn't work.", ["p3", "p0~close"]),
   ("Benjamin Disraeli is seen rushing out of a meeting, papers in one hand, and a handkerchief on his nose.", ["p5", "p5~close"]),
   ("Some of them even talk about moving out of London.", ["p6"]),
   ("For years they'd argued about who should pay to clean the river. Now it was in their own noses.", ["p2~close", "p0"]),
   ("So they passed a law to fix it. In just eighteen days.", ["p8"])],
   [react(0, "OMGG!", "omg_m", -6, R), react(5, "WHAT?!", "what_m", 6, R)]),
 "bricks": ("This Moustache Hid a World Under London", ["318 MILLION", "BRICKS?!"], [
   ("This man hid a whole world under London.", ["k0"]),
   ("In the eighteen fifties, more than two million people were flushing straight into the river. The city stank.", ["p1", "c8"]),
   ("So Joseph Bazalgette drew a plan so big it sounded ridiculous.", ["k2"]),
   ("Giant tunnels, running beside the river, to catch the waste before it got there.", ["k3", "k3~close"]),
   ("Where the land was too flat, huge steam engines would lift it up, so it could keep flowing.", ["k4", "k4~close"]),
   ("Eighty-two miles of giant sewers. And around three hundred and eighteen million bricks.", ["k5", "k6"]),
   ("He even hid some of it inside a brand-new riverbank. Today, people walk right over it.", ["k7"]),
   ("And when you flush in London, there's a good chance it still goes through his tunnels.", ["k8", "k0~close"])],
   [react(0, "WOWWW!", "wow_m2", -6, G), react(5, "OMGG!", "omg_m", 6, R)]),
 "twist": ("This Mistake Saved Thousands of Lives", ["RIGHT FIX,", "WRONG REASON?!"], [
   ("This giant mistake saved thousands of lives.", ["t0"]),
   ("In Victorian London, people were sure that bad smells could kill you. Breathe one in, and you'd catch cholera.", ["t1", "t1~close"]),
   ("So when the river started to stink, they were terrified. They built giant tunnels to carry the smell away.", ["p1~close", "k5"]),
   ("One problem. They were wrong.", ["t3"]),
   ("Cholera is a germ. It gets in through your mouth, usually in dirty water. A smell can't give it to you.", ["t4", "t5"]),
   ("But look at what those tunnels really did. They carried the waste away from the drinking water.", ["k3", "t6"]),
   ("They aimed at the smell... and hit the real killer, by accident.", ["t8"])],
   [react(0, "WHAT?!", "what_m", -6, R), react(3, "OMGG!", "omg_m", 6, R)]),
 "sharks": ("There Are Sharks in London's River", ["SHARKS", "IN LONDON?!"], [
   ("There are sharks living in London's river.", ["s0"]),
   ("Relax. They're small, and they stay out where the river meets the sea.", ["s1"]),
   ("But here's the crazy part. In the nineteen fifties, scientists said big parts of this river were dead.", ["s2", "s3"]),
   ("Years of sewage had choked it.", ["s2~close"]),
   ("So London went to work. Better treatment works. Cleaner water. Year after year.", ["s4", "s4~close"]),
   ("And slowly, life came home. Seals, lying on the mud. Even seahorses.", ["s6", "s7"]),
   ("Then, in twenty twenty-five, the city finished a giant super sewer, deep under the river, to keep it that way.", ["s9", "s9~close"]),
   ("From dead... to sharks. Not bad for a river that used to be a toilet.", ["s0~close", "s0"])],
   [react(0, "WHAT?!", "what_m", -6, R), react(5, "WOWWW!", "wow_m", 6, G)]),
}
fn = lambda i: i.replace("~", "_a~") + ".png" if "~" in i else i + "_a.png"
for n, (title, hook, segs, ov) in S.items():
    assert len(segs[0][0].split()) <= 8, n
    for _, im in segs:
        for i in im: assert i.split("~")[0] in Q, i
    d = f"{D}/../short_stinkv_{n}"; os.makedirs(d, exist_ok=True)
    json.dump(dict(title=title, full=True, src="../stink_shorts/scenes_qwen", hook=hook, segments=[dict(text=t, imgs=[fn(i) for i in im]) for t, im in segs], overlays=ov), open(f"{d}/short.json", "w"), indent=1)
    print(n, sum(len(t.split()) for t, _ in segs), "words", sum(len(i) for _, i in segs), "shots")
print(len(A), "+", len(B), "pictures")
