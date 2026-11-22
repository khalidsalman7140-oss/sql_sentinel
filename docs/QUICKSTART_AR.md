# SQL Sentinel — التشغيل في ثلاث خطوات

## الكمبيوتر: Windows أو Linux أو VS Code

1. ثبّت Python 3.12. في Windows ثبّت إصدار python.org مع Python Launcher (`py`). في Ubuntu 24.04: `sudo apt install -y python3 python3-venv unzip ca-certificates`.
2. فك `SQL_Sentinel.zip` وافتح `sql_sentinel` في VS Code أو Terminal. في Windows نفّذ `./run-local.cmd` (وفي PowerShell يمكن ` .\run-local.cmd`)، وفي Linux: `sh run-local.sh`. أول مرة تحتاج إنترنت لتثبيت الحزم. يمكن إضافة `--check` لاختبار الخدمات والموديل ثم الإغلاق.
3. افتح `http://127.0.0.1:8000`، المستخدم `operator` وكلمة المرور في الطرفية. موقع المختبر `http://127.0.0.1:8100/login` وله كلمة مرور منفصلة. اضغط Ctrl+C للإيقاف، وشغّل الأمر نفسه للاستئناف. لا تحذف `runtime/` أو `.env` للحفاظ على البيانات والمفاتيح. استعمل النسخة المحلية على loopback فقط. Python 3.12 إلزامي؛ المنافذ 8000/8100/9000 يجب أن تكون شاغرة. لم يتم تشغيل الملف CMD على Windows حقيقي في هذه المهمة.

## Render: خدمة واحدة

1. ارفع **محتويات** `Sentinel_Render.zip` إلى جذر مستودع خاص. افتح Render → New → Blueprint، واربط المستودع. راجع خطة starter والقرص الدائم `/var/data` قبل الموافقة.
2. اضبط `ADMIN_PASSWORD` (16 حرفاً على الأقل). الافتراضي `ADMIN_USER=operator`. اترك `COOKIE_SECURE=true`. `TELEGRAM_BOT_TOKEN` اختياري؛ أو اضبط `SETTINGS_ENCRYPTION_KEY` ثم أدخل رمز البوت في اللوحة. لا ترفع ملف `.env` إلى Git أو Render.
3. افتح الرابط HTTPS ثم `/health` للتحقق من قاعدة البيانات وإصدار النموذج. افتح اللوحة وجرّب **Security Analysis** بنص عادي. أمر البناء `pip install --no-cache-dir -r requirements.txt`، وأمر البدء `sh start.sh`، ومسار الصحة `/health`. المركز يشغّل ML وAPI واللوحة وSQLite وTelegram في عملية خدمة واحدة؛ يبقى وكيل المواقع على خوادمها. لم يُنشر هذا الإصدار في حساب خارجي.

## ربط موقع عبر Linux Agent

1. في اللوحة افتح **Sites → Register site**. أدخل اسم الموقع وعنوانه العام اختيارياً، وانسخ الرمز الذي يظهر مرة واحدة. فك حزمة الوكيل على سيرفر الموقع. من مجلدها شغّل `sudo sh deploy/install-agent.sh` ثم `sudoedit /etc/sql-sentinel/agent.env`.
2. ضع `CENTRAL_URL=https://YOUR-SERVICE.onrender.com`، و`AGENT_TOKEN` من اللوحة، و`UPSTREAM_URL=http://127.0.0.1:9000` فقط إذا كان تطبيقك الحقيقي على هذا المنفذ، و`PUBLIC_ORIGIN=https://YOUR-SITE` عند الحاجة. اضبط أسماء الحقول `INSPECT_FIELDS` ومسارات `SAFE_ENDPOINTS`. ثم `sudo systemctl enable --now sentinel-agent` و`sudo systemctl status sentinel-agent --no-pager`.
3. على بيئة اختبار، احفظ إعداد الخادم الحالي. أدخل مقطع `deploy/nginx-location.conf` أو `deploy/apache-vhost.conf` داخل المضيف العام المناسب؛ اجعل الأصل والوكيل على loopback. Nginx: `sudo nginx -t && sudo systemctl reload nginx`. Apache: فعّل `proxy proxy_http headers` ثم `sudo apache2ctl configtest && sudo systemctl reload apache2`. لا توجه الوكيل إلى FastCGI؛ اجعل PHP/WordPress خلف أصل HTTP داخلي إذا كان التنفيذ مباشراً. اختبر تسجيل دخول عادي وتأكد أن عداد Analyzed يرتفع. عند مشكلة أعد الإعداد القديم واختبره قبل reload. `sudo journalctl -u sentinel-agent -n 50 --no-pager` للتشخيص. مع CDN اضبط الثقة حسب المزود أولاً ولا تعتمد عناوين XFF عشوائية.

