---
title: Lab Training Readiness Advisor
emoji: 🧪
colorFrom: green
colorTo: blue
sdk: streamlit
sdk_version: 1.44.1
python_version: "3.11"
app_file: app.py
pinned: false
---

# 🧪 مستشار جاهزية التدريب المعملي | Lab Training Readiness Advisor

أداة لـ **قسم التحاليل الطبية**: بتاخد **المعدل (GPA) ونسبة الحضور ودرجة التدريب الإكلينيكي** وتقدّر جاهزية الطالب قبل النزول للتدريب في المعمل: **جاهز / جاهز بشروط / محتاج دعم**، وتوريه **إيه اللي ناقصه** وخطة تحضير معملية، وفيها صفحة للمنسق الأكاديمي لترتيب دفعة طلبة حسب أولوية الدعم.

> ⚠️ مشروع تعليمي. **تعريف الجاهزية وضعه الفريق**، والموديل متدرب على **بيانات محاكاة** مبنية على عينة مرجعية صغيرة (20 طالب). النتيجة إرشاد مش قرار أكاديمي.

## ✅ الموقع جاهز: الموديل موجود جوه فولدر `model/`
مش محتاج تدرّب حاجة عشان تشغّله. التدريب (اختياري) لو عايز تعيد توليد الموديل بنفسك.

## 📁 محتويات المشروع

| الملف | وظيفته |
|---|---|
| `app.py` | الموقع (Streamlit): صفحة تقييم طالب + صفحة المنسق + عن المشروع |
| `readiness_rules.py` | **تعريف الجاهزية** (الأوزان والحدود). القسم يعدّل من هنا بس |
| `config.py` | اسمك وروابطك + حدود الخانات |
| `advice_info.py` | نصايح التحضير المعملية (مكتوبة يدويًا) |
| `translations.py` | كل نصوص الموقع عربي/إنجليزي |
| `model_utils.py` | تحميل الموديل والتنبؤ |
| `model/` | `readiness_model.joblib` + `model_meta.json` |
| `data/reference_students.xlsx` | الداتا الأصلية (20 طالب) |
| `data/simulated_lab_students.csv` | داتا المحاكاة (للمقارنة فقط) |
| `training/train_model_colab.ipynb` | نوتبوك التدريب (Google Colab) |
| `training/project_report_ar.html` | **تقرير عربي جاهز** (افتحه واطبعه PDF) |
| `PROJECT_GUIDE.md` | **دليل فهم المشروع وأسئلة الدكتور** |

## 🚀 التشغيل

### على جهازك
```bash
pip install -r requirements.txt
streamlit run app.py
```
(Python 3.10 أو 3.11 أو 3.12)

### الرفع على Hugging Face Spaces (مجاني)
1. حساب على https://huggingface.co ← **New ← Space**.
2. اكتب اسم، **SDK: Streamlit**، **Hardware: CPU basic (Free)**، **Public** ← **Create Space**.
3. **Files ← Add file ← Upload files**، واسحب **كل محتويات** فولدر المشروع (بما فيه `model` و`data` و`.streamlit`) ← **Commit changes**.
4. استنى لحد ما الحالة **Running**.

> الاستضافة المجانية بتنام لو محدش استخدمها فترة، وبتصحى لما حد يفتحها.

### الرفع على GitHub + Streamlit Community Cloud
ارفع المجلد كله على مستودع GitHub، وبعدين من https://share.streamlit.io اختار المستودع وملف `app.py`.

## 🔁 إعادة التدريب (اختياري)
1. ادخل https://colab.research.google.com ← **File ← Upload notebook** ← `training/train_model_colab.ipynb`.
2. **Runtime ← Run all**، وارفع `health_sciences_students.xlsx` لما يطلب (مش محتاج GPU).
3. لو الخلية الأولى قالت "اعمل Restart session": **Runtime ← Restart session** ثم **Run all**.
4. هينزل `readiness_results.zip`: حط `readiness_model.joblib` و`model_meta.json` في `model/` و`simulated_lab_students.csv` في `data/`.

## ✏️ تعديل التعريف أو الاسم
- **أوزان وحدود الجاهزية:** `readiness_rules.py` (بعد التعديل اعمل إعادة تدريب علشان الموديل يتوافق مع التعريف الجديد، والقاعدة نفسها بتشتغل فورًا).
- **الاسم والروابط:** `config.py`.

## 🧠 صفحة المنسق: شكل الملف
أعمدة مطلوبة: `GPA` و`Attendance` (أو `Attendance_Rate`) و`Clinical` (أو `Clinical_Training_Score`). اختياري: `ID` أو `Student_ID`، و`Department` (الموقع بيفلتر طلبة التحاليل تلقائيًا). في الصفحة زرار لتنزيل قالب جاهز. أي عمود اسم بيتتجاهل.

## 🛠️ مشاكل شائعة

| المشكلة | الحل |
|---|---|
| "ملف الموديل غير موجود" | تأكد إن `readiness_model.joblib` و`model_meta.json` جوه `model/` |
| "حصلت مشكلة أثناء تحميل الموديل" | اختلاف إصدار scikit-learn. وحّد `requirements.txt` مع `sklearn_version` في `model_meta.json` |
| رفع ملف الدفعة بيقول أعمدة ناقصة | سمّي الأعمدة زي القالب |

---
**تم بواسطة | Built by:** أحمد عبدالجيد (Ahmed Abd-Algayed)
