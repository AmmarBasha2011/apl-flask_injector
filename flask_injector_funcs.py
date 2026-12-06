"""مولّد تلقائياً — مكتبة flask_injector لـ APL.

مكتبة flask_injector للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flask_injector، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLASK_INJECTOR_FUNCS = {
    "فلاسك_ينجيكتور_بروسيس_قائمة": "flask_injector.process_list",
    "فلاسك_ينجيكتور_بروسيس_قاموس": "flask_injector.process_dict",
    "فلاسك_ينجيكتور_ريكويست_سكوب": "flask_injector.RequestScope",
    "فلاسك_ينجيكتور_ريكويست_سكوب_بريبار": "flask_injector.RequestScope.prepare",
    "فلاسك_ينجيكتور_ريكويست_سكوب_جلب": "flask_injector.RequestScope.get",
    "فلاسك_ينجيكتور_ريكويست_سكوب_كلينوب": "flask_injector.RequestScope.cleanup",
    "فلاسك_ينجيكتور_ريكويست_سكوب_كونفيجور": "flask_injector.RequestScope.configure",
    "فلاسك_ينجيكتور_فلاسك_مودول": "flask_injector.FlaskModule",
    "فلاسك_ينجيكتور_فلاسك_مودول_كونفيجور": "flask_injector.FlaskModule.configure",
    "فلاسك_ينجيكتور_فلاسك_ينجيكتور": "flask_injector.FlaskInjector",
    "فلاسك_ينجيكتور_مخزّن_بروفيدير_غلاف": "flask_injector.CachedProviderWrapper",
    "فلاسك_ينجيكتور_مخزّن_بروفيدير_غلاف_جلب": "flask_injector.CachedProviderWrapper.get",
    "فلاسك_ينجيكتور_وراب_فلاسك_ريستفول_ريساورك": "flask_injector.wrap_flask_restful_resource",
    "فلاسك_ينجيكتور_وراب_فون": "flask_injector.wrap_fun",
    "فلاسك_ينجيكتور_وراب_فونكتيون": "flask_injector.wrap_function",
    "فلاسك_ينجيكتور_وراب_كلاس_باسيد_عرض": "flask_injector.wrap_class_based_view",
    "فلاسك_ينجيكتور_ينستانك_ميثود_غلاف": "flask_injector.instance_method_wrapper",
}

FLASK_INJECTOR_CONSTS = {
}

IMPORT_MODULES = ['flask_injector']
IMPORT_CHECK = r"(?<![\w.])(?:flask_injector)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLASK_INJECTOR_HELP = [
    "# flask_injector - مكتبة flask_injector للغة APL",
]

_FLASK_INJECTOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flask_injector_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLASK_INJECTOR_CONSTS:
        return FLASK_INJECTOR_CONSTS[word]
    if word in FLASK_INJECTOR_FUNCS:
        return FLASK_INJECTOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLASK_INJECTOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLASK_INJECTOR_TOKEN.sub(_flask_injector_replace, text)
