# Name: Ahmad Khan
# Roll Number: TRN-2026-003585
# Date: 2026-11-26

"""Train, compare, evaluate, and save leakage-aware regression pipelines."""
import json
import numpy as np
import pandas as pd
import joblib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.dummy import DummyRegressor
from sklearn.linear_model import Ridge
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import TimeSeriesSplit, cross_val_score
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from .features import RequestFeatureBuilder
from .config import MODEL_DIR, REPORT_DIR, FIGURE_DIR, MODEL_FILE

CAT = ["agency", "complaint_type", "descriptor", "borough", "incident_zip"]
NUM = ["latitude", "longitude", "created_year", "created_month",
       "created_dayofweek", "created_hour"]

def make_pipeline(model):
    """Build one preprocessing-plus-model pipeline."""
    categorical = Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore"))
    ])
    numeric = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler())
    ])
    preprocess = ColumnTransformer([
        ("categorical", categorical, CAT),
        ("numeric", numeric, NUM)
    ])
    return Pipeline([
        ("features", RequestFeatureBuilder()),
        ("preprocess", preprocess),
        ("model", model)
    ])

def train_models(df: pd.DataFrame) -> None:
    """Use chronological holdout and training-only time-series CV."""
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    FIGURE_DIR.mkdir(parents=True, exist_ok=True)

    data = df.sort_values("created_date").copy()
    X = data.drop(columns=["resolution_hours", "closed_date"])
    y = data["resolution_hours"].astype(float)

    # Last 20% of time-ordered records is held out; transformations fit on training only.
    split_at = int(len(data) * 0.8)
    X_train, X_test = X.iloc[:split_at], X.iloc[split_at:]
    y_train, y_test = y.iloc[:split_at], y.iloc[split_at:]
    if len(X_train) < 100 or len(X_test) < 20:
        raise ValueError("Not enough usable rows for the chronological train/test split.")

    candidates = {
        "Dummy median baseline": DummyRegressor(strategy="median"),
        "Ridge regression": Ridge(alpha=1.0),
        "Random forest": RandomForestRegressor(
            n_estimators=100, min_samples_leaf=3, random_state=42, n_jobs=-1
        ),
    }
    cv = TimeSeriesSplit(n_splits=3)
    rows, fitted = [], {}
    for name, estimator in candidates.items():
        pipe = make_pipeline(estimator)
        cv_scores = cross_val_score(
            pipe, X_train, y_train, cv=cv, scoring="neg_mean_absolute_error", n_jobs=None
        )
        pipe.fit(X_train, y_train)
        pred = pipe.predict(X_test)
        rows.append({
            "model": name,
            "cv_mae_mean_hours": float(-cv_scores.mean()),
            "test_mae_hours": float(mean_absolute_error(y_test, pred)),
            "test_rmse_hours": float(np.sqrt(mean_squared_error(y_test, pred))),
            "test_r2": float(r2_score(y_test, pred)),
        })
        fitted[name] = pipe

    results = pd.DataFrame(rows).sort_values("cv_mae_mean_hours")
    results.to_csv(REPORT_DIR / "model_comparison.csv", index=False)
    winner = str(results.iloc[0]["model"])
    best = fitted[winner]
    joblib.dump(best, MODEL_FILE)

    predictions = best.predict(X_test)
    errors = X_test[["unique_key", "created_date", "complaint_type", "borough"]].copy()
    errors["actual_resolution_hours"] = y_test.to_numpy()
    errors["predicted_resolution_hours"] = predictions
    errors["absolute_error_hours"] = np.abs(errors["actual_resolution_hours"] - predictions)
    errors.nlargest(100, "absolute_error_hours").to_csv(
        REPORT_DIR / "largest_prediction_errors.csv", index=False
    )

    plt.figure(figsize=(8, 6))
    plt.scatter(y_test, predictions, alpha=0.25)
    plt.title(f"Actual vs Predicted Resolution Time: {winner}")
    plt.xlabel("Actual resolution time (hours)")
    plt.ylabel("Predicted resolution time (hours)")
    plt.tight_layout()
    plt.savefig(FIGURE_DIR / "actual_vs_predicted.png", dpi=150)
    plt.close()

    metadata = {
        "selected_model": winner,
        "target": "resolution_hours",
        "split": "chronological: earliest 80% train, latest 20% test",
        "excluded_leakage_columns": ["closed_date", "resolution_hours"],
        "test_rows": int(len(X_test)),
        "training_rows": int(len(X_train)),
    }
    (REPORT_DIR / "model_metadata.json").write_text(
        json.dumps(metadata, indent=2), encoding="utf-8"
    )