### إذا كان المركز على الكمبيوتر وليس Render

إذا كان الوكيل على الكمبيوتر نفسه استخدم المشغّل المحلي. لوكيل على خادم آخر استخدم رابط HTTPS موثوق، أو نفق SSH عكسياً مخوّلاً ومحصوراً في loopback. من الكمبيوتر المشغّل للمركز: `ssh -N -o ExitOnForwardFailure=yes -R 127.0.0.1:18000:127.0.0.1:8000 USER@YOUR_SERVER`، واترك الجلسة مفتوحة. في ملف الوكيل على ذلك الخادم: `CENTRAL_URL=http://127.0.0.1:18000` و`ALLOW_INSECURE_LOCAL=true`؛ الاتصال بين الجهازين داخل SSH. تحقق أن منفذ النفق ليس عاماً؛ يلزم سماح مسؤول الخادم بالـ remote forwarding. هذا الربط موثق ولم يُجرّب بين جهازين في هذه المهمة. لا تعرض المركز المحلي أو منافذ الأصل مباشرة للإنترنت.

## Telegram وصوت التنبيه

1. أنشئ بوتاً مخصصاً عبر BotFather وأرسل `/start` له من محادثة خاصة، أو أضفه إلى مجموعتك. اضبط الرمز في أسرار البيئة أو خزّنه من اللوحة إن كان مفتاح Fernet مضبوطاً. المشغل المحلي ينشئ المفتاح تلقائياً عند إنشاء `.env` للمرة الأولى. بعد تعديل البيئة أعد التشغيل.
2. في Telegram Integration حدّد المعرّفات الرقمية: موجب للمحادثة الخاصة، وسالب للمجموعة. فعّل الإرسال، وحدّد الأنواع ووقت التقرير UTC. ثم اضغط **Send live connection test** وتحقق من وصول الرسالة بنفسك. تقرير المحادثة `/today` أو «ماذا حدث اليوم؟» مسموح للحساب الخاص المعتمد فقط، لا للمجموعات. يمكن للمجموعات استقبال التنبيه. لا تشغّل webhook مع polling.
3. اضغط **Enable alert sound** مرة بعد فتح اللوحة؛ المتصفحات تتطلب تفاعلاً للسماح بالصوت. اللوحة المفتوحة تتلقى إشارة التحذير عبر SSE. سجل قناة Telegram يوضح الإعادة والفشل والقبول لدى المزود؛ القبول لا يثبت أن المستلم قرأ الرسالة.

## التحليل اليدوي

اختر الصيغة، الصق النص أو اختر ملف UTF‑8، ثم Analyze. حد النص 20,000 حرف و64 حقلاً. لا تُزار URLs ولا تُنفّذ الاستعلامات أو الأكواد أو الطلبات، ولا يُحفظ النص اليدوي. لا تضع أسراراً أو بيانات شخصية. النتيجة خاصة بكاشف SQL Injection لا فحص شامل لكل الثغرات. خصائص النموذج تفسيرات تقريبية؛ التصنيف مرتبط بالعتبة وليس إثباتاً لاختراق. الحقل المشبوه يظهر كموقع مع سمات محدودة، لا كنسخة كاملة من المدخل.
