"""مولّد تلقائياً — مكتبة askput لـ APL.

مكتبة askput للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية askput، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASKPUT_FUNCS = {
    "اسكبوت_فاليداتورس_فاليدات_باتيرن": "askput.validators.validate_pattern",
    "اسكبوت_فاليداتورس_فاليدات_باسورد_سترينجث": "askput.validators.validate_password_strength",
    "اسكبوت_فاليداتورس_فاليدات_تشويك": "askput.validators.validate_choice",
    "اسكبوت_فاليداتورس_فاليدات_صحيح": "askput.validators.validate_int",
    "اسكبوت_فاليداتورس_فاليدات_عشري": "askput.validators.validate_float",
    "اسكبوت_فاليداتورس_فاليدات_كونفيرم": "askput.validators.validate_confirm",
    "اسكبوت_فاليداتورس_فاليدات_نص": "askput.validators.validate_str",
    "اسكبوت_فاليداتورس_فاليدات_يميل": "askput.validators.validate_email",
    "اسكبوت_كور_اسك": "askput.core.Ask",
    "اسكبوت_كور_اسك_باتيرن": "askput.core.Ask.pattern",
    "اسكبوت_كور_اسك_باسورد": "askput.core.Ask.password",
    "اسكبوت_كور_اسك_باسورد_سترونج": "askput.core.Ask.password_strong",
    "اسكبوت_كور_اسك_تشويك": "askput.core.Ask.choice",
    "اسكبوت_كور_اسك_تيميد": "askput.core.Ask.timed",
    "اسكبوت_كور_اسك_صحيح": "askput.core.Ask.int",
    "اسكبوت_كور_اسك_عشري": "askput.core.Ask.float",
    "اسكبوت_كور_اسك_كونفيرم": "askput.core.Ask.confirm",
    "اسكبوت_كور_اسك_كونفيرم_فراس": "askput.core.Ask.confirm_phrase",
    "اسكبوت_كور_اسك_مولتي": "askput.core.Ask.multi",
    "اسكبوت_كور_اسك_نص": "askput.core.Ask.string",
    "اسكبوت_كور_اسك_يميل": "askput.core.Ask.email",
}

ASKPUT_CONSTS = {
}

IMPORT_MODULES = ['askput', 'askput.core', 'askput.validators']
IMPORT_CHECK = r"(?<![\w.])(?:askput)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASKPUT_HELP = [
    "# askput - مكتبة askput للغة APL",
]

_ASKPUT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _askput_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASKPUT_CONSTS:
        return ASKPUT_CONSTS[word]
    if word in ASKPUT_FUNCS:
        return ASKPUT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASKPUT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASKPUT_TOKEN.sub(_askput_replace, text)
