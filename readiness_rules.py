"""تعريف الجاهزية للتدريب المعملي (القاعدة الشفافة).

⚠️ ده تعريف احنا حطيناه (مش حقيقة مسجلة في الداتا). القسم يقدر يعدّل الأرقام هنا بس،
والموقع والنوتبوك بيقروا منه.
"""

# أوزان مؤشر الجاهزية (المجموع = 1)
WEIGHTS = {"clinical": 0.40, "attendance": 0.30, "gpa": 0.30}

# شروط مستوى "جاهز" (لازم كلها تتحقق)
READY = {"index": 82.0, "attendance": 85.0, "clinical": 80.0, "gpa": 2.5}
# أي شرط من دول بيتكسر = "محتاج دعم" (شروط حاسمة)
SUPPORT = {"index": 70.0, "attendance": 75.0, "clinical": 65.0}

LEVELS = ["ready", "conditional", "needs_support"]


def readiness_index(gpa: float, attendance: float, clinical: float) -> float:
    """مؤشر من 100 = تدريب إكلينيكي 40% + حضور 30% + GPA (من 4 ومحوّل لنسبة) 30%."""
    return (WEIGHTS["clinical"] * clinical
            + WEIGHTS["attendance"] * attendance
            + WEIGHTS["gpa"] * (gpa / 4.0 * 100.0))


def classify(gpa: float, attendance: float, clinical: float) -> str:
    idx = readiness_index(gpa, attendance, clinical)
    if idx < SUPPORT["index"] or attendance < SUPPORT["attendance"] or clinical < SUPPORT["clinical"]:
        return "needs_support"
    if (idx >= READY["index"] and attendance >= READY["attendance"]
            and clinical >= READY["clinical"] and gpa >= READY["gpa"]):
        return "ready"
    return "conditional"


def ready_checks(gpa, attendance, clinical):
    """شروط مستوى 'جاهز': قائمة (المفتاح، القيمة، الهدف، تحقق؟)."""
    idx = readiness_index(gpa, attendance, clinical)
    vals = {"index": idx, "attendance": attendance, "clinical": clinical, "gpa": gpa}
    return [{"key": k, "value": vals[k], "target": READY[k], "passed": vals[k] >= READY[k]}
            for k in ("index", "attendance", "clinical", "gpa")]


def support_triggers(gpa, attendance, clinical):
    """الشروط الحاسمة اللي اتكسرت (لو فاضية يبقى مفيش سبب لـ 'محتاج دعم')."""
    idx = readiness_index(gpa, attendance, clinical)
    vals = {"index": idx, "attendance": attendance, "clinical": clinical}
    return [{"key": k, "value": vals[k], "limit": SUPPORT[k]} for k in SUPPORT if vals[k] < SUPPORT[k]]


def gaps(gpa, attendance, clinical):
    """كام ناقص لكل شرط جاهزية لسه ما اتحققش."""
    return [{"key": c["key"], "missing": c["target"] - c["value"], "target": c["target"]}
            for c in ready_checks(gpa, attendance, clinical) if not c["passed"]]
