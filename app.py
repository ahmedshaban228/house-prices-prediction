import os
import joblib
import numpy as np
import pandas as pd
import streamlit as st

from i18n import (
    DEFAULT_LANG, DEFAULT_USD_EGP, METRIC_TEXT_AR,
    t, field_label, option_label,
)

BASE_DIR = os.path.dirname(__file__)
BUNDLE = joblib.load(os.path.join(BASE_DIR, "model_bundle.joblib"))
MODEL = BUNDLE["model"]
SCHEMA = BUNDLE["schema"]
METRICS = BUNDLE["metrics"]

# ---------------------------------------------------------------- language state
if "lang" not in st.session_state:
    st.session_state["lang"] = DEFAULT_LANG


def toggle_language():
    st.session_state["lang"] = "ar" if st.session_state["lang"] == "en" else "en"


lang = st.session_state["lang"]
is_ar = lang == "ar"
T = lambda key, **kw: t(lang, key, **kw)

st.set_page_config(
    page_title=T("page_title"),
    page_icon="🏡",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
.main {background: #f7f8fc;}
.block-container {padding-top: 2rem; padding-bottom: 3rem; max-width: 1250px;}
.hero {
    padding: 1.6rem 1.8rem; border-radius: 18px;
    background: linear-gradient(115deg, #14213d, #274c77);
    color: white; margin-bottom: 1.4rem;
}
.hero h1 {color: white; margin-bottom: .3rem;}
.hero p {color: #e8eef7; margin-bottom: 0;}
.metric-card {
    background: white; border: 1px solid #e7eaf0; border-radius: 14px;
    padding: 1rem 1.2rem; min-height: 105px;
}
.price-card {
    background: #eaf5ef; border: 1px solid #c9e6d4; border-radius: 16px;
    padding: 1.4rem; color: #174b2c; height: 100%;
}
.price-card.egp {background: #fdf6e7; border-color: #f0dcae; color: #6b4a07;}
.small-muted {color: #687386; font-size: .9rem;}
</style>
""", unsafe_allow_html=True)

if is_ar:
    # Right-to-left layout for Arabic (numbers inside inputs stay left-to-right).
    st.markdown("""
    <style>
    .stApp, [data-testid="stSidebar"] {direction: rtl;}
    .stApp h1, .stApp h2, .stApp h3, .stApp p, .stApp label,
    .stApp li, .stApp summary, [data-testid="stCaptionContainer"],
    [data-testid="stMarkdownContainer"], [data-testid="stWidgetLabel"],
    [data-testid="stMetric"] {text-align: right;}
    input[type="number"] {direction: ltr; text-align: right;}
    </style>
    """, unsafe_allow_html=True)

# ---------------------------------------------------------------- sidebar
with st.sidebar:
    st.button(T("lang_button"), on_click=toggle_language, use_container_width=True, key="lang_btn")
    st.title(T("sidebar_title"))
    st.caption(T("sidebar_caption"))
    page = st.radio(
        T("navigate"), ["predict", "perf", "about"],
        format_func=lambda k: T(f"nav_{k}"), key="page"
    )
    st.divider()
    usd_egp = st.number_input(
        T("rate_label"), min_value=1.0, max_value=1000.0,
        value=float(DEFAULT_USD_EGP), step=0.25, format="%.2f",
        help=T("rate_help"), key="usd_egp"
    )
    st.divider()
    st.caption(T("model_caption"))
    st.caption(T("dataset_caption"))

# ---------------------------------------------------------------- pages
if page == "predict":
    st.markdown(f"""
    <div class="hero">
      <h1>{T("hero_predict_title")}</h1>
      <p>{T("hero_predict_sub")}</p>
    </div>
    """, unsafe_allow_html=True)
    st.info(T("info_form"))

    groups = {
        "g_property": ["MSSubClass","MSZoning","Neighborhood","BldgType","HouseStyle","OverallQual","OverallCond","Condition1","Condition2"],
        "g_lot": ["LotFrontage","LotArea","Street","Alley","LotShape","LandContour","Utilities","LotConfig","LandSlope"],
        "g_exterior": ["RoofStyle","RoofMatl","Exterior1st","Exterior2nd","MasVnrType","MasVnrArea","ExterQual","ExterCond","Foundation"],
        "g_basement": ["BsmtQual","BsmtCond","BsmtExposure","BsmtFinType1","BsmtFinSF1","BsmtFinType2","BsmtFinSF2","BsmtUnfSF","TotalBsmtSF","Heating","HeatingQC","CentralAir","Electrical"],
        "g_rooms": ["1stFlrSF","2ndFlrSF","LowQualFinSF","GrLivArea","BsmtFullBath","BsmtHalfBath","FullBath","HalfBath","BedroomAbvGr","KitchenAbvGr","KitchenQual","TotRmsAbvGrd","Functional","Fireplaces","FireplaceQu"],
        "g_garage": ["GarageType","GarageYrBlt","GarageFinish","GarageCars","GarageArea","GarageQual","GarageCond","PavedDrive","WoodDeckSF","OpenPorchSF","EnclosedPorch","3SsnPorch","ScreenPorch","PoolArea","PoolQC","Fence"],
        "g_sale": ["YearBuilt","YearRemodAdd","MoSold","YrSold","SaleType","SaleCondition","MiscFeature","MiscVal"],
    }
    # Include any columns not explicitly grouped.
    grouped = {c for cols in groups.values() for c in cols}
    leftovers = [c for c in SCHEMA if c not in grouped]
    groups["g_other"] = leftovers

    with st.form("prediction_form"):
        user_values = {}
        for group_key, cols in groups.items():
            cols = [c for c in cols if c in SCHEMA]
            if not cols:
                continue
            with st.expander(T(group_key), expanded=(group_key == "g_property")):
                c1, c2 = st.columns(2)
                for idx, col in enumerate(cols):
                    spec = SCHEMA[col]
                    container = c1 if idx % 2 == 0 else c2
                    label = field_label(lang, col)
                    with container:
                        if spec["kind"] == "categorical":
                            options = spec["options"]
                            default = spec["default"]
                            index = options.index(default) if default in options else 0
                            # The widget value stays the original code; only the display text is translated.
                            user_values[col] = st.selectbox(
                                label, options, index=index, key=f"field_{col}",
                                format_func=lambda v, c=col: option_label(lang, c, v)
                            )
                        else:
                            lo, hi, default = spec["min"], spec["max"], spec["default"]
                            default = min(max(default, lo), hi)
                            if spec["integer"]:
                                user_values[col] = st.number_input(
                                    label, min_value=int(lo), max_value=int(hi),
                                    value=int(round(default)), step=1, key=f"field_{col}"
                                )
                            else:
                                user_values[col] = st.number_input(
                                    label, min_value=float(lo), max_value=float(hi),
                                    value=float(default), step=0.1, format="%.2f", key=f"field_{col}"
                                )
        submitted = st.form_submit_button(T("submit"), type="primary", use_container_width=True)

    # Keep the last result so it survives a language / exchange-rate change (which reruns the script).
    if submitted:
        input_df = pd.DataFrame([user_values])
        raw = float(MODEL.predict(input_df)[0])
        st.session_state["last_usd"] = max(0.0, float(np.expm1(raw)))

    if "last_usd" in st.session_state:
        usd = st.session_state["last_usd"]
        egp = usd * usd_egp
        st.markdown(f"### {T('est_title')}")
        col_usd, col_egp = st.columns(2)
        col_usd.markdown(
            f'<div class="price-card"><div class="small-muted">{T("model_estimate")} — {T("usd_name")}</div>'
            f'<h1 style="color:#174b2c; margin:.2rem 0; direction:ltr;">${usd:,.0f}</h1>'
            f'<div>{T("usd_note")}</div></div>',
            unsafe_allow_html=True
        )
        col_egp.markdown(
            f'<div class="price-card egp"><div class="small-muted">{T("model_estimate")} — {T("egp_name")}</div>'
            f'<h1 style="color:#6b4a07; margin:.2rem 0;">{egp:,.0f} {T("egp_unit")}</h1>'
            f'<div>{T("rate_used", rate=usd_egp)}</div></div>',
            unsafe_allow_html=True
        )
        st.caption(T("disclaimer"))
        st.caption(T("egp_disclaimer"))

elif page == "perf":
    st.markdown(f'<div class="hero"><h1>{T("perf_title")}</h1><p>{T("perf_sub")}</p></div>', unsafe_allow_html=True)
    a, b, c = st.columns(3)
    a.metric(T("m_r2"), f'{METRICS["validation_r2"]:.4f}')
    b.metric(T("m_mae"), f'${METRICS["validation_mae"]:,.0f}')
    b.caption(T("perf_egp_caption", egp=METRICS["validation_mae"] * usd_egp, rate=usd_egp))
    c.metric(T("m_rmse"), f'${METRICS["validation_rmse"]:,.0f}')
    c.caption(T("perf_egp_caption", egp=METRICS["validation_rmse"] * usd_egp, rate=usd_egp))
    model_name = METRICS["model"]
    split = METRICS["split"]
    if is_ar:
        model_name = METRIC_TEXT_AR.get(model_name, model_name)
        split = METRIC_TEXT_AR.get(split, split)
    st.write(f'**{T("m_model")}:** {model_name}')
    st.write(f'**{T("m_split")}:** {split}')
    st.write(f'**{T("m_rows")}:** ' + T("m_rows_val", val=METRICS["validation_rows"], train=METRICS["training_rows"]))
    st.caption(T("perf_caption"))

else:
    st.markdown(f'<div class="hero"><h1>{T("about_title")}</h1><p>{T("about_sub")}</p></div>', unsafe_allow_html=True)
    st.markdown(T("about_md"))
    st.warning(T("about_warn"))
