"""مولّد تلقائياً — مكتبة astatine لـ APL.

مكتبة astatine للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية astatine، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASTATINE_FUNCS = {
    "استاتين_جلب_اتريبوت_اسم": "astatine.get_attribute_name",
    "استاتين_جلب_توبليفيل_كومينتس": "astatine.get_toplevel_comments",
    "استاتين_جلب_دوكسترينج_لينينو": "astatine.get_docstring_lineno",
    "استاتين_جلب_كونتيكستماناجيرس": "astatine.get_contextmanagers",
    "استاتين_جلب_كونستانتس": "astatine.get_constants",
    "استاتين_كوارجس_فروم_نود": "astatine.kwargs_from_node",
    "استاتين_مارك_نص_رانجيس": "astatine.mark_text_ranges",
    "استاتين_هل_نوع_تشيكينج": "astatine.is_type_checking",
}

ASTATINE_CONSTS = {
}

IMPORT_MODULES = ['astatine']
IMPORT_CHECK = r"(?<![\w.])(?:astatine)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASTATINE_HELP = [
    "# astatine - مكتبة astatine للغة APL",
]

_ASTATINE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _astatine_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASTATINE_CONSTS:
        return ASTATINE_CONSTS[word]
    if word in ASTATINE_FUNCS:
        return ASTATINE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASTATINE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASTATINE_TOKEN.sub(_astatine_replace, text)
