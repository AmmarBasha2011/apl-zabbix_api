"""مولّد تلقائياً — مكتبة zabbix_api لـ APL.

مكتبة zabbix_api للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية zabbix_api، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ZABBIX_API_FUNCS = {
    "زابيكس_ابي_API_مهلة": "zabbix_api.APITimeout",
    "زابيكس_ابي_الريدي_يكسيستس": "zabbix_api.Already_Exists",
    "زابيكس_ابي_تشيكاوث": "zabbix_api.checkauth",
    "زابيكس_ابي_دوجسون": "zabbix_api.dojson",
    "زابيكس_ابي_زابيكس_API": "zabbix_api.ZabbixAPI",
    "زابيكس_ابي_زابيكس_API_ابي_فيرسيون": "zabbix_api.ZabbixAPI.api_version",
    "زابيكس_ابي_زابيكس_API_استثناء": "zabbix_api.ZabbixAPIException",
    "زابيكس_ابي_زابيكس_API_تيست_لوجين": "zabbix_api.ZabbixAPI.test_login",
    "زابيكس_ابي_زابيكس_API_جسون_وبج": "zabbix_api.ZabbixAPI.json_obj",
    "زابيكس_ابي_زابيكس_API_دو_ريكويست": "zabbix_api.ZabbixAPI.do_request",
    "زابيكس_ابي_زابيكس_API_ديبوج": "zabbix_api.ZabbixAPI.debug",
    "زابيكس_ابي_زابيكس_API_ريسينت_كويري": "zabbix_api.ZabbixAPI.recent_query",
    "زابيكس_ابي_زابيكس_API_سوب_كلاس": "zabbix_api.ZabbixAPISubClass",
    "زابيكس_ابي_زابيكس_API_سوب_كلاس_جسون_وبج": "zabbix_api.ZabbixAPISubClass.json_obj",
    "زابيكس_ابي_زابيكس_API_سوب_كلاس_دو_ريكويست": "zabbix_api.ZabbixAPISubClass.do_request",
    "زابيكس_ابي_زابيكس_API_سوب_كلاس_ونيفيرسال": "zabbix_api.ZabbixAPISubClass.universal",
    "زابيكس_ابي_زابيكس_API_ضبط_سجل_ليفيل": "zabbix_api.ZabbixAPI.set_log_level",
    "زابيكس_ابي_زابيكس_API_لوجاوت": "zabbix_api.ZabbixAPI.logout",
    "زابيكس_ابي_زابيكس_API_لوجيد_ين": "zabbix_api.ZabbixAPI.logged_in",
    "زابيكس_ابي_زابيكس_API_لوجين": "zabbix_api.ZabbixAPI.login",
    "زابيكس_ابي_فيرسيون_كومبار": "zabbix_api.version_compare",
    "زابيكس_ابي_ينفاليد_بروتو_خطأ": "zabbix_api.InvalidProtoError",
}

ZABBIX_API_CONSTS = {
    "زابيكس_ابي_HAS_سلكونتيكست": "zabbix_api.HAS_SSLCONTEXT",
}

IMPORT_MODULES = ['zabbix_api']
IMPORT_CHECK = r"(?<![\w.])(?:zabbix_api)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ZABBIX_API_HELP = [
    "# zabbix_api - مكتبة zabbix_api للغة APL",
]

_ZABBIX_API_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _zabbix_api_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ZABBIX_API_CONSTS:
        return ZABBIX_API_CONSTS[word]
    if word in ZABBIX_API_FUNCS:
        return ZABBIX_API_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ZABBIX_API_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ZABBIX_API_TOKEN.sub(_zabbix_api_replace, text)
