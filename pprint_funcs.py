"""مولّد تلقائياً — مكتبة pprint لـ APL.

مكتبة pprint للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pprint، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PPRINT_FUNCS = {
    "طباعة_ب": "pprint.pp",
    "طباعة_بريتي_برينتير": "pprint.PrettyPrinter",
    "طباعة_بريتي_برينتير_برينت": "pprint.PrettyPrinter.pprint",
    "طباعة_بريتي_برينتير_بفورمات": "pprint.PrettyPrinter.pformat",
    "طباعة_بريتي_برينتير_فورمات": "pprint.PrettyPrinter.format",
    "طباعة_بريتي_برينتير_يسريدابل": "pprint.PrettyPrinter.isreadable",
    "طباعة_بريتي_برينتير_يسريكورسيف": "pprint.PrettyPrinter.isrecursive",
    "طباعة_جميلة": "pprint.pprint",
    "طباعة_نص_جميل": "pprint.pformat",
    "طباعة_سافيريبر": "pprint.saferepr",
    "طباعة_يسريدابل": "pprint.isreadable",
    "طباعة_يسريكورسيف": "pprint.isrecursive",
}

PPRINT_CONSTS = {
}

IMPORT_MODULES = ['pprint']
IMPORT_CHECK = r"(?<![\w.])(?:pprint)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PPRINT_HELP = [
    "# pprint - مكتبة pprint للغة APL",
]

_PPRINT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pprint_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PPRINT_CONSTS:
        return PPRINT_CONSTS[word]
    if word in PPRINT_FUNCS:
        return PPRINT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PPRINT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PPRINT_TOKEN.sub(_pprint_replace, text)

# The language substitutes this library's words through PPRINT_PATTERN
# (core/runner/inline_replacer.py compiles it directly), so the pattern has to
# exist even though this file also ships PPRINT_SUBSTITUTE.
PPRINT_PATTERN = r"(?<![\w.\u0600-\u06FF])(" + "|".join(
    sorted((re.escape(word) for word in PPRINT_FUNCS), key=len, reverse=True)
) + r")\s*\("
