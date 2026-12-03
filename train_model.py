import json
import os
import joblib
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error
from preprocessing import HousePreprocessor

DATA_PATH = os.path.join(os.path.dirname(__file__), "train.csv")
BUNDLE_PATH = os.path.join(os.path.dirname(__file__), "model_bundle.joblib")

def build_schema(df):
    X = df.drop(columns=["SalePrice", "Id", "Utilities"], errors="ignore")
    schema = {}
    for col in X.columns:
        if pd.api.types.is_numeric_dtype(X[col]):
            values = X[col].dropna()
            median = float(values.median()) if len(values) else 0.0
            low = float(values.min()) if len(values) else 0.0
            high = float(values.max()) if len(values) else 1.0
            if low == high:
                high = low + 1.0
            schema[col] = {
                "kind": "numeric", "default": median, "min": low, "max": high,
                "integer": bool(pd.api.types.is_integer_dtype(X[col]))
            }
        else:
            vals = X[col].dropna().astype(str)
            mode = vals.mode()
            options = sorted(vals.unique().tolist())
            schema[col] = {
                "kind": "categorical",
                "default": str(mode.iloc[0]) if len(mode) else (options[0] if options else "Unknown"),
                "options": options or ["Unknown"]
            }
    return schema

def train():
    df = pd.read_csv(DATA_PATH)
    X = df.drop(columns=["SalePrice"])
    y = np.log1p(df["SalePrice"].astype(float))

    X_train, X_valid, y_train, y_valid = train_test_split(
        X, y, test_size=0.20, random_state=42
    )
    validation_model = Pipeline([
        ("preprocessing", HousePreprocessor()),
        ("regressor", LinearRegression())
    ])
    validation_model.fit(X_train, y_train)
    pred_log = validation_model.predict(X_valid)
    pred_price = np.expm1(pred_log)
    actual_price = np.expm1(y_valid)

    metrics = {
        "validation_r2": float(r2_score(actual_price, pred_price)),
        "validation_mae": float(mean_absolute_error(actual_price, pred_price)),
        "validation_rmse": float(np.sqrt(mean_squared_error(actual_price, pred_price))),
        "validation_rows": int(len(X_valid)),
        "training_rows": int(len(X_train)),
        "model": "Linear Regression",
        "target_transform": "log1p(SalePrice)",
        "split": "80% train / 20% validation; random_state=42"
    }

    final_model = Pipeline([
        ("preprocessing", HousePreprocessor()),
        ("regressor", LinearRegression())
    ])
    final_model.fit(X, y)

    bundle = {
        "model": final_model,
        "schema": build_schema(df),
        "metrics": metrics,
        "target_name": "SalePrice"
    }
    joblib.dump(bundle, BUNDLE_PATH)
    with open(os.path.join(os.path.dirname(__file__), "validation_metrics.json"), "w", encoding="utf-8") as f:
        json.dump(metrics, f, indent=2)
    return metrics

if __name__ == "__main__":
    print(json.dumps(train(), indent=2))
