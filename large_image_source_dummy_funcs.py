"""مولّد تلقائياً — مكتبة large_image_source_dummy لـ APL.

مكتبة large_image_source_dummy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية large_image_source_dummy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LARGE_IMAGE_SOURCE_DUMMY_FUNCS = {
    "لارج_يماج_ساورك_دومي_افتح": "large_image_source_dummy.open",
    "لارج_يماج_ساورك_دومي_دومي_تيل_ساورك": "large_image_source_dummy.DummyTileSource",
    "لارج_يماج_ساورك_دومي_دومي_تيل_ساورك_جلب_تيل": "large_image_source_dummy.DummyTileSource.getTile",
    "لارج_يماج_ساورك_دومي_دومي_تيل_ساورك_كان_اقرأ": "large_image_source_dummy.DummyTileSource.canRead",
    "لارج_يماج_ساورك_دومي_كان_اقرأ": "large_image_source_dummy.canRead",
}

LARGE_IMAGE_SOURCE_DUMMY_CONSTS = {
}

IMPORT_MODULES = ['large_image_source_dummy']
IMPORT_CHECK = r"(?<![\w.])(?:large_image_source_dummy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LARGE_IMAGE_SOURCE_DUMMY_HELP = [
    "# large_image_source_dummy - مكتبة large_image_source_dummy للغة APL",
]

_LARGE_IMAGE_SOURCE_DUMMY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _large_image_source_dummy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LARGE_IMAGE_SOURCE_DUMMY_CONSTS:
        return LARGE_IMAGE_SOURCE_DUMMY_CONSTS[word]
    if word in LARGE_IMAGE_SOURCE_DUMMY_FUNCS:
        return LARGE_IMAGE_SOURCE_DUMMY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LARGE_IMAGE_SOURCE_DUMMY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LARGE_IMAGE_SOURCE_DUMMY_TOKEN.sub(_large_image_source_dummy_replace, text)
