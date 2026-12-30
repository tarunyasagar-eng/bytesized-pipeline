"""Script-vs-spoken-words check for voices without exact word timings (Chatterbox): compare the script line with a
speech-to-text transcript. Whisper writes numbers as digits ("1845", "12,000"), so digit tokens are spelled out both
as a year ("eighteen forty five") and as a cardinal ("twelve thousand"), and either spelling may match.
Standalone (no imports beyond re) so its source can be embedded in a Kaggle kernel."""
import re
ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()
def _cardinal(n):
    if n < 20: return [ONES[n]]
    if n < 100: return [TENS[n // 10]] + ([ONES[n % 10]] if n % 10 else [])
    if n < 1000: return [ONES[n // 100], "hundred"] + (_cardinal(n % 100) if n % 100 else [])
    for div, name in ((10 ** 9, "billion"), (10 ** 6, "million"), (1000, "thousand")):
        if n >= div: return _cardinal(n // div) + [name] + (_cardinal(n % div) if n % div else [])
def _year(n):
    if 1100 <= n <= 1999 or 2010 <= n <= 2099:
        hi, lo = divmod(n, 100)
        return _cardinal(hi) + (["hundred"] if lo == 0 else ["oh", ONES[lo]] if lo < 10 else _cardinal(lo))
    return _cardinal(n)
def norm(text):
    """lowercase word tokens; hyphens split words ("forty-five" -> forty five); digits kept as one token"""
    text = text.replace("’", "'").replace("%", " percent")
    text = re.sub(r"(?<=\d),(?=\d{3})", "", text)
    text = re.sub(r"(?<=\d)\.(\d+)", lambda m: " point " + " ".join(m.group(1)), text)   # "2.45" -> "2 point 4 5" (digits after the point are said one by one)
    text = re.sub(r"(?<=\d)\s?(cm|km|mm)\b", lambda m: " " + UNITS[m.group(1)], text)   # "3.8cm"
    text = re.sub(r"(?i)\bbite[\s-]sized\b", "bytesized", text)                # the channel name, said aloud
    text = re.sub(r"£\s?(\d+)", r"\1 pounds", text); text = re.sub(r"\$\s?(\d+)", r"\1 dollars", text)
    # apostrophes are dropped: "ship's"/"ships'"/"ships" and "Cook's"/"Cooks" sound the same, and Whisper picks freely
    return [w for w in (re.sub(r"[^a-z0-9]", "", x.lower()) for x in re.split(r"[\s\-—–/]+", text)) if w]
MONTHS = {"january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"}
ORD = {1: "first", 2: "second", 3: "third", 5: "fifth", 8: "eighth", 9: "ninth", 12: "twelfth", 20: "twentieth", 30: "thirtieth"}
def _ordinal(n):
    if n in ORD: return [ORD[n]]
    if n > 20 and n % 10: return [TENS[n // 10]] + _ordinal(n % 10)
    w = _cardinal(n)[0]
    return [w[:-1] + "ieth" if w.endswith("y") else w + "th"]
def _hundreds(n):
    """1295 -> "twelve hundred ninety five" (prices and counts said in hundreds)"""
    return _cardinal(n // 100) + ["hundred"] + (_cardinal(n % 100) if n % 100 else [])
def _expand(tokens):
    """all spellings of a token list, digits spelled out year-style and cardinal-style (capped)"""
    outs = [[]]
    for i, t in enumerate(tokens):
        if t.isdigit() and i and tokens[i - 1] in MONTHS and 1 <= int(t) <= 31:   # "October 8" = "October (the) eighth"
            n = int(t); alts = {tuple(_cardinal(n)), tuple(_ordinal(n)), ("the",) + tuple(_ordinal(n))}
        elif t.isdigit():
            n = int(t); alts = {tuple(_cardinal(n)), tuple(_year(n))}
            if 1100 <= n <= 9999 and n % 1000 >= 100: alts.add(tuple(_hundreds(n)))
        elif re.fullmatch(r"\d+s", t):   # "1850s" -> "eighteen fifties"
            n = int(t[:-1]); y = _year(n); alts = {tuple(y[:-1] + [y[-1][:-1] + "ies" if y[-1].endswith("y") else y[-1] + "s"])}
        elif re.fullmatch(r"\d+(st|nd|rd|th)", t):   # Whisper's "15th" = "fifteenth"
            alts = {(t,), tuple(_ordinal(int(t[:-2])))}
        else:
            alts = {(t,)}
        outs = [o + list(a) for o in outs for a in alts][:64]
    return outs
UNITS = {"cm": "centimetres", "km": "kilometres", "mm": "millimetres"}
SPELLING = {"centimeters": "centimetres", "kilometers": "kilometres", "millimeters": "millimetres", "meters": "metres",
            # same sound, different spelling (UK/US) or a proper noun Whisper spells by ear
            "story": "storey", "gray": "grey", "neighbors": "neighbours", "neighbor": "neighbour", "tons": "tonnes", "ton": "tonne",
            "mustache": "moustache", "mustaches": "moustaches", "fertilizer": "fertiliser", "center": "centre", "centers": "centres", "siwa": "sihwa", "shiwa": "sihwa"}
# True homophones (identical pronunciation) that speech-to-text picks between by guessing the meaning.
HOMOPHONE = {"breaking": "braking", "break": "brake", "breaks": "brakes", "marx": "marks"}
# Whisper spells uncommon names by sound; these are the same spoken word. Only names go here, never ordinary words.
SOUNDALIKE = {"appert": {"apert", "upper", "apper"}, "bryan": {"brian"}, "beechey": {"beachy", "beechy", "beachey"},
              "yeates": {"yates", "yeats"}, "durand": {"durant", "duran"}, "donkin": {"dunkin", "donkey"}, "lyman": {"leiman", "lymon"},
              "abbey": {"abby"}}
def _canon(ws):
    """number phrasing that sounds alike: "a hundred" = "one hundred", "hundred and forty" = "hundred forty"; names by SOUNDALIKE"""
    out = []
    for i, w in enumerate(ws):
        if w == "and" and i and ws[i - 1] in ("hundred", "thousand", "million") and i + 1 < len(ws) and ws[i + 1] in ONES + TENS: continue
        if w == "a" and i + 1 < len(ws) and ws[i + 1] in ("hundred", "thousand", "million"): w = "one"
        w = SPELLING.get(w, HOMOPHONE.get(w, w))
        for k, v in SOUNDALIKE.items():
            if w in v: w = k
        out.append(w)
    for i in range(len(out) - 2):   # "twenty three and a half" = "twenty three point five"
        if out[i:i + 3] == ["and", "a", "half"] and i and out[i - 1] in ONES + TENS: out[i:i + 3] = ["point", "five", ""]
    return [w for w in out if w]
def _merged_s(tokens):
    """A plural "s" running into a word that starts with an s sound ("cans still", "ships sailed") is one sibilant in
    speech; speech-to-text can't hear the word boundary and writes the singular. Accept only that exact case."""
    outs = [[]]
    for i, t in enumerate(tokens):
        nxt = tokens[i + 1] if i + 1 < len(tokens) else ""
        alts = [t, t[:-1]] if len(t) > 3 and t.endswith("s") and not t.endswith("ss") and nxt[:1] in ("s", "z") else [t]
        outs = [o + [a] for o in outs for a in alts][:16]
    return outs
def same_words(script, heard):
    """True if the transcript says exactly the script's words (ignoring case, punctuation, number formatting, name spelling)"""
    s_opts = {tuple(_canon(x)) for v in _merged_s(norm(script)) for x in _expand(v)}
    return any(tuple(_canon(h)) in s_opts for h in _expand(norm(heard)))
