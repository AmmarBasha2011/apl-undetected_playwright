"""مولّد تلقائياً — مكتبة undetected_playwright لـ APL.

مكتبة undetected_playwright للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية undetected_playwright، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UNDETECTED_PLAYWRIGHT_FUNCS = {
    "ونديتيكتيد_بليوريغت_تارنيشيد_تارنيشيد": "undetected_playwright.tarnished.Tarnished",
    "ونديتيكتيد_بليوريغت_تارنيشيد_تارنيشيد_ابلي_ستيلث": "undetected_playwright.tarnished.Tarnished.apply_stealth",
    "ونديتيكتيد_بليوريغت_تارنيشيد_تارنيشيد_ستوراج_حالة": "undetected_playwright.tarnished.Tarnished.storage_state",
    "ونديتيكتيد_بليوريغت_تارنيشيد_تارنيشيد_يكسيكوت": "undetected_playwright.tarnished.Tarnished.execute",
    "ونديتيكتيد_بليوريغت_تارنيشيد_مالينيا": "undetected_playwright.tarnished.Malenia",
    "ونديتيكتيد_بليوريغت_تارنيشيد_مالينيا_ابلي_ستيلث": "undetected_playwright.tarnished.Malenia.apply_stealth",
    "ونديتيكتيد_بليوريغت_تارنيشيد_مالينيا_ستوراج_حالة": "undetected_playwright.tarnished.Malenia.storage_state",
    "ونديتيكتيد_بليوريغت_تارنيشيد_مالينيا_يكسيكوت": "undetected_playwright.tarnished.Malenia.execute",
    "ونديتيكتيد_بليوريغت_نينجا_ستيلث_اسينك": "undetected_playwright.ninja.stealth_async",
    "ونديتيكتيد_بليوريغت_نينجا_ستيلث_تزامن": "undetected_playwright.ninja.stealth_sync",
}

UNDETECTED_PLAYWRIGHT_CONSTS = {
}

IMPORT_MODULES = ['undetected_playwright', 'undetected_playwright.ninja', 'undetected_playwright.tarnished']
IMPORT_CHECK = r"(?<![\w.])(?:undetected_playwright)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UNDETECTED_PLAYWRIGHT_HELP = [
    "# undetected_playwright - مكتبة undetected_playwright للغة APL",
]

_UNDETECTED_PLAYWRIGHT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _undetected_playwright_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UNDETECTED_PLAYWRIGHT_CONSTS:
        return UNDETECTED_PLAYWRIGHT_CONSTS[word]
    if word in UNDETECTED_PLAYWRIGHT_FUNCS:
        return UNDETECTED_PLAYWRIGHT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UNDETECTED_PLAYWRIGHT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UNDETECTED_PLAYWRIGHT_TOKEN.sub(_undetected_playwright_replace, text)
