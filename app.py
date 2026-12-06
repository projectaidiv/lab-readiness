"""الموقع الرئيسي — شغّله بالأمر:  streamlit run app.py"""
import re
from html import escape

import pandas as pd
import streamlit as st

import readiness_rules as RR
from advice_info import AREAS, LEVELS as LEVEL_INFO, YEAR_NOTE
from config import (AUTHOR_NAME_AR, AUTHOR_NAME_EN, FEATURE_INFO, FEATURE_ORDER, LINKS,
                    LOW_CONFIDENCE_THRESHOLD, YEARS)
from model_utils import (load_cohort, load_model_and_meta, model_files_exist, percentile, predict,
                         predict_many, sklearn_mismatch)
from translations import TEXTS

st.set_page_config(page_title="Lab Readiness Advisor", page_icon="🧪", layout="wide")

# ---------------- اللغة والتنقل ----------------
lang_choice = st.sidebar.radio("🌐 اللغة / Language", ["العربية", "English"], horizontal=True)
lang = "ar" if lang_choice == "العربية" else "en"
t = TEXTS[lang]

page = st.sidebar.radio(t["nav"], ["home", "batch", "about"], format_func=lambda k: t["nav_" + k], key="page")
st.sidebar.info(t["disclaimer"])
author = AUTHOR_NAME_AR if lang == "ar" else AUTHOR_NAME_EN
st.sidebar.caption(f"{t['built_by']}: {author}")
st.sidebar.markdown(" · ".join(f"[{k}]({v})" for k, v in LINKS.items()))

