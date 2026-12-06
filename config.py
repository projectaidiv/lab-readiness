# ------------------------------------------------------------
# ملف الإعدادات: غيّر الاسم والروابط من هنا فقط
# (أوزان وحدود الجاهزية في ملف readiness_rules.py)
# ------------------------------------------------------------

AUTHOR_NAME_AR = "أحمد عبدالجيد"
AUTHOR_NAME_EN = "Ahmed Abd-Algayed"

LINKS = {
    "Facebook": "https://www.facebook.com/ahmmedhmaid",
    "Instagram": "https://www.instagram.com/ahmed_hmaid_1/",
    "GitHub": "https://github.com/ABOALi614",
}

# أقل ثقة للموديل نعتبرها "مقبولة" (من 0 إلى 1)
LOW_CONFIDENCE_THRESHOLD = 0.60

# ترتيب القياسات (لازم يطابق FEATURES في نوتبوك التدريب)
FEATURE_ORDER = ["GPA", "Attendance", "Clinical"]

# unit = الوحدة | dec = عدد الأرقام العشرية | step = خطوة الزيادة | hard = أوسع مدى مقبول
FEATURE_INFO = {
    "GPA": {"ar": "المعدل التراكمي (GPA)", "en": "Cumulative GPA", "unit": "/ 4", "dec": 2, "step": 0.01,
            "hard": (0.0, 4.0), "ph": "0 – 4"},
    "Attendance": {"ar": "نسبة الحضور", "en": "Attendance rate", "unit": "%", "dec": 1, "step": 0.5,
                   "hard": (0.0, 100.0), "ph": "0 – 100"},
    "Clinical": {"ar": "درجة التدريب الإكلينيكي", "en": "Clinical training score", "unit": "/ 100", "dec": 1, "step": 0.5,
                 "hard": (0.0, 100.0), "ph": "0 – 100"},
}

YEARS = ["y1", "y2", "y3", "y4"]
