"""Turn inline markdown and written notation into text that reads well aloud."""
from __future__ import annotations

import re

from num2words import num2words

_EMOJI = re.compile("[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F\u200D\u20E3]")


def strip_markup(text: str) -> str:
    """Remove Obsidian and markdown syntax, keeping the words."""
    text = re.sub(r"%%.*?%%|<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"!\[\[[^\]]*\]\]|!\[[^\]]*\]\([^)]*\)", "", text)
    text = re.sub(r"\[\[(?:[^\]|]*\|)?#?([^\]|]*)\]\]", r"\1", text)
    text = re.sub(r"\[\*\*([^\]]*?)\*\*\s*::\s*([^\]]*)\]", r"\1: \2", text)
    text = re.sub(r"\[\[", "", text).replace("]]", "")             # unclosed links
    text = re.sub(r"\[cite[^\]]*\]|\^\[[^\]]*\]|\[\^[^\]]*\]", "", text)
    text = re.sub(r"\^[A-Za-z][\w-]*", "", text)                    # ^verified markers
    text = re.sub(r"^\s*\[[ xX]\]\s*", "", text)                    # checkboxes
    text = re.sub(r"\$([^$\n]{1,60})\$", lambda m: re.sub(r"[_^{}\\]+", " ", m[1]).strip(), text)
    text = re.sub(r"\[([^\]]+)\]\((?:[^()]|\([^)]*\))*\)", r"\1", text)
    text = re.sub(r"<?https?://\S+?>?(?=[\s,;)]|\.?$)", "", text)
    text = re.sub(r"</?[a-zA-Z][^>]*>", "", text)
    text = re.sub(r"\[!([\w-]+)\]", r"\1", text)
    text = text.replace("`", "")
    text = re.sub(r"\[([A-Z][A-Za-z -]{2,30})\](?!\()", r"\1:", text)      # [Application] tags
    text = re.sub(r"\*+|~~|==", "", text)
    text = re.sub(r"(?<!\w)_+|_+(?!\w)", "", text)
    text = re.sub(r"(?<![\w&])#(?=[A-Za-z])[\w/-]+", "", text)
    return _EMOJI.sub("", text)


_DENOMINATORS = {2: ("half", "halves"), 4: ("quarter", "quarters"), 8: ("eighth", "eighths"),
                 10: ("tenth", "tenths"), 16: ("sixteenth", "sixteenths"), 32: ("thirty-second", "thirty-seconds")}


def _fraction(whole: str | None, top: str, bottom: str) -> str:
    n, d = int(top), int(bottom)
    part = f"{num2words(n)} {_DENOMINATORS[d][n != 1]}"
    if whole:
        return f"{whole} and {'a ' + _DENOMINATORS[d][0] if n == 1 else part}"
    if n == 1 and d in (2, 4):
        return _DENOMINATORS[d][0]                       # "half ounce", "quarter inch"
    return part


# written unit -> (singular, plural)
_UNITS = {
    "oz": ("ounce", "ounces"), "lbs": ("pound", "pounds"), "lb": ("pound", "pounds"),
    "ft": ("foot", "feet"), "mm": ("millimeter", "millimeters"),
    "cm": ("centimeter", "centimeters"), "mph": ("mile per hour", "miles per hour"),
    "sec": ("second", "seconds"), "min": ("minute", "minutes"),
}
# A unit followed by one of these words is the end of a quantity ("3 lb in winter"),
# otherwise it is describing the next noun ("12 lb fluorocarbon").
_AFTER_QUANTITY = r"(?:of|or|and|to|in|on|at|is|are|with|for|from|per|by|when|while|the|a|an|below|above|under|over)\b"
_UNIT_RE = re.compile(
    r"(?P<num>\d+(?:\.\d+)?|(?:\d+ and )?(?:a |[a-z]+[ -])?(?:half|halves|quarters?|eighths?|tenths?|sixteenths?))"
    r"[ -]?(?P<unit>" + "|".join(_UNITS) + r")(?![\w])(?P<dot>\.?)"
)


def _unit(m: re.Match) -> str:
    num, unit, dot = m["num"], m["unit"], m["dot"]
    rest = m.string[m.end():]
    attributive = not dot and re.match(r" (?!" + _AFTER_QUANTITY + r")[a-z]", rest) is not None
    singular, plural = _UNITS[unit]
    fraction_of_one = bool(re.fullmatch(r"(?:a )?(?:one |[a-z-]+ )?(?:half|halves|quarters?|eighths?|tenths?|sixteenths?)", num))
    word = singular if attributive or num == "1" or fraction_of_one else plural
    # keep a full stop only where it ends the sentence
    stop = "." if dot and (not rest.strip() or re.match(r"\s+[A-Z]", rest)) else ""
    return f"{num} {word}{stop}"


