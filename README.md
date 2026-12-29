Last updated: 2026-12-22

# مكتبة dataproc_jupyter_plugin للغة APL

مكتبة dataproc_jupyter_plugin للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dataproc_jupyter_plugin`.

## التثبيت

```
عمار مكتبة تحميل dataproc_jupyter_plugin
```

أو من داخل مشروعك:

```apl
استورد dataproc_jupyter_plugin
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dataproc_jupyter_plugin`، فلازم تكون متسطبة:

```
pip install dataproc-jupyter-plugin
```

## الكلمات اللي بتضيفها

**36 عنصراً عربياً** (الدوال: 22، الثوابت: 14).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `باي_موجة_ثالثة_كريدينتيالس_جلب_مخزّن` | `dataproc_jupyter_plugin.credentials.get_cached` | دالة |
| `باي_موجة_ثالثة_هاندليرس_إعداد_هاندلير` | `dataproc_jupyter_plugin.handlers.ConfigHandler` | دالة |
| `باي_موجة_ثالثة_هاندليرس_إعداد_هاندلير_بوست` | `dataproc_jupyter_plugin.handlers.ConfigHandler.post` | دالة |
| `باي_موجة_ثالثة_هاندليرس_بيج_لاك_كاتالوجس_هاندلير` | `dataproc_jupyter_plugin.handlers.BigLakeCatalogsHandler` | دالة |
| `باي_موجة_ثالثة_هاندليرس_بيج_لاك_كاتالوجس_هاندلير_جلب` | `dataproc_jupyter_plugin.handlers.BigLakeCatalogsHandler.get` | دالة |
| `باي_موجة_ثالثة_هاندليرس_داتابروك_بلوجين_إعداد` | `dataproc_jupyter_plugin.handlers.DataprocPluginConfig` | دالة |
| `باي_موجة_ثالثة_هاندليرس_ريساورك_ماناجير_هاندلير` | `dataproc_jupyter_plugin.handlers.ResourceManagerHandler` | دالة |
| `باي_موجة_ثالثة_هاندليرس_ريساورك_ماناجير_هاندلير_بوست` | `dataproc_jupyter_plugin.handlers.ResourceManagerHandler.post` | دالة |
| `باي_موجة_ثالثة_هاندليرس_سجل_هاندلير` | `dataproc_jupyter_plugin.handlers.LogHandler` | دالة |
| `باي_موجة_ثالثة_هاندليرس_سجل_هاندلير_بوست` | `dataproc_jupyter_plugin.handlers.LogHandler.post` | دالة |
| `باي_موجة_ثالثة_هاندليرس_سيتوب_هاندليرس` | `dataproc_jupyter_plugin.handlers.setup_handlers` | دالة |
| `باي_موجة_ثالثة_هاندليرس_سيتينجس_هاندلير` | `dataproc_jupyter_plugin.handlers.SettingsHandler` | دالة |
| `باي_موجة_ثالثة_هاندليرس_سيتينجس_هاندلير_جلب` | `dataproc_jupyter_plugin.handlers.SettingsHandler.get` | دالة |
| `باي_موجة_ثالثة_هاندليرس_كريدينتيالس_هاندلير` | `dataproc_jupyter_plugin.handlers.CredentialsHandler` | دالة |
| `باي_موجة_ثالثة_هاندليرس_كريدينتيالس_هاندلير_جلب` | `dataproc_jupyter_plugin.handlers.CredentialsHandler.get` | دالة |
| `باي_موجة_ثالثة_هاندليرس_كونفيجور_جاتيوي_كلينت_ورل` | `dataproc_jupyter_plugin.handlers.configure_gateway_client_url` | دالة |
| `باي_موجة_ثالثة_هاندليرس_لوجين_هاندلير` | `dataproc_jupyter_plugin.handlers.LoginHandler` | دالة |
| `باي_موجة_ثالثة_هاندليرس_لوجين_هاندلير_بوست` | `dataproc_jupyter_plugin.handlers.LoginHandler.post` | دالة |
| `باي_موجة_ثالثة_هاندليرس_ورل_هاندلير` | `dataproc_jupyter_plugin.handlers.UrlHandler` | دالة |
| `باي_موجة_ثالثة_هاندليرس_ورل_هاندلير_جلب` | `dataproc_jupyter_plugin.handlers.UrlHandler.get` | دالة |
| `باي_موجة_ثالثة_ورلس_جكب_سيرفيك_ورل` | `dataproc_jupyter_plugin.urls.gcp_service_url` | دالة |
| `باي_موجة_ثالثة_ورلس_طبّق` | `dataproc_jupyter_plugin.urls.map` | دالة |
| `باي_موجة_ثالثة_MIN_جاتيوي_RETRY_MAX` | `dataproc_jupyter_plugin.MIN_GATEWAY_RETRY_MAX` | ثابت |
| `باي_موجة_ثالثة_MIN_جاتيوي_RETRY_ينتيرفال` | `dataproc_jupyter_plugin.MIN_GATEWAY_RETRY_INTERVAL` | ثابت |
| `باي_موجة_ثالثة_MIN_جاتيوي_ريكويست_مهلة` | `dataproc_jupyter_plugin.MIN_GATEWAY_REQUEST_TIMEOUT` | ثابت |
| `باي_موجة_ثالثة_MIN_جاتيوي_كونيكت_مهلة` | `dataproc_jupyter_plugin.MIN_GATEWAY_CONNECT_TIMEOUT` | ثابت |
| `باي_موجة_ثالثة_ورلس_بيجكويري_سيرفيك_NAME` | `dataproc_jupyter_plugin.urls.BIGQUERY_SERVICE_NAME` | ثابت |
| `باي_موجة_ثالثة_ورلس_داتابروك_سيرفيك_NAME` | `dataproc_jupyter_plugin.urls.DATAPROC_SERVICE_NAME` | ثابت |
| `باي_موجة_ثالثة_ورلس_داتابليكس_سيرفيك_NAME` | `dataproc_jupyter_plugin.urls.DATAPLEX_SERVICE_NAME` | ثابت |
| `باي_موجة_ثالثة_ورلس_ستوراج_سيرفيك_NAME` | `dataproc_jupyter_plugin.urls.STORAGE_SERVICE_NAME` | ثابت |
| `باي_موجة_ثالثة_ورلس_ستوراج_سيرفيك_افتراضي_URL` | `dataproc_jupyter_plugin.urls.STORAGE_SERVICE_DEFAULT_URL` | ثابت |
| `باي_موجة_ثالثة_ورلس_كلاودريساورسيماناجير_سيرفيك_NAME` | `dataproc_jupyter_plugin.urls.CLOUDRESOURCEMANAGER_SERVICE_NAME` | ثابت |
| `باي_موجة_ثالثة_ورلس_كلاودكمس_سيرفيك_NAME` | `dataproc_jupyter_plugin.urls.CLOUDKMS_SERVICE_NAME` | ثابت |
| `باي_موجة_ثالثة_ورلس_كومبوت_سيرفيك_NAME` | `dataproc_jupyter_plugin.urls.COMPUTE_SERVICE_NAME` | ثابت |
| `باي_موجة_ثالثة_ورلس_كومبوت_سيرفيك_افتراضي_URL` | `dataproc_jupyter_plugin.urls.COMPUTE_SERVICE_DEFAULT_URL` | ثابت |
| `باي_موجة_ثالثة_ورلس_ميتاستور_سيرفيك_NAME` | `dataproc_jupyter_plugin.urls.METASTORE_SERVICE_NAME` | ثابت |
