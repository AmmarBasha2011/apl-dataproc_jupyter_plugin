"""مولّد تلقائياً — مكتبة dataproc_jupyter_plugin لـ APL.

مكتبة dataproc_jupyter_plugin للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dataproc_jupyter_plugin، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DATAPROC_JUPYTER_PLUGIN_FUNCS = {
    "باي_موجة_ثالثة_كريدينتيالس_جلب_مخزّن": "dataproc_jupyter_plugin.credentials.get_cached",
    "باي_موجة_ثالثة_هاندليرس_إعداد_هاندلير": "dataproc_jupyter_plugin.handlers.ConfigHandler",
    "باي_موجة_ثالثة_هاندليرس_إعداد_هاندلير_بوست": "dataproc_jupyter_plugin.handlers.ConfigHandler.post",
    "باي_موجة_ثالثة_هاندليرس_بيج_لاك_كاتالوجس_هاندلير": "dataproc_jupyter_plugin.handlers.BigLakeCatalogsHandler",
    "باي_موجة_ثالثة_هاندليرس_بيج_لاك_كاتالوجس_هاندلير_جلب": "dataproc_jupyter_plugin.handlers.BigLakeCatalogsHandler.get",
    "باي_موجة_ثالثة_هاندليرس_داتابروك_بلوجين_إعداد": "dataproc_jupyter_plugin.handlers.DataprocPluginConfig",
    "باي_موجة_ثالثة_هاندليرس_ريساورك_ماناجير_هاندلير": "dataproc_jupyter_plugin.handlers.ResourceManagerHandler",
    "باي_موجة_ثالثة_هاندليرس_ريساورك_ماناجير_هاندلير_بوست": "dataproc_jupyter_plugin.handlers.ResourceManagerHandler.post",
    "باي_موجة_ثالثة_هاندليرس_سجل_هاندلير": "dataproc_jupyter_plugin.handlers.LogHandler",
    "باي_موجة_ثالثة_هاندليرس_سجل_هاندلير_بوست": "dataproc_jupyter_plugin.handlers.LogHandler.post",
    "باي_موجة_ثالثة_هاندليرس_سيتوب_هاندليرس": "dataproc_jupyter_plugin.handlers.setup_handlers",
    "باي_موجة_ثالثة_هاندليرس_سيتينجس_هاندلير": "dataproc_jupyter_plugin.handlers.SettingsHandler",
    "باي_موجة_ثالثة_هاندليرس_سيتينجس_هاندلير_جلب": "dataproc_jupyter_plugin.handlers.SettingsHandler.get",
    "باي_موجة_ثالثة_هاندليرس_كريدينتيالس_هاندلير": "dataproc_jupyter_plugin.handlers.CredentialsHandler",
    "باي_موجة_ثالثة_هاندليرس_كريدينتيالس_هاندلير_جلب": "dataproc_jupyter_plugin.handlers.CredentialsHandler.get",
    "باي_موجة_ثالثة_هاندليرس_كونفيجور_جاتيوي_كلينت_ورل": "dataproc_jupyter_plugin.handlers.configure_gateway_client_url",
    "باي_موجة_ثالثة_هاندليرس_لوجين_هاندلير": "dataproc_jupyter_plugin.handlers.LoginHandler",
    "باي_موجة_ثالثة_هاندليرس_لوجين_هاندلير_بوست": "dataproc_jupyter_plugin.handlers.LoginHandler.post",
    "باي_موجة_ثالثة_هاندليرس_ورل_هاندلير": "dataproc_jupyter_plugin.handlers.UrlHandler",
    "باي_موجة_ثالثة_هاندليرس_ورل_هاندلير_جلب": "dataproc_jupyter_plugin.handlers.UrlHandler.get",
    "باي_موجة_ثالثة_ورلس_جكب_سيرفيك_ورل": "dataproc_jupyter_plugin.urls.gcp_service_url",
    "باي_موجة_ثالثة_ورلس_طبّق": "dataproc_jupyter_plugin.urls.map",
}

DATAPROC_JUPYTER_PLUGIN_CONSTS = {
    "باي_موجة_ثالثة_MIN_جاتيوي_RETRY_MAX": "dataproc_jupyter_plugin.MIN_GATEWAY_RETRY_MAX",
    "باي_موجة_ثالثة_MIN_جاتيوي_RETRY_ينتيرفال": "dataproc_jupyter_plugin.MIN_GATEWAY_RETRY_INTERVAL",
    "باي_موجة_ثالثة_MIN_جاتيوي_ريكويست_مهلة": "dataproc_jupyter_plugin.MIN_GATEWAY_REQUEST_TIMEOUT",
    "باي_موجة_ثالثة_MIN_جاتيوي_كونيكت_مهلة": "dataproc_jupyter_plugin.MIN_GATEWAY_CONNECT_TIMEOUT",
    "باي_موجة_ثالثة_ورلس_بيجكويري_سيرفيك_NAME": "dataproc_jupyter_plugin.urls.BIGQUERY_SERVICE_NAME",
    "باي_موجة_ثالثة_ورلس_داتابروك_سيرفيك_NAME": "dataproc_jupyter_plugin.urls.DATAPROC_SERVICE_NAME",
    "باي_موجة_ثالثة_ورلس_داتابليكس_سيرفيك_NAME": "dataproc_jupyter_plugin.urls.DATAPLEX_SERVICE_NAME",
    "باي_موجة_ثالثة_ورلس_ستوراج_سيرفيك_NAME": "dataproc_jupyter_plugin.urls.STORAGE_SERVICE_NAME",
    "باي_موجة_ثالثة_ورلس_ستوراج_سيرفيك_افتراضي_URL": "dataproc_jupyter_plugin.urls.STORAGE_SERVICE_DEFAULT_URL",
    "باي_موجة_ثالثة_ورلس_كلاودريساورسيماناجير_سيرفيك_NAME": "dataproc_jupyter_plugin.urls.CLOUDRESOURCEMANAGER_SERVICE_NAME",
    "باي_موجة_ثالثة_ورلس_كلاودكمس_سيرفيك_NAME": "dataproc_jupyter_plugin.urls.CLOUDKMS_SERVICE_NAME",
    "باي_موجة_ثالثة_ورلس_كومبوت_سيرفيك_NAME": "dataproc_jupyter_plugin.urls.COMPUTE_SERVICE_NAME",
    "باي_موجة_ثالثة_ورلس_كومبوت_سيرفيك_افتراضي_URL": "dataproc_jupyter_plugin.urls.COMPUTE_SERVICE_DEFAULT_URL",
    "باي_موجة_ثالثة_ورلس_ميتاستور_سيرفيك_NAME": "dataproc_jupyter_plugin.urls.METASTORE_SERVICE_NAME",
}

IMPORT_MODULES = ['dataproc_jupyter_plugin', 'dataproc_jupyter_plugin.credentials', 'dataproc_jupyter_plugin.handlers', 'dataproc_jupyter_plugin.urls']
IMPORT_CHECK = r"(?<![\w.])(?:dataproc_jupyter_plugin)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DATAPROC_JUPYTER_PLUGIN_HELP = [
    "# dataproc_jupyter_plugin - مكتبة dataproc_jupyter_plugin للغة APL",
]

_DATAPROC_JUPYTER_PLUGIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dataproc_jupyter_plugin_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DATAPROC_JUPYTER_PLUGIN_CONSTS:
        return DATAPROC_JUPYTER_PLUGIN_CONSTS[word]
    if word in DATAPROC_JUPYTER_PLUGIN_FUNCS:
        return DATAPROC_JUPYTER_PLUGIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DATAPROC_JUPYTER_PLUGIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DATAPROC_JUPYTER_PLUGIN_TOKEN.sub(_dataproc_jupyter_plugin_replace, text)