def normalize(text: str, lexicon: dict[str, str] | None = None) -> str:
    """Expand symbols, units and abbreviations. Input must already be markup-free."""
    for written, spoken in (lexicon or {}).items():
        text = re.sub(rf"(?<!\w){re.escape(written)}(?!\w)", spoken, text)

    text = text.translate(str.maketrans({"“": '"', "”": '"', "’": "'", "‘": "'", "′": "'", "″": '"'}))
    for pattern, spoken in (
        (r"\be\.g\.,?", "for example,"), (r"\bi\.e\.,?", "that is,"), (r"\bvs\.?(?=\s)", "versus"),
        (r"\bet al\.", "and colleagues"), (r"\betc\.(?=\s+[A-Z]|\s*$)", "and so on."),
        (r"\betc\.", "and so on"), (r"\bapprox\.", "approximately"), (r"\bca\.(?=\s*\d)", "around"),
    ):
        text = re.sub(pattern, spoken, text)

    # feet and inches: 7'0" -> 7 foot, 6'10" -> 6 foot 10
    text = re.sub(r"(\d+)'\s?(\d{1,2})\"?", lambda m: f"{m[1]} foot" + (f" {m[2]}" if int(m[2]) else ""), text)

    # inches written as 4.5" (leave a closing quotation mark alone)
    text = re.sub(r'(\d+(?:\.\d+)?)"\s?[-–—]\s?(\d+(?:\.\d+)?)"', r"\1 to \2 inch", text)

    def inches(m: re.Match) -> str:
        opened = m.string.rfind('"', 0, m.start())
        if opened >= 0 and re.match(r'(?<![^\s(\[])"(?=\w)', m.string[opened:opened + 2]) \
                and (opened == 0 or m.string[opened - 1] in " ([") and not m.string[opened - 1:opened].isdigit():
            return m[0]                                   # this mark closes a quotation
        return f"{m[1]} inch"
    text = re.sub(r'(\d+(?:\.\d+)?)"', inches, text)

    # hook and line sizes
    text = re.sub(r"(?<![\w/])([1-9]|1[0-2])/0\b", r"\1 aught", text)
    text = re.sub(r"#(\d)", r"number \1", text)

    # fractions, including mixed numbers written 2-3/4 or 2 3/4
    text = re.sub(r"(?<![\d/.])(?:(\d+)[-–\s])?([1-9]|[12]\d|3[01])/(2|4|8|10|16|32)(?![\d/])",
                  lambda m: _fraction(m[1], m[2], m[3]) if int(m[2]) < int(m[3]) else m[0], text)

    text = re.sub(r"(?<![\d:])(\d{1,2}):00(?=\s?[AP]\.?M\b)", r"\1", text)
    text = re.sub(r"(?<![\d:])(\d{1,2}):00(?=\s(?:to|and|or)\s\d)", r"\1", text)
    text = re.sub(r"(?<![\d:])(\d{1,2}):00(?![\d:])", r"\1 o'clock", text)
    text = re.sub(r"\b(\d+)s(?=[ -](?:pause|hold|count|interval)s?\b)", r"\1 second", text)
    text = re.sub(r"(?<![\d:])(\d+(?:\.\d+)?):1(?![\d])", r"\1 to 1", text)
    # ranges: 10–12, 62-68 (not dates or phone-like chains)
    text = re.sub(r"(?<![\d-])(\d+(?:[.:]\d+)?(?:\s?[AP]M)?)\s?[–—]\s?(?=\$?\d)", r"\1 to ", text)
    text = re.sub(r"(?<![\d-])(\d{1,3}(?:\.\d+)?)-(?=\d{1,3}(?![\d-]))", r"\1 to ", text)
    text = re.sub(r"([a-z]) ?– ?(?=(?:one|two|three|five|seven)[ -])", r"\1 to ", text)

    text = re.sub(r"(\d)\s?°\s?F\b", r"\1 degrees Fahrenheit", text)
    text = re.sub(r"(\d)\s?°\s?C\b", r"\1 degrees Celsius", text)
    text = re.sub(r"(\d)\s?°", r"\1 degrees", text)
    text = re.sub(r"(\d)s\s?°\s?F\b", r"\1s Fahrenheit", text)
    text = re.sub(r"°\s?F\b", "degrees Fahrenheit", text)
    text = re.sub(r"(\d)\s?Hz\b", r"\1 hertz", text)
    text = re.sub(r"(\d)\s?ppt\b", r"\1 parts per thousand", text)
    text = re.sub(r"(\d|degrees(?: Fahrenheit)?)\+(?![\w\d])", r"\1 or more", text)
    text = re.sub(r"<\s?(?=\$?\d)", "under ", text)
    text = re.sub(r">\s?(?=\$?\d)", "over ", text)
    text = re.sub(r"(?<=\s)\+(?=\d)", "plus ", text)
    text = re.sub(r"\b[Aa]nd/[Oo]r\b", "and or", text)
    text = re.sub(r"(?<=[a-z])/(?=[A-Za-z])", " and ", text)
    text = _UNIT_RE.sub(_unit, text)
    text = re.sub(r"(\d)\s?%", r"\1 percent", text)

    for symbol, spoken in (
        ("<-->", " and back to "), ("-->", ", then "), ("->", ", then "), ("→", ", then "), ("⟶", ", then "),
        ("←", " from "), ("↔", " and "), ("⇒", " which means "), ("≥", " at least "), ("≤", " at most "),
        ("≈", " about "), ("~", " about "), ("±", " plus or minus "), ("×", " by "), ("&", " and "),
        ("§", " section "), ("•", " "), (" > ", " greater than "), (" < ", " less than "),
        (" + ", " plus "), (" = ", " equals "), ("|", ", "),
    ):
        text = text.replace(symbol, spoken)

    text = re.sub(r"\s*(?:—|\s–\s|\s--\s)\s*", ", ", text)
    text = text.replace("–", "-").replace("\\", "")
    text = re.sub(r"\s+([,.;:?!)])", r"\1", text)
    text = re.sub(r"\(\s*\)", "", text)
    text = re.sub(r",\s*(?=[,.;:?!])", "", text)
    return re.sub(r"\s+", " ", text).strip(" ,;")


def sentence(text: str) -> str:
    """Give a line terminal punctuation so the voice drops its pitch at the end."""
    if not text:
        return text
    return text if re.search(r"[.?!][\"')]*$", text) else text.rstrip(":;,") + "."


def speakable(raw: str, lexicon: dict[str, str] | None = None) -> str:
    """Full path from raw inline markdown to one spoken sentence or paragraph."""
    out = normalize(strip_markup(raw), lexicon)
    return sentence(out) if re.search(r"\w", out) else ""
