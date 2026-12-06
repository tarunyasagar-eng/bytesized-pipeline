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
    # apostrophes are dropped: "ship's"/"ships'"/"ships" and "Cook's"/"Cooks" sound the same, and Whisper picks freely
    return [w for w in (re.sub(r"[^a-z0-9]", "", x.lower()) for x in re.split(r"[\s\-—–/]+", text)) if w]
def _expand(tokens):
    """all spellings of a token list, digits spelled out year-style and cardinal-style (capped)"""
    outs = [[]]
    for t in tokens:
        if t.isdigit():
            n = int(t); alts = {tuple(_cardinal(n)), tuple(_year(n))}
        elif re.fullmatch(r"\d+s", t):   # "1850s" -> "eighteen fifties"
            n = int(t[:-1]); y = _year(n); alts = {tuple(y[:-1] + [y[-1][:-1] + "ies" if y[-1].endswith("y") else y[-1] + "s"])}
        elif re.fullmatch(r"\d+(st|nd|rd|th)", t):
            alts = {(t,)}
        else:
            alts = {(t,)}
        outs = [o + list(a) for o in outs for a in alts][:64]
    return outs
def same_words(script, heard):
    """True if the transcript says exactly the script's words (ignoring case, punctuation, number formatting)"""
    s = norm(script); hs = _expand(norm(heard))
    s_opts = _expand(s)
    return any(h == x for h in hs for x in s_opts)
