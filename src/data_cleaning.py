"""
Data cleaning utilities for the AI-Powered HSE Incident Analytics & Risk Prediction Dashboard.

This project uses only the uploaded HSE incident dataset as the main data source.
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Union

import pandas as pd
import numpy as np


def clean_column_names(df: pd.DataFrame) -> pd.DataFrame:
    """Convert raw column names into snake_case names."""
    cleaned = df.copy()
    cleaned.columns = [
        re.sub(r"_+", "_", re.sub(r"[^0-9a-zA-Z]+", "_", c.strip().lower())).strip("_")
        for c in cleaned.columns
    ]
    return cleaned


def load_hse_data(file: Union[str, Path, object]) -> pd.DataFrame:
    """Load CSV or Excel data."""
    if isinstance(file, (str, Path)):
        suffix = Path(file).suffix.lower()
        if suffix in [".xlsx", ".xls"]:
            df = pd.read_excel(file)
        else:
            df = pd.read_csv(file, low_memory=False)
    else:
        # Streamlit UploadedFile support
        name = getattr(file, "name", "").lower()
        if name.endswith((".xlsx", ".xls")):
            df = pd.read_excel(file)
        else:
            df = pd.read_csv(file, low_memory=False)
    return clean_column_names(df)


def clean_hse_data(df: pd.DataFrame) -> pd.DataFrame:
    """Basic cleaning without changing the meaning of the original dataset."""
    out = df.copy()

    # Strip text columns and replace blank strings with missing values.
    for col in out.select_dtypes(include="object").columns:
        out[col] = out[col].astype(str).str.strip()
        out[col] = out[col].replace({"": np.nan, "nan": np.nan, "None": np.nan, "NaN": np.nan})

    # Parse dates.
    if "eventdate" in out.columns:
        out["event_date"] = pd.to_datetime(out["eventdate"], errors="coerce")

    # Numeric fields.
    for col in ["hospitalized", "amputation", "loss_of_eye", "inspection", "latitude", "longitude", "zip"]:
        if col in out.columns:
            out[col] = pd.to_numeric(out[col], errors="coerce")

    # Remove exact duplicate rows only.
    out = out.drop_duplicates().reset_index(drop=True)

    return out


def missing_value_summary(df: pd.DataFrame) -> pd.DataFrame:
    """Return missing-value summary sorted by highest missing percentage."""
    return (
        pd.DataFrame(
            {
                "column": df.columns,
                "missing_count": df.isna().sum().values,
                "missing_percent": (df.isna().mean() * 100).round(3).values,
                "dtype": df.dtypes.astype(str).values,
                "unique_values": df.nunique(dropna=True).values,
            }
        )
        .sort_values("missing_percent", ascending=False)
        .reset_index(drop=True)
    )
