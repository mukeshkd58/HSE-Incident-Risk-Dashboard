"""
Train the HSE critical-outcome classifier.

Target:
    critical_outcome = 1 when the incident includes amputation, loss of eye,
    or 2+ hospitalizations. Otherwise 0.

Important:
    This is not a claim that every future incident can be predicted perfectly.
    The model is a portfolio-level classifier based on historical incident patterns.
    It avoids using direct outcome leakage fields such as naturetitle and part_of_body_title.
"""

from __future__ import annotations

import json
from pathlib import Path

import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

import sys
PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.data_cleaning import clean_hse_data, load_hse_data
from src.feature_engineering import add_hse_features


FEATURES = [
    "state",
    "naics_sector",
    "month",
    "eventtitle",
    "sourcetitle",
    "secondary_source_title",
    "federalstate",
]

CAT_FEATURES = [
    "state",
    "naics_sector",
    "eventtitle",
    "sourcetitle",
    "secondary_source_title",
]

NUM_FEATURES = ["month", "federalstate"]


def train_model(data_path: str | Path, model_dir: str | Path = "models") -> tuple[Pipeline, dict]:
    model_dir = Path(model_dir)
    model_dir.mkdir(parents=True, exist_ok=True)

    df = load_hse_data(data_path)
    df = clean_hse_data(df)
    df = add_hse_features(df)

    missing_features = [c for c in FEATURES if c not in df.columns]
    if missing_features:
        raise ValueError(f"Missing model features: {missing_features}")

    X = df[FEATURES].copy()
    y = df["critical_outcome"].astype(int)

    x_train, x_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )

    preprocessor = ColumnTransformer(
        transformers=[
            (
                "categorical",
                Pipeline(
                    steps=[
                        ("imputer", SimpleImputer(strategy="constant", fill_value="Missing")),
                        ("onehot", OneHotEncoder(handle_unknown="ignore", min_frequency=10)),
                    ]
                ),
                CAT_FEATURES,
            ),
            (
                "numeric",
                Pipeline(
                    steps=[
                        ("imputer", SimpleImputer(strategy="median")),
                        ("scaler", StandardScaler()),
                    ]
                ),
                NUM_FEATURES,
            ),
        ]
    )

    model = Pipeline(
        steps=[
            ("preprocess", preprocessor),
            (
                "classifier",
                LogisticRegression(max_iter=1000, class_weight="balanced"),
            ),
        ]
    )

    model.fit(x_train, y_train)
    y_pred = model.predict(x_test)
    y_prob = model.predict_proba(x_test)[:, 1]

    metrics = {
        "target_definition": "critical_outcome = amputation OR loss_of_eye OR hospitalized >= 2",
        "features": FEATURES,
        "model": "LogisticRegression(class_weight='balanced')",
        "rows": int(len(df)),
        "positive_rate": float(y.mean()),
        "accuracy": float(accuracy_score(y_test, y_pred)),
        "precision": float(precision_score(y_test, y_pred)),
        "recall": float(recall_score(y_test, y_pred)),
        "f1": float(f1_score(y_test, y_pred)),
        "roc_auc": float(roc_auc_score(y_test, y_prob)),
        "confusion_matrix": confusion_matrix(y_test, y_pred).tolist(),
        "classification_report": classification_report(y_test, y_pred, output_dict=True),
    }

    joblib.dump(model, model_dir / "trained_model.pkl")
    with open(model_dir / "model_metrics.json", "w", encoding="utf-8") as f:
        json.dump(metrics, f, indent=2)

    return model, metrics


if __name__ == "__main__":
    train_model("data/January2015toAugust2025.csv", "models")