# ---------------- الشكل (CSS) ----------------
CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&display=swap');
html, body, .stApp, .stMarkdown, button, label, p, li, h1, h2, h3, h4, input, td, th {
    font-family: 'IBM Plex Sans Arabic', 'Segoe UI', Tahoma, sans-serif;
}
__RTL__
#MainMenu, footer { visibility: hidden; }
.block-container { max-width: 1060px; padding-top: 2rem; padding-bottom: 3rem; }
h2, h3 { color: #143A3A; font-weight: 600; }

.hero { background: #143A3A; color: #fff; border-radius: 14px; padding: 1.8rem 2rem; margin-bottom: 1.2rem;
        display: flex; gap: 1.2rem; align-items: center; }
.hero svg { flex: 0 0 auto; }
.hero h1 { color: #fff; font-size: 1.9rem; font-weight: 700; line-height: 1.35; margin: 0 0 .35rem; padding: 0; }
.hero p { color: #C7DEDE; margin: 0; line-height: 1.8; max-width: 52rem; }
.simbar { background: #FFF6E5; border: 1px solid #F0D8A8; border-radius: 10px; padding: .6rem 1rem; margin-bottom: 1.2rem;
          font-size: .92rem; line-height: 1.8; }

.panel { background: #fff; border: 1px solid #D3E1E1; border-radius: 12px; padding: 1.2rem 1.4rem; margin-bottom: 1.2rem; }
.hint { color: #547575; font-size: .92rem; margin: -.2rem 0 .9rem; }
.pname-cap { color: #547575; font-size: .82rem; margin-top: -.55rem; margin-bottom: .6rem; }

.res { display: flex; gap: 1.5rem; align-items: center; flex-wrap: wrap; border-inline-start: 6px solid #0F6E6E; }
.res.ready { border-inline-start-color: #1E6B4D; }
.res.conditional { border-inline-start-color: #C58A00; }
.res.needs_support { border-inline-start-color: #A4262C; }
.res .lbl { color: #547575; font-size: .9rem; }
.res .name { font-size: 1.7rem; font-weight: 700; color: #143A3A; line-height: 1.5; }
.res .conf { margin-inline-start: auto; text-align: center; min-width: 140px; }
.res .conf .num { font-size: 2.4rem; font-weight: 700; color: #0F6E6E; line-height: 1.1; direction: ltr; }
.res .conf .out { color: #547575; font-size: .8rem; }

.tablewrap { overflow-x: auto; }
table.lab { width: 100%; border-collapse: collapse; font-size: .95rem; }
table.lab th { text-align: center; color: #547575; font-weight: 500; border-bottom: 2px solid #143A3A; padding: .5rem .6rem; white-space: nowrap; }
table.lab td { border-bottom: 1px solid #E1EBEB; padding: .6rem .6rem; vertical-align: middle; }
table.lab .num { direction: ltr; text-align: center; white-space: nowrap; font-variant-numeric: tabular-nums; }
table.lab th:first-child { text-align: start; }
.badge { display: inline-block; padding: .1rem .65rem; border-radius: 999px; font-size: .85rem; font-weight: 600; }
.badge.ok { background: #E3F2EC; color: #1E6B4D; }
.badge.bad { background: #F8E3E4; color: #8E1F25; }
.refnote { color: #547575; font-size: .85rem; margin-top: .7rem; }

.prow { display: flex; align-items: center; gap: .8rem; margin: .55rem 0; }
.pname { flex: 0 0 38%; font-size: .95rem; }
.pbar { flex: 1; height: 10px; background: #E1EBEB; border-radius: 5px; overflow: hidden; direction: ltr; }
.pfill { height: 100%; background: #9BB8B8; border-radius: 5px; }
.pfill.top { background: #0F6E6E; }
.pval { flex: 0 0 9rem; text-align: end; color: #143A3A; font-size: .9rem; }

.info h4 { margin: 1rem 0 .3rem; color: #143A3A; font-size: 1rem; font-weight: 600; }
.info p { margin: 0; line-height: 1.9; }
.info ul { margin: 0; padding-inline-start: 1.3rem; line-height: 1.9; }
.note { background: #FFF6E5; border: 1px solid #F0D8A8; border-radius: 10px; padding: .8rem 1rem; margin-top: 1rem; line-height: 1.9; }
.gap { background: #FFF6E5; border: 1px solid #F0D8A8; border-radius: 10px; padding: .6rem 1rem; margin: .4rem 0; }
.good { background: #E3F2EC; border: 1px solid #B9DFCD; border-radius: 10px; padding: .6rem 1rem; color: #1E6B4D; }

@media (max-width: 640px) {
  .hero { flex-direction: column; align-items: flex-start; padding: 1.3rem; }
  .hero h1 { font-size: 1.45rem; }
  .res .conf { margin-inline-start: 0; }
  .pname { flex-basis: 45%; }
  .pval { flex-basis: 6rem; }
}
</style>
"""
RTL_CSS = """
.block-container, [data-testid="stSidebarUserContent"] { direction: rtl; text-align: right; }
""" if lang == "ar" else ""
st.markdown(CSS.replace("__RTL__", RTL_CSS), unsafe_allow_html=True)

FLASK_SVG = (
    '<svg width="54" height="54" viewBox="0 0 64 64" aria-hidden="true">'
    '<path d="M26 6h12M28 6v18L12 52a5 5 0 0 0 4.4 7.4h31.2A5 5 0 0 0 52 52L36 24V6" '
    'fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>'
    '<path d="M18 44h28l6.2 10.4a2 2 0 0 1-1.7 3H13.5a2 2 0 0 1-1.7-3z" fill="#2FB5B5"/>'
    "</svg>"
)


# ---------------- دوال مساعدة ----------------
def level_name(level):
    return LEVEL_INFO[level][lang]["name"]


def vfmt(key, v):
    return f"{v:.2f}" if key == "gpa" else f"{v:.1f}"


def crit_name(key):
    return t["c_" + key]


def input_key(f):
    return f"in_{f}"


def vals_tuple(v):
    return v["GPA"], v["Attendance"], v["Clinical"]


def suspicious(v):
    """لو القياسات (بعد تحويلها لنسبة من 100) متباعدة جدًا غالبًا فيه غلطة كتابة."""
    norm = [v["GPA"] / 4.0 * 100.0, v["Attendance"], v["Clinical"]]
    return max(norm) - min(norm) > 40


def clear_all():
    for f in FEATURE_ORDER:
        st.session_state[input_key(f)] = None
    st.session_state.pop("result", None)


def load_example(cls, meta):
    for f, val in meta["examples"][cls].items():
        st.session_state[input_key(f)] = float(val)
    st.session_state.pop("result", None)


def bullets(items):
    return "<ul>" + "".join(f"<li>{escape(i)}</li>" for i in items) + "</ul>"


def weak_areas(v):
    gpa, att, clin = vals_tuple(v)
    areas = []
    if att < RR.READY["attendance"]:
        areas.append("attendance")
    if clin < RR.READY["clinical"]:
        areas.append("clinical")
    if gpa < RR.READY["gpa"]:
        areas.append("gpa")
    if not areas and RR.classify(gpa, att, clin) != "ready":
        lowest = min({"gpa": gpa / 4.0 * 100.0, "attendance": att, "clinical": clin}.items(), key=lambda kv: kv[1])[0]
        areas.append(lowest)
    return areas


# ---------------- عرض النتيجة ----------------
def render_result(res, meta, cohort):
    v, probs, top, conf, level, idx = res["values"], res["probs"], res["top"], res["conf"], res["level"], res["index"]
    gpa, att, clin = vals_tuple(v)
    info = LEVEL_INFO[level][lang]

    # تنبيهات
    if suspicious(v):
        st.warning(t["suspicious_warn"])
    outside = [f for f in FEATURE_ORDER if not (meta["ranges"][f][0] <= v[f] <= meta["ranges"][f][1])]
    if outside:
        st.warning(t["range_warn"].format(names=", ".join(outside)))
    if top != level or conf < LOW_CONFIDENCE_THRESHOLD:
        st.warning(t["border_warn"])

    st.subheader(t["result_title"])
    st.markdown(
        f'<div class="panel res {level}"><div><div class="lbl">{t["level_label"]}</div>'
        f'<div class="name">{escape(info["name"])}</div></div>'
        f'<div class="conf"><div class="lbl">{t["index_label"]}</div><div class="num">{idx:.1f}</div>'
        f'<div class="out">{t["index_out"]}</div></div></div>',
        unsafe_allow_html=True,
    )
    st.write(info["summary"])
    if res.get("year") in YEAR_NOTE:
        st.caption(YEAR_NOTE[res["year"]][lang])

    # شروط "جاهز"
    rows = ""
    for c in RR.ready_checks(gpa, att, clin):
        ok = c["passed"]
        rows += (f'<tr><td><b>{escape(crit_name(c["key"]))}</b></td>'
                 f'<td class="num"><b>{vfmt(c["key"], c["value"])}</b></td>'
                 f'<td class="num">≥ {vfmt(c["key"], c["target"])}</td>'
                 f'<td><span class="badge {"ok" if ok else "bad"}">{t["pass"] if ok else t["fail"]}</span></td></tr>')
    head = "".join(f"<th>{t[k]}</th>" for k in ("col_criterion", "col_value", "col_required", "col_status"))
    st.markdown(f"**{t['criteria_title']}**")
    st.markdown(
        f'<div class="panel"><div class="tablewrap"><table class="lab"><thead><tr>{head}</tr></thead>'
        f'<tbody>{rows}</tbody></table></div><div class="refnote">{t["criteria_hint"]}</div></div>',
        unsafe_allow_html=True,
    )

    # أسباب "محتاج دعم"
    trig = RR.support_triggers(gpa, att, clin)
    if trig:
        st.markdown(f"**{t['triggers_title']}**")
        lines = "".join(
            f'<div class="gap">{escape(t["trigger_line"].format(name=crit_name(x["key"]), value=vfmt(x["key"], x["value"]), limit=vfmt(x["key"], x["limit"])))}</div>'
            for x in trig)
        st.markdown(lines, unsafe_allow_html=True)

    # إيه اللي ناقصني
    st.markdown(f"**{t['gap_title']}**")
    gp = RR.gaps(gpa, att, clin)
    if gp:
        lines = "".join(
            f'<div class="gap">{escape(t["gap_line"].format(name=crit_name(g["key"]), missing=vfmt(g["key"], g["missing"]), target=vfmt(g["key"], g["target"])))}</div>'
            for g in gp)
        st.markdown(lines, unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="good">{t["gap_none"]}</div>', unsafe_allow_html=True)

    # رأي الموديل
    prow = ""
    for c, p in sorted(probs.items(), key=lambda kv: -kv[1]):
        cls = "pfill top" if c == top else "pfill"
        prow += (f'<div class="prow"><div class="pname">{escape(level_name(c))}</div>'
                 f'<div class="pbar"><div class="{cls}" style="width:{p * 100:.1f}%"></div></div>'
                 f'<div class="pval" style="direction:ltr">{p * 100:.1f}%</div></div>')
    st.markdown(f"**{t['model_title']}**")
    st.markdown(f'<div class="panel">{prow}<div class="refnote">{t["model_hint"]}</div></div>', unsafe_allow_html=True)

    # مقارنة بالمجموعة
    if cohort is not None:
        brow = ""
        for f in FEATURE_ORDER:
            p = percentile(cohort, f, v[f])
            if p is None:
                continue
            brow += (f'<div class="prow"><div class="pname">{escape(FEATURE_INFO[f][lang])}</div>'
                     f'<div class="pbar"><div class="pfill top" style="width:{p:.1f}%"></div></div>'
                     f'<div class="pval">{escape(t["bench_line"].format(p=f"{p:.0f}"))}</div></div>')
        st.markdown(f"**{t['bench_title']}**")
        st.markdown(f'<div class="panel">{brow}<div class="refnote">{t["bench_note"]}</div></div>', unsafe_allow_html=True)

    # لو حصل كده
    with st.expander(t["whatif_title"]):
        st.caption(t["whatif_hint"])
        rid = res["id"]
        w_gpa = st.slider(FEATURE_INFO["GPA"][lang], 0.0, 4.0, float(round(gpa, 2)), 0.05, key=f"wi_gpa_{rid}")
        w_att = st.slider(FEATURE_INFO["Attendance"][lang], 0.0, 100.0, float(att), 1.0, key=f"wi_att_{rid}")
        w_clin = st.slider(FEATURE_INFO["Clinical"][lang], 0.0, 100.0, float(clin), 1.0, key=f"wi_clin_{rid}")
        new_level = RR.classify(w_gpa, w_att, w_clin)
        new_idx = RR.readiness_index(w_gpa, w_att, w_clin)
        delta = new_idx - idx
        st.markdown(
            f'<div class="panel res {new_level}" style="margin-top:.6rem"><div class="name" style="font-size:1.3rem">'
            f'{escape(t["whatif_result"].format(level=level_name(new_level), idx=f"{new_idx:.1f}"))} '
            f'<span class="lbl">{escape(t["whatif_delta"].format(delta=f"{delta:+.1f}"))}</span></div></div>',
            unsafe_allow_html=True)

    # خطة التحضير
    st.subheader(t["advice_title"])
    body = f'<h4>{escape(info["name"])}</h4>{bullets(info["plan"])}'
    areas = weak_areas(v)
    if areas:
        body += f'<h4>{t["advice_areas"]}</h4>'
        for a in areas:
            ad = AREAS[a][lang]
            body += f'<p><b>{escape(ad["title"])}</b></p>{bullets(ad["items"])}'
    else:
        body += f'<div class="note">{t["advice_none"]}</div>'
    st.markdown(f'<div class="panel info">{body}</div>', unsafe_allow_html=True)
    st.warning(t["disclaimer"])


# ---------------- صفحة التقييم ----------------
def hero():
    st.markdown(
        f'<div class="hero">{FLASK_SVG}<div><h1>{t["app_title"]}</h1><p>{t["app_subtitle"]}</p></div></div>'
        f'<div class="simbar">⚠️ {t["sim_banner"]}</div>',
        unsafe_allow_html=True,
    )


def load_or_stop():
    """يرجع (model, meta) أو None لو في مشكلة (مع عرض الرسالة)."""
    if not model_files_exist():
        st.error(t["model_missing"])
        return None
    try:
        model, meta = load_model_and_meta()
    except Exception as e:  # noqa: BLE001
        st.error(f"{t['model_error']}\n\n`{type(e).__name__}: {e}`")
        return None
    if list(meta["features"]) != list(FEATURE_ORDER):
        st.error("model_meta.json features do not match config.FEATURE_ORDER")
        return None
    mm = sklearn_mismatch(meta)
    if mm:
        st.warning(t["version_warn"].format(trained=mm[0], installed=mm[1]))
    return model, meta


def home_page():
    hero()
    loaded = load_or_stop()
    if not loaded:
        return
    _, meta = loaded
    cohort = load_cohort()

    st.subheader(t["inputs_title"])
    st.markdown(f'<div class="hint">{t["inputs_hint"]}</div>', unsafe_allow_html=True)

    cols = st.columns(4)
    with cols[0]:
        year = st.selectbox(t["year_label"], YEARS, index=None, placeholder=t["year_ph"],
                            format_func=lambda k: t[k], key="year")
    values = {}
    for col, f in zip(cols[1:], FEATURE_ORDER):
        fi = FEATURE_INFO[f]
        with col:
            values[f] = st.number_input(
                f"{fi[lang]} ({fi['unit']})",
                min_value=float(fi["hard"][0]), max_value=float(fi["hard"][1]),
                value=None, step=float(fi["step"]), format=f"%.{fi['dec']}f",
                key=input_key(f), placeholder=fi["ph"],
            )

    st.markdown(f"**{t['examples_title']}**")
    classes = [c for c in RR.LEVELS if c in meta["examples"]]
    bcols = st.columns(len(classes) + 1)
    for col, c in zip(bcols, classes):
        col.button(t["example_btn"].format(name=level_name(c)), key=f"ex_{c}", on_click=load_example,
                   args=(c, meta), use_container_width=True)
    bcols[-1].button(t["clear_btn"], key="clear", on_click=clear_all, use_container_width=True)

    if st.button(t["analyze_btn"], type="primary", use_container_width=True):
        missing = [FEATURE_INFO[f][lang] for f in FEATURE_ORDER if values[f] is None]
        if missing:
            st.error(t["fill_all"].format(names=", ".join(missing)))
            st.session_state.pop("result", None)
        else:
            with st.spinner(t["analyzing"]):
                top, conf, probs = predict(values)
            rid = st.session_state.get("rid", 0) + 1
            st.session_state["rid"] = rid
            vals = {f: float(values[f]) for f in FEATURE_ORDER}
            st.session_state["result"] = {
                "id": rid, "values": vals, "year": year, "top": top, "conf": conf, "probs": probs,
                "level": RR.classify(*vals_tuple(vals)), "index": RR.readiness_index(*vals_tuple(vals)),
            }

    res = st.session_state.get("result")
    if res:
        render_result(res, meta, cohort)


# ---------------- صفحة المنسق: ترتيب دفعة ----------------
def _norm(s):
    return re.sub(r"[^a-z]", "", str(s).lower())


ALIASES = {
    "ID": {"id", "studentid", "code", "studentcode"},
    "GPA": {"gpa"},
    "Attendance": {"attendance", "attendancerate"},
    "Clinical": {"clinical", "clinicaltrainingscore", "clinicalscore"},
    "Department": {"department", "dept"},
}


def _rename_columns(df):
    mapping = {}
    for c in df.columns:
        n = _norm(c)
        for target, names in ALIASES.items():
            if n in names and target not in mapping.values():
                mapping[c] = target
                break
    return df.rename(columns=mapping)


def _reason(level, v):
    if level == "needs_support":
        keys = [x["key"] for x in RR.support_triggers(*vals_tuple(v))]
    elif level == "conditional":
        keys = [g["key"] for g in RR.gaps(*vals_tuple(v))]
    else:
        return t["reason_ok"]
    return " + ".join(crit_name(k) for k in keys)


def batch_page():
    hero()
    loaded = load_or_stop()
    if not loaded:
        return
    st.subheader(t["batch_title"])
    st.write(t["batch_intro"])
    st.caption(t["batch_cols"])
    st.info(t["batch_privacy"])

    tmpl = pd.DataFrame({"ID": ["S001", "S002", "S003"], "GPA": [3.4, 2.8, 1.9],
                         "Attendance": [92, 80, 62], "Clinical": [88, 76, 68]})
    st.download_button(t["batch_template"], tmpl.to_csv(index=False).encode("utf-8-sig"),
                       file_name="students_template.csv", mime="text/csv")

    up = st.file_uploader(t["batch_upload"], type=["csv", "xlsx"])
    if not up:
        return
    try:
        raw = pd.read_csv(up, encoding="utf-8-sig") if up.name.lower().endswith(".csv") else pd.read_excel(up, sheet_name=0)
    except Exception:  # noqa: BLE001
        st.error(t["batch_read_error"])
        return

    df = _rename_columns(raw)
    missing = [c for c in FEATURE_ORDER if c not in df.columns]
    if missing:
        st.error(t["batch_missing_cols"].format(names=", ".join(missing)))
        return

    if "Department" in df.columns:
        only_lab = st.checkbox(t["batch_only_lab"], value=True)
        if only_lab:
            dept = df["Department"].astype(str).str.lower()
            mask = dept.str.contains("laborator") | dept.str.contains("تحاليل")
            if mask.any():
                df = df[mask]
            else:
                st.info(t["batch_no_lab"])

    if "ID" not in df.columns:
        df["ID"] = [f"#{i + 1}" for i in range(len(df))]
    df = df[["ID"] + FEATURE_ORDER].copy()
    for f in FEATURE_ORDER:
        df[f] = pd.to_numeric(df[f], errors="coerce")
    ok = df[FEATURE_ORDER].notna().all(axis=1)
    for f in FEATURE_ORDER:
        lo, hi = FEATURE_INFO[f]["hard"]
        ok &= df[f].between(lo, hi)
    n_bad = int((~ok).sum())
    if n_bad:
        st.warning(t["batch_invalid"].format(n=n_bad))
    df = df[ok].reset_index(drop=True)
    if df.empty:
        st.error(t["batch_empty"])
        return

    labels, confs = predict_many(df)
    out = []
    for i, r in df.iterrows():
        v = {f: float(r[f]) for f in FEATURE_ORDER}
        lvl = RR.classify(*vals_tuple(v))
        out.append({"level": lvl, "index": RR.readiness_index(*vals_tuple(v)), "model": labels[i],
                    "flag": labels[i] != lvl or confs[i] < LOW_CONFIDENCE_THRESHOLD, "reason": _reason(lvl, v)})
    res = pd.concat([df, pd.DataFrame(out)], axis=1)
    order = {"needs_support": 0, "conditional": 1, "ready": 2}
    res["_o"] = res["level"].map(order)
    res = res.sort_values(["_o", "index"]).reset_index(drop=True)
    res.insert(0, "priority", range(1, len(res) + 1))

    st.markdown(f"**{t['batch_summary']}**")
    mc = st.columns(4)
    mc[0].metric(t["batch_total"], len(res))
    for col, lv in zip(mc[1:], ["needs_support", "conditional", "ready"]):
        col.metric(level_name(lv), int((res["level"] == lv).sum()))

    show = pd.DataFrame({
        t["col_priority"]: res["priority"],
        t["col_id"]: res["ID"].astype(str),
        FEATURE_INFO["GPA"][lang]: res["GPA"],
        FEATURE_INFO["Attendance"][lang]: res["Attendance"],
        FEATURE_INFO["Clinical"][lang]: res["Clinical"],
        t["col_index"]: res["index"].round(1),
        t["col_level"]: res["level"].map(level_name),
        t["col_model"]: res["model"].map(level_name),
        t["col_flag"]: res["flag"].map(lambda b: t["flag_border"] if b else ""),
        t["col_reason"]: res["reason"],
    })
    st.markdown(f"**{t['batch_table']}**")
    st.dataframe(show, use_container_width=True, hide_index=True)
    st.download_button(t["batch_download"], show.to_csv(index=False).encode("utf-8-sig"),
                       file_name="readiness_ranking.csv", mime="text/csv")
    st.warning(t["disclaimer"])


# ---------------- صفحة عن المشروع ----------------
def about_page():
    st.title(t["about_title"])
    st.write(t["about_intro"])
    st.subheader(t["about_def_title"])
    st.markdown("\n".join(f"- {i}" for i in t["about_def"]))
    st.subheader(t["about_how_title"])
    st.markdown("\n".join(f"{i}. {s}" for i, s in enumerate(t["about_how"], 1)))
    st.subheader(t["about_data_title"])
    st.write(t["about_data"])
    st.subheader(t["about_model_title"])
    st.write(t["about_model"])
    if model_files_exist():
        try:
            _, meta = load_model_and_meta()
            mc = st.columns(4)
            mc[0].metric(t["metric_agree"], f"{meta['test_accuracy'] * 100:.1f}%")
            mc[1].metric(t["metric_cv"], f"{meta['cv_mean'] * 100:.1f}%")
            mc[2].metric(t["metric_border"], f"{meta['borderline_accuracy'] * 100:.0f}%")
            mc[3].metric(t["metric_ref"], f"{meta['reference_agreement'] * 100:.0f}%")
        except Exception:  # noqa: BLE001
            pass
    st.subheader(t["about_limits_title"])
    st.markdown("\n".join(f"- {i}" for i in t["about_limits"]))
    st.warning(t["disclaimer"])


if page == "home":
    home_page()
elif page == "batch":
    batch_page()
else:
    about_page()
