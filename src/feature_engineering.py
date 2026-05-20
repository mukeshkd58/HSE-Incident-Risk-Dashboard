"""
Feature engineering for HSE incident analytics.

The engineered features are transparent and derived only from the uploaded dataset.
"""

from __future__ import annotations

import re
import pandas as pd


NAICS_SECTOR_MAP = {
    "11": "Agriculture, Forestry, Fishing and Hunting",
    "21": "Mining, Quarrying, Oil and Gas Extraction",
    "22": "Utilities",
    "23": "Construction",
    "31": "Manufacturing",
    "32": "Manufacturing",
    "33": "Manufacturing",
    "42": "Wholesale Trade",
    "44": "Retail Trade",
    "45": "Retail Trade",
    "48": "Transportation and Warehousing",
    "49": "Transportation and Warehousing",
    "51": "Information",
    "52": "Finance and Insurance",
    "53": "Real Estate and Rental and Leasing",
    "54": "Professional, Scientific, and Technical Services",
    "55": "Management of Companies and Enterprises",
    "56": "Administrative and Support and Waste Management",
    "61": "Educational Services",
    "62": "Health Care and Social Assistance",
    "71": "Arts, Entertainment, and Recreation",
    "72": "Accommodation and Food Services",
    "81": "Other Services",
    "92": "Public Administration",
}


def hazard_category_from_text(text: str) -> str:
    """Classify narrative/event/source text into a practical HSE hazard category."""
    t = str(text).lower()

    if any(k in t for k in [
        "amputat", "caught", "pinch", "crush", "machine", "press", "conveyor",
        "saw", "blade", "equipment", "unguarded", "entangled"
    ]):
        return "Machinery / caught-in / crushing"

    if any(k in t for k in [
        "fall", "fell", "ladder", "roof", "scaffold", "slip", "trip",
        "stair", "platform", "same level", "lower level"
    ]):
        return "Falls / slips / trips"

    if any(k in t for k in [
        "heat", "burn", "fire", "explosion", "electric", "shock", "arc flash",
        "chemical", "acid", "vapors", "gas", "thermal"
    ]):
        return "Thermal / chemical / electrical"

    if any(k in t for k in [
        "forklift", "truck", "vehicle", "struck", "hit by", "pallet jack",
        "loader", "traffic"
    ]):
        return "Vehicle / struck-by"

    if any(k in t for k in [
        "lift", "overexert", "strain", "sprain", "back", "repetitive",
        "ergonomic"
    ]):
        return "Ergonomic / overexertion"

    if any(k in t for k in [
        "violence", "assault", "inmate", "patient", "dog", "bite", "animal"
    ]):
        return "People / animal / violence"

    return "Other / uncategorized"


def add_hse_features(df: pd.DataFrame) -> pd.DataFrame:
    """Add date, outcome, industry, hazard, and transparent risk-scoring features."""
    out = df.copy()

    # Date features.
    if "event_date" in out.columns:
        out["year"] = out["event_date"].dt.year
        out["month"] = out["event_date"].dt.month
        out["quarter"] = out["event_date"].dt.quarter
        out["month_name"] = out["event_date"].dt.month_name()

    # Outcome counts.
    for col in ["hospitalized", "amputation", "loss_of_eye"]:
        if col not in out.columns:
            out[col] = 0
        out[col] = pd.to_numeric(out[col], errors="coerce").fillna(0)

    # Transparent target definition for this portfolio project.
    # Critical outcome = amputation, loss of eye, or 2+ hospitalizations in one event.
    out["critical_outcome"] = (
        (out["amputation"] > 0) | (out["loss_of_eye"] > 0) | (out["hospitalized"] >= 2)
    ).astype(int)

    out["outcome_type"] = "Hospitalization only"
    out.loc[out["amputation"] > 0, "outcome_type"] = "Amputation"
    out.loc[out["loss_of_eye"] > 0, "outcome_type"] = "Loss of eye"
    out.loc[
        (out["amputation"] > 0) & (out["hospitalized"] > 0),
        "outcome_type"
    ] = "Hospitalization + amputation"
    out.loc[
        (out["loss_of_eye"] > 0) & (out["hospitalized"] > 0),
        "outcome_type"
    ] = "Hospitalization + loss of eye"

    # NAICS sector and industry group.
    if "primary_naics" in out.columns:
        out["naics_sector"] = (
            out["primary_naics"].astype(str).str.extract(r"^(\d{2})")[0].fillna("Unknown")
        )
    else:
        out["naics_sector"] = "Unknown"

    out["industry_group"] = out["naics_sector"].map(NAICS_SECTOR_MAP).fillna("Unknown")

    # Hazard category from narrative + event/source fields.
    text_parts = []
    for col in ["final_narrative", "eventtitle", "sourcetitle", "secondary_source_title"]:
        if col in out.columns:
            text_parts.append(out[col].fillna("").astype(str))
    if text_parts:
        combined = text_parts[0]
        for part in text_parts[1:]:
            combined = combined + " " + part
        out["hazard_category"] = combined.apply(hazard_category_from_text)
    else:
        out["hazard_category"] = "Other / uncategorized"

    # Rule-based risk scoring.
    out = add_risk_score(out)

    return out


def add_risk_score(df: pd.DataFrame) -> pd.DataFrame:
    """Create a transparent HSE risk score from available fields."""
    out = df.copy()

    base = 0

    # Outcome severity points. This is retrospective incident risk scoring.
    out["severity_points"] = 0
    out.loc[out["hospitalized"] >= 1, "severity_points"] += 2
    out.loc[out["hospitalized"] >= 2, "severity_points"] += 2
    out.loc[out["amputation"] >= 1, "severity_points"] += 4
    out.loc[out["loss_of_eye"] >= 1, "severity_points"] += 5

    # Hazard points based on category.
    hazard_points = {
        "Machinery / caught-in / crushing": 4,
        "Falls / slips / trips": 3,
        "Thermal / chemical / electrical": 3,
        "Vehicle / struck-by": 3,
        "People / animal / violence": 2,
        "Ergonomic / overexertion": 2,
        "Other / uncategorized": 1,
    }
    out["hazard_points"] = out["hazard_category"].map(hazard_points).fillna(1)

    # Industry exposure points based on observed critical rates in this dataset.
    high_risk_industries = {
        "Manufacturing",
        "Mining, Quarrying, Oil and Gas Extraction",
        "Agriculture, Forestry, Fishing and Hunting",
        "Wholesale Trade",
    }
    out["industry_points"] = out["industry_group"].isin(high_risk_industries).astype(int) * 2

    out["risk_score"] = out["severity_points"] + out["hazard_points"] + out["industry_points"]

    def label(score: float) -> str:
        if score >= 10:
            return "Critical Risk"
        if score >= 7:
            return "High Risk"
        if score >= 4:
            return "Medium Risk"
        return "Low Risk"

    out["risk_level"] = out["risk_score"].apply(label)
    return out
