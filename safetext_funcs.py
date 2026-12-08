"""مولّد تلقائياً — مكتبة safetext لـ APL.

مكتبة safetext للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية safetext، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SAFETEXT_FUNCS = {
    "سافيتيكست_بروفانيتي_تشيكير": "safetext.ProfanityChecker",
    "سافيتيكست_بروفانيتي_تشيكير_تشيك": "safetext.ProfanityChecker.check",
    "سافيتيكست_بروفانيتي_تشيكير_جلب_باد_كلمات": "safetext.ProfanityChecker.get_bad_words",
    "سافيتيكست_بروفانيتي_تشيكير_سينسور": "safetext.ProfanityChecker.censor",
    "سافيتيكست_ساف_نص": "safetext.SafeText",
    "سافيتيكست_ساف_نص_تشيك_بروفانيتي": "safetext.SafeText.check_profanity",
    "سافيتيكست_ساف_نص_جلب_باد_كلمات": "safetext.SafeText.get_bad_words",
    "سافيتيكست_ساف_نص_سينسور_بروفانيتي": "safetext.SafeText.censor_profanity",
    "سافيتيكست_ساف_نص_ضبط_لانجواج": "safetext.SafeText.set_language",
    "سافيتيكست_ساف_نص_ضبط_لانجواج_فروم_سرت": "safetext.SafeText.set_language_from_srt",
    "سافيتيكست_ساف_نص_ضبط_لانجواج_فروم_نص": "safetext.SafeText.set_language_from_text",
    "سافيتيكست_موديرات_كونتينت_API": "safetext.ModerateContentAPI",
    "سافيتيكست_موديرات_كونتينت_API_تشيك": "safetext.ModerateContentAPI.check",
    "سافيتيكست_موديرات_كونتينت_API_جلب_باد_كلمات": "safetext.ModerateContentAPI.get_bad_words",
    "سافيتيكست_موديرات_كونتينت_API_سينسور": "safetext.ModerateContentAPI.censor",
    "سافيتيكست_وتيلس_افيلابل_لانجواجيس": "safetext.utils.available_languages",
    "سافيتيكست_وتيلس_ديتيكت_لانجواج_فروم_سرت": "safetext.utils.detect_language_from_srt",
    "سافيتيكست_وتيلس_ديتيكت_لانجواج_فروم_نص": "safetext.utils.detect_language_from_text",
    "سافيتيكست_وتيلس_ينيتياليز_ديتيكتور": "safetext.utils.initialize_detector",
}

SAFETEXT_CONSTS = {
}

IMPORT_MODULES = ['safetext', 'safetext.utils']
IMPORT_CHECK = r"(?<![\w.])(?:safetext)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SAFETEXT_HELP = [
    "# safetext - مكتبة safetext للغة APL",
]

_SAFETEXT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _safetext_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SAFETEXT_CONSTS:
        return SAFETEXT_CONSTS[word]
    if word in SAFETEXT_FUNCS:
        return SAFETEXT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SAFETEXT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SAFETEXT_TOKEN.sub(_safetext_replace, text)
