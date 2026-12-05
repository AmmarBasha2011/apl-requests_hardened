"""مولّد تلقائياً — مكتبة requests_hardened لـ APL.

مكتبة requests_hardened للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية requests_hardened، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REQUESTS_HARDENED_FUNCS = {
    "ريكويستس_هاردينيد_إعداد_إعداد": "requests_hardened.config.Config",
    "ريكويستس_هاردينيد_كلينت_HTTP_سيسيون": "requests_hardened.client.HTTPSession",
    "ريكويستس_هاردينيد_كلينت_HTTP_سيسيون_بريبار_ريكويست": "requests_hardened.client.HTTPSession.prepare_request",
    "ريكويستس_هاردينيد_كلينت_HTTP_سيسيون_سيند": "requests_hardened.client.HTTPSession.send",
    "ريكويستس_هاردينيد_ماناجير_ماناجير": "requests_hardened.manager.Manager",
    "ريكويستس_هاردينيد_ماناجير_ماناجير_جلب_سيسيون": "requests_hardened.manager.Manager.get_session",
    "ريكويستس_هاردينيد_ماناجير_ماناجير_سيند_ريكويست": "requests_hardened.manager.Manager.send_request",
    "ريكويستس_هاردينيد_ماناجير_ماناجير_كلون": "requests_hardened.manager.Manager.clone",
    "ريكويستس_هاردينيد_يب_صفّي_ادابتير_IP_صفّي_ادابتير": "requests_hardened.ip_filter_adapter.IPFilterAdapter",
    "ريكويستس_هاردينيد_يب_صفّي_ادابتير_IP_صفّي_ادابتير_بويلد_كونيكتيون_بول_مفتاح_اتريبوتيس": "requests_hardened.ip_filter_adapter.IPFilterAdapter.build_connection_pool_key_attributes",
    "ريكويستس_هاردينيد_يب_صفّي_ادابتير_IP_صفّي_ادابتير_جلب_كونيكتيون": "requests_hardened.ip_filter_adapter.IPFilterAdapter.get_connection",
    "ريكويستس_هاردينيد_يب_صفّي_جلب_يب_ادريس": "requests_hardened.ip_filter.get_ip_address",
    "ريكويستس_هاردينيد_يب_صفّي_صفّي_هوست": "requests_hardened.ip_filter.filter_host",
    "ريكويستس_هاردينيد_يب_صفّي_ينفاليد_IP_ادريس": "requests_hardened.ip_filter.InvalidIPAddress",
}

REQUESTS_HARDENED_CONSTS = {
}

IMPORT_MODULES = ['requests_hardened', 'requests_hardened.client', 'requests_hardened.config', 'requests_hardened.ip_filter', 'requests_hardened.ip_filter_adapter', 'requests_hardened.manager']
IMPORT_CHECK = r"(?<![\w.])(?:requests_hardened)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REQUESTS_HARDENED_HELP = [
    "# requests_hardened - مكتبة requests_hardened للغة APL",
]

_REQUESTS_HARDENED_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _requests_hardened_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REQUESTS_HARDENED_CONSTS:
        return REQUESTS_HARDENED_CONSTS[word]
    if word in REQUESTS_HARDENED_FUNCS:
        return REQUESTS_HARDENED_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REQUESTS_HARDENED_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REQUESTS_HARDENED_TOKEN.sub(_requests_hardened_replace, text)
