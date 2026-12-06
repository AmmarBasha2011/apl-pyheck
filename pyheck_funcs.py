"""مولّد تلقائياً — مكتبة pyheck لـ APL.

مكتبة pyheck للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyheck، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYHECK_FUNCS = {
    "بيهيك_بيهيك_تيتل": "pyheck.pyheck.title",
    "بيهيك_بيهيك_تيتل_كثير": "pyheck.pyheck.title_many",
    "بيهيك_بيهيك_سناك": "pyheck.pyheck.snake",
    "بيهيك_بيهيك_سناك_كثير": "pyheck.pyheck.snake_many",
    "بيهيك_بيهيك_شاوتي_سناك": "pyheck.pyheck.shouty_snake",
    "بيهيك_بيهيك_شاوتي_سناك_كثير": "pyheck.pyheck.shouty_snake_many",
    "بيهيك_بيهيك_شاوتي_كيباب": "pyheck.pyheck.shouty_kebab",
    "بيهيك_بيهيك_شاوتي_كيباب_كثير": "pyheck.pyheck.shouty_kebab_many",
    "بيهيك_بيهيك_كيباب": "pyheck.pyheck.kebab",
    "بيهيك_بيهيك_كيباب_كثير": "pyheck.pyheck.kebab_many",
    "بيهيك_بيهيك_لوير_كاميل": "pyheck.pyheck.lower_camel",
    "بيهيك_بيهيك_لوير_كاميل_كثير": "pyheck.pyheck.lower_camel_many",
    "بيهيك_بيهيك_وبير_كاميل": "pyheck.pyheck.upper_camel",
    "بيهيك_بيهيك_وبير_كاميل_كثير": "pyheck.pyheck.upper_camel_many",
}

PYHECK_CONSTS = {
}

IMPORT_MODULES = ['pyheck', 'pyheck.pyheck']
IMPORT_CHECK = r"(?<![\w.])(?:pyheck)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYHECK_HELP = [
    "# pyheck - مكتبة pyheck للغة APL",
]

_PYHECK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyheck_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYHECK_CONSTS:
        return PYHECK_CONSTS[word]
    if word in PYHECK_FUNCS:
        return PYHECK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYHECK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYHECK_TOKEN.sub(_pyheck_replace, text)
