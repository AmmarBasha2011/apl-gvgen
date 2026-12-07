"""مولّد تلقائياً — مكتبة gvgen لـ APL.

مكتبة gvgen للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gvgen، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GVGEN_FUNCS = {
    "جفجين_جف_جين": "gvgen.GvGen",
    "جفجين_جف_جين_بروبيرتي_ألحق": "gvgen.GvGen.propertyAppend",
    "جفجين_جف_جين_بروبيرتي_احذف": "gvgen.GvGen.propertyRemove",
    "جفجين_جف_جين_بروبيرتي_جلب": "gvgen.GvGen.propertyGet",
    "جفجين_جف_جين_بروبيرتي_فوريتش_لينكس_ألحق": "gvgen.GvGen.propertyForeachLinksAppend",
    "جفجين_جف_جين_بروبيرتيس_اس_نص_جلب": "gvgen.GvGen.propertiesAsStringGet",
    "جفجين_جف_جين_بروبيرتيس_لينك_اس_نص_جلب": "gvgen.GvGen.propertiesLinkAsStringGet",
    "جفجين_جف_جين_بروس": "gvgen.GvGen.browse",
    "جفجين_جف_جين_تري": "gvgen.GvGen.tree",
    "جفجين_جف_جين_تري_ديبوج": "gvgen.GvGen.tree_debug",
    "جفجين_جف_جين_جديد_عنصر": "gvgen.GvGen.newItem",
    "جفجين_جف_جين_جديد_لينك": "gvgen.GvGen.newLink",
    "جفجين_جف_جين_دوت": "gvgen.GvGen.dot",
    "جفجين_جف_جين_دوت_لينكس": "gvgen.GvGen.dotLinks",
    "جفجين_جف_جين_ديبوج": "gvgen.GvGen.debug",
    "جفجين_جف_جين_ستيل_ألحق": "gvgen.GvGen.styleAppend",
    "جفجين_جف_جين_ستيل_ابلي": "gvgen.GvGen.styleApply",
    "جفجين_جف_جين_ستيل_افتراضي_ألحق": "gvgen.GvGen.styleDefaultAppend",
    "جفجين_جف_جين_ضبط_خيارات": "gvgen.GvGen.setOptions",
    "جفجين_جف_جين_قفل_نود": "gvgen.GvGen.lockNode",
    "جفجين_جف_جين_كوليكت_ليفيس": "gvgen.GvGen.collectLeaves",
    "جفجين_جف_جين_كوليكت_ونلوكيد_ليفيس": "gvgen.GvGen.collectUnlockedLeaves",
    "جفجين_جف_جين_ليجيند_ألحق": "gvgen.GvGen.legendAppend",
}

GVGEN_CONSTS = {
}

IMPORT_MODULES = ['gvgen']
IMPORT_CHECK = r"(?<![\w.])(?:gvgen)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GVGEN_HELP = [
    "# gvgen - مكتبة gvgen للغة APL",
]

_GVGEN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gvgen_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GVGEN_CONSTS:
        return GVGEN_CONSTS[word]
    if word in GVGEN_FUNCS:
        return GVGEN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GVGEN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GVGEN_TOKEN.sub(_gvgen_replace, text)
