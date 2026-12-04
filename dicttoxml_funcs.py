"""مولّد تلقائياً — مكتبة dicttoxml لـ APL.

مكتبة dicttoxml للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dicttoxml، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DICTTOXML_FUNCS = {
    "ديكتوكسمل_افتراضي_عنصر_فونك": "dicttoxml.default_item_func",
    "ديكتوكسمل_جلب_فريد_يد": "dicttoxml.get_unique_id",
    "ديكتوكسمل_جلب_كسمل_نوع": "dicttoxml.get_xml_type",
    "ديكتوكسمل_ديكتوكسمل": "dicttoxml.dicttoxml",
    "ديكتوكسمل_ضبط_ديبوج": "dicttoxml.set_debug",
    "ديكتوكسمل_كونفيرت": "dicttoxml.convert",
    "ديكتوكسمل_كونفيرت_قائمة": "dicttoxml.convert_list",
    "ديكتوكسمل_كونفيرت_قاموس": "dicttoxml.convert_dict",
    "ديكتوكسمل_كونفيرت_كف": "dicttoxml.convert_kv",
    "ديكتوكسمل_كونفيرت_لاشيء": "dicttoxml.convert_none",
    "ديكتوكسمل_كونفيرت_منطقي": "dicttoxml.convert_bool",
    "ديكتوكسمل_ماك_اترسترينج": "dicttoxml.make_attrstring",
    "ديكتوكسمل_ماك_فاليد_كسمل_اسم": "dicttoxml.make_valid_xml_name",
    "ديكتوكسمل_ماك_يد": "dicttoxml.make_id",
    "ديكتوكسمل_مفتاح_هل_فاليد_كسمل": "dicttoxml.key_is_valid_xml",
    "ديكتوكسمل_وراب_كداتا": "dicttoxml.wrap_cdata",
    "ديكتوكسمل_ونيكود_مي": "dicttoxml.unicode_me",
    "ديكتوكسمل_يسكاب_كسمل": "dicttoxml.escape_xml",
}

DICTTOXML_CONSTS = {
}

IMPORT_MODULES = ['dicttoxml']
IMPORT_CHECK = r"(?<![\w.])(?:dicttoxml)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DICTTOXML_HELP = [
    "# dicttoxml - مكتبة dicttoxml للغة APL",
]

_DICTTOXML_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dicttoxml_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DICTTOXML_CONSTS:
        return DICTTOXML_CONSTS[word]
    if word in DICTTOXML_FUNCS:
        return DICTTOXML_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DICTTOXML_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DICTTOXML_TOKEN.sub(_dicttoxml_replace, text)
