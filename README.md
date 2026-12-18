# ChromaMind | كروما مايند

**Lüscher Color Intelligence** · by Hesham Ibrahim · HR Mastermind

سيستم لاختبار Lüscher للألوان: بتسجّل فيه اختيارات المختبر، أو تبعتله لينك يعمل الاختبار لوحده، وبيطلعلك تقريرين: تقرير تبعته للشخص، وتقرير للأخصائي فيه الشعور وتوقع الأسباب وخطة جلسة كوتشينج ICF.

> المحتوى بيلخّص كتاب «اختبار لوشر التشخيصي للألوان» بأرقام الصفحات. خلّي الـ repo **Private** على GitHub.

---

## التشغيل (مرة واحدة)

محتاج Python 3.10 أو أحدث.

**1. ادخل فولدر المشروع**
```bash
cd chromamind-python
```

**2. نزّل المكتبات**
```bash
pip install -r requirements.txt
```

**3. شغّل السيستم**
```bash
python app.py
```

أول مرة هيطبعلك **كلمة سر الدخول**، احفظها.

**4. افتح المتصفح على**
```
http://127.0.0.1:5000
```

- لوحة الأخصائي: `http://127.0.0.1:5000`
- لينك الاختبار للناس: `http://127.0.0.1:5000/t`

لتغيير كلمة السر:
```bash
python manage.py set-password
```

لنسخة احتياطية من كل الاختبارات:
```bash
python manage.py backup
```

---

## الرفع على GitHub

```bash
git init
git add .
git commit -m "ChromaMind v1"
git branch -M main
git remote add origin https://github.com/USERNAME/chromamind.git
git push -u origin main
```

فولدر `data/` (الاختبارات وكلمة السر) **مش بيترفع**، ده متظبط في `.gitignore`.

## عشان الناس تفتح لينك الاختبار من برّه

على جهازك، اللينك شغال ليك بس. عشان تبعته لحد، لازم السيستم يبقى على سيرفر أونلاين، زي Render أو Railway أو PythonAnywhere:

- **Start command:** `gunicorn app:app` (ضيف `gunicorn` لـ requirements.txt)
- **Environment variables:**
  - `CHROMAMIND_PASSWORD`: كلمة السر
  - `CHROMAMIND_HTTPS=1`
  - `CHROMAMIND_DATA`: مسار disk ثابت، عشان الاختبارات متتمسحش

---

## اللي في السيستم (مقارنة بالنسخة الأونلاين)

| الميزة | الحالة |
|---|---|
| لوحة متابعة: عدد الاختبارات والأشخاص، متوسط مؤشر الضغط، توزيعه، أكتر لون أول وآخر | ✓ |
| قايمة الاختبارات، بحث بالاسم، مسح بتأكيد، تكملة اختبار ما خلصش | ✓ |
| اختبار كامل (الرمادي، 8 ألوان مرتين، الأساسي، والخطوط الأربعة، واللون المكمل) | ✓ |
| اختبار مختصر (8 ألوان مرتين) | ✓ |
| إدخال بالضغط أو بالأرقام والشرطات | ✓ |
| بيانات المختبر في 3 مجموعات: الأساسي، ظروف الحالة، سبب الجلسة | ✓ |
| التحليل: الوظائف، مؤشر الضغط، الخطوط، المقارنة باختبارات نفس الشخص | ✓ |
| تقرير للشخص بصيغة المخاطَب، مذكر ومؤنث، من غير ألوان ولا أكواد | ✓ |
| تقرير الأخصائي: خلاصة، الشعور، توقع الأسباب، خطة جلسة ICF، الشخصية، التحليل الفني | ✓ |
| ملاحظات الأخصائي ورسالة للشخص | ✓ |
| تحميل التقرير (طباعة / PDF) ونسخ النص | ✓ |
| اختبار عن بُعد: تعليمات، بيانات، اختيار الألوان، والتقرير مش بيظهر للمختبر | ✓ |
| استلام كود CM1- من النسخة القديمة | ✓ |
| الهوية: اللوجو، الألوان، والإمضاء | ✓ |
| تصميم فاتح، وزرار للوضع الغامق | ✓ |

**زيادة في نسخة Python**
- دخول بكلمة سر.
- قاعدة بيانات SQLite على السيرفر.
- نتيجة الاختبار عن بُعد بتوصل لوحتك لوحدها، من غير كود.
- نسخة احتياطية واسترجاع.
- حماية من الإرسال الكتير.

---

## English

**ChromaMind** is a Lüscher colour-test system: the practitioner records choices, or sends a link for remote self-testing. It produces a shareable client profile and a practitioner report (feelings, hypothesised causes, an ICF coaching-session plan, and the full technical analysis).

**Run**
```bash
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000. The first run prints the login password. The public test page is at `/t`.

**Stack**
- Backend in Python (Flask), with login, SQLite storage, the public remote-test API, backup and export.
- The test screens and the reports run in the browser, in `chromamind/static/js`. The report engine is JavaScript, so the reports are identical to the web version.

**Structure**
```
app.py                  entry point
manage.py               set-password / backup / import
chromamind/
  __init__.py           app factory, security headers
  config.py             secret key + password (data/config.json)
  db.py                 SQLite storage
  routes.py             pages + API (/api/tests, /api/remote, /api/export)
  validate.py           input checks for owner and public data
  templates/            index.html, login.html
  static/js/            data, engine, voice (m/f), causes + coaching, reports, UI, remote test
  static/css/           style, report, theme
tests/test_app.py       pytest
data/                   runtime data (git-ignored)
```

**Tests**
```bash
pip install -r requirements-dev.txt
pytest -q
```

Content summarises the book «اختبار لوشر التشخيصي للألوان» with page references. Keep the repository **private**.
