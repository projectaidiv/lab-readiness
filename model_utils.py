"""تحميل الموديل والتنبؤ."""
import json
from pathlib import Path

import pandas as pd
import streamlit as st

BASE_DIR = Path(__file__).parent
MODEL_PATH = BASE_DIR / "model" / "readiness_model.joblib"
META_PATH = BASE_DIR / "model" / "model_meta.json"
SIM_PATH = BASE_DIR / "data" / "simulated_lab_students.csv"


def model_files_exist() -> bool:
    return MODEL_PATH.exists() and META_PATH.exists()


@st.cache_resource(show_spinner=False)
def load_model_and_meta():
    """يتحمل مرة واحدة بس ويفضل في الذاكرة."""
    import joblib  # استيراد متأخر عشان الصفحة تفتح أسرع

    model = joblib.load(MODEL_PATH)
    with open(META_PATH, encoding="utf-8") as f:
        meta = json.load(f)
    return model, meta


@st.cache_data(show_spinner=False)
def load_cohort():
    """داتا المحاكاة (للمقارنة بالمجموعة فقط). لو مش موجودة يرجع None."""
    if SIM_PATH.exists():
        return pd.read_csv(SIM_PATH)
    return None


def sklearn_mismatch(meta):
    import sklearn

    trained = meta.get("sklearn_version")
    if trained and trained != sklearn.__version__:
        return trained, sklearn.__version__
    return None


def predict(values: dict):
    """values: {GPA, Attendance, Clinical} -> (المستوى الأعلى، ثقته، قاموس كل الاحتمالات)."""
    model, meta = load_model_and_meta()
    feats = meta["features"]
    X = pd.DataFrame([[float(values[f]) for f in feats]], columns=feats)
    proba = model.predict_proba(X)[0]
    probs = {str(c): float(p) for c, p in zip(model.classes_, proba)}
    top = max(probs, key=probs.get)
    return top, probs[top], probs


def predict_many(df: pd.DataFrame):
    """df فيه أعمدة الموديل -> (قائمة المستويات، قائمة الثقة)."""
    model, meta = load_model_and_meta()
    X = df[meta["features"]].astype(float)
    proba = model.predict_proba(X)
    labels = [str(model.classes_[i]) for i in proba.argmax(axis=1)]
    return labels, proba.max(axis=1).tolist()


def percentile(cohort, feature, value):
    """النسبة المئوية من مجموعة المحاكاة اللي قيمتها أقل من قيمتك."""
    if cohort is None or feature not in cohort:
        return None
    return float((cohort[feature] < value).mean() * 100)
