import os
import joblib
import pandas as pd
import streamlit as st

BASE_DIR = os.path.dirname(__file__)
BUNDLE = joblib.load(os.path.join(BASE_DIR, "model_bundle.joblib"))
MODEL = BUNDLE["model"]
SCHEMA = BUNDLE["schema"]
METRICS = BUNDLE["metrics"]

st.set_page_config(
    page_title="House Price Predictor",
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
    padding: 1.4rem; color: #174b2c;
}
.small-muted {color: #687386; font-size: .9rem;}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.title("🏡 House Price AI")
    st.caption("Machine Learning • Regression")
    page = st.radio("Navigate", ["Price Prediction", "Model Performance", "About Project"])
    st.divider()
    st.caption("Model: Linear Regression")
    st.caption("Dataset: Ames Housing (train.csv)")

if page == "Price Prediction":
    st.markdown("""
    <div class="hero">
      <h1>House Price Prediction</h1>
      <p>Enter the property's details to estimate its sale price using a trained machine learning model.</p>
    </div>
    """, unsafe_allow_html=True)
    st.info("The form starts with typical values from the training dataset. Change the fields to match the property.")

    groups = {
        "Property & Location": ["MSSubClass","MSZoning","Neighborhood","BldgType","HouseStyle","OverallQual","OverallCond","Condition1","Condition2"],
        "Lot & Land": ["LotFrontage","LotArea","Street","Alley","LotShape","LandContour","Utilities","LotConfig","LandSlope"],
        "Exterior & Materials": ["RoofStyle","RoofMatl","Exterior1st","Exterior2nd","MasVnrType","MasVnrArea","ExterQual","ExterCond","Foundation"],
        "Basement": ["BsmtQual","BsmtCond","BsmtExposure","BsmtFinType1","BsmtFinSF1","BsmtFinType2","BsmtFinSF2","BsmtUnfSF","TotalBsmtSF","Heating","HeatingQC","CentralAir","Electrical"],
        "Rooms & Interior": ["1stFlrSF","2ndFlrSF","LowQualFinSF","GrLivArea","BsmtFullBath","BsmtHalfBath","FullBath","HalfBath","BedroomAbvGr","KitchenAbvGr","KitchenQual","TotRmsAbvGrd","Functional","Fireplaces","FireplaceQu"],
        "Garage & Outdoor": ["GarageType","GarageYrBlt","GarageFinish","GarageCars","GarageArea","GarageQual","GarageCond","PavedDrive","WoodDeckSF","OpenPorchSF","EnclosedPorch","3SsnPorch","ScreenPorch","PoolArea","PoolQC","Fence"],
        "Construction & Sale": ["YearBuilt","YearRemodAdd","MoSold","YrSold","SaleType","SaleCondition","MiscFeature","MiscVal"]
    }
    # Include any columns not explicitly grouped.
    grouped = {c for cols in groups.values() for c in cols}
    leftovers = [c for c in SCHEMA if c not in grouped]
    groups["Other Details"] = leftovers

    with st.form("prediction_form"):
        user_values = {}
        for group_name, cols in groups.items():
            cols = [c for c in cols if c in SCHEMA]
            if not cols:
                continue
            with st.expander(group_name, expanded=(group_name == "Property & Location")):
                c1, c2 = st.columns(2)
                for idx, col in enumerate(cols):
                    spec = SCHEMA[col]
                    container = c1 if idx % 2 == 0 else c2
                    label = col.replace("_", " ")
                    with container:
                        if spec["kind"] == "categorical":
                            options = spec["options"]
                            default = spec["default"]
                            index = options.index(default) if default in options else 0
                            user_values[col] = st.selectbox(label, options, index=index, key=f"field_{col}")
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
        submitted = st.form_submit_button("Predict House Price", type="primary", use_container_width=True)

    if submitted:
        input_df = pd.DataFrame([user_values])
        prediction = float(MODEL.predict(input_df)[0])
        prediction = max(0.0, float(__import__("numpy").expm1(prediction)))
        st.markdown("### Estimated Sale Price")
        st.markdown(
            f'<div class="price-card"><div class="small-muted">Model estimate</div>'
            f'<h1 style="color:#174b2c; margin:.2rem 0;">${prediction:,.0f}</h1>'
            f'<div>Estimated price in the dataset currency (USD)</div></div>',
            unsafe_allow_html=True
        )
        st.caption("This is a model-based estimate, not a formal property valuation. Actual prices depend on market conditions and property inspection.")

elif page == "Model Performance":
    st.markdown('<div class="hero"><h1>Model Performance</h1><p>Evaluation on a held-out validation set.</p></div>', unsafe_allow_html=True)
    a, b, c = st.columns(3)
    a.metric("Validation R²", f'{METRICS["validation_r2"]:.4f}')
    b.metric("MAE", f'${METRICS["validation_mae"]:,.0f}')
    c.metric("RMSE", f'${METRICS["validation_rmse"]:,.0f}')
    st.write(f'**Model:** {METRICS["model"]}')
    st.write(f'**Validation setup:** {METRICS["split"]}')
    st.write(f'**Rows:** {METRICS["validation_rows"]:,} validation / {METRICS["training_rows"]:,} training')
    st.caption("Metrics are calculated after converting predictions back from log-price to the original SalePrice scale.")

else:
    st.markdown('<div class="hero"><h1>About the Project</h1><p>Ames Housing sale-price estimation.</p></div>', unsafe_allow_html=True)
    st.markdown("""
    This application uses a **Linear Regression** model trained on the supplied `train.csv` dataset.

    **Preprocessing follows the submitted notebook's approach:**
    - Missing-value imputation using median, zero, most-frequent, and `None` strategies.
    - IQR-based outlier capping, with the same excluded columns listed in the notebook.
    - One-hot encoding for categorical features (`drop='first'`, unknown categories ignored).
    - Log transformation for strongly skewed continuous features.
    - Standard scaling for continuous numeric features.
    - `log1p` transformation of `SalePrice` during model training.

    **Important:** preprocessing parameters are learned from training rows only and reused consistently for new predictions. The validation score is calculated on a held-out split; the final deployed model is then refitted on the full training dataset.
    """)
    st.warning("The app uses the supplied training dataset. The estimate should be treated as an analytical prediction, not a guaranteed market price.")
