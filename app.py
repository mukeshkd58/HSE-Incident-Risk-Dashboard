"""
AI-Powered HSE Incident Analytics & Risk Prediction Dashboard

Run:
    streamlit run app.py
"""

from __future__ import annotations

import json
from pathlib import Path

import joblib
import pandas as pd
import plotly.express as px
import streamlit as st

from src.data_cleaning import clean_hse_data, load_hse_data, missing_value_summary
from src.feature_engineering import add_hse_features
from src.risk_recommendations import recommend_controls


st.set_page_config(
    page_title="HSE Incident Analytics & Risk Prediction",
    page_icon="🦺",
    layout="wide",
)

PROJECT_ROOT = Path(__file__).resolve().parent
DEFAULT_DATA = PROJECT_ROOT / "data" / "sample_data.csv"
FULL_DATA = PROJECT_ROOT / "data" / "January2015toAugust2025.csv"
MODEL_PATH = PROJECT_ROOT / "models" / "trained_model.pkl"
METRICS_PATH = PROJECT_ROOT / "models" / "model_metrics.json"


@st.cache_data(show_spinner=False)
def load_default_data() -> pd.DataFrame:
    data_path = FULL_DATA if FULL_DATA.exists() else DEFAULT_DATA
    df = load_hse_data(data_path)
    df = clean_hse_data(df)
    df = add_hse_features(df)
    return df


@st.cache_resource(show_spinner=False)
def load_model():
    if MODEL_PATH.exists():
        return joblib.load(MODEL_PATH)
    return None


def apply_sidebar_filters(df: pd.DataFrame) -> pd.DataFrame:
    st.sidebar.header("Dashboard Filters")

    years = sorted([int(x) for x in df["year"].dropna().unique()]) if "year" in df.columns else []
    if years:
        selected_years = st.sidebar.multiselect("Year", years, default=years)
        df = df[df["year"].isin(selected_years)]

    states = sorted(df["state"].dropna().unique()) if "state" in df.columns else []
    selected_states = st.sidebar.multiselect("State", states, default=states)
    if selected_states:
        df = df[df["state"].isin(selected_states)]

    industries = sorted(df["industry_group"].dropna().unique()) if "industry_group" in df.columns else []
    selected_industries = st.sidebar.multiselect("Industry Group", industries, default=industries)
    if selected_industries:
        df = df[df["industry_group"].isin(selected_industries)]

    hazards = sorted(df["hazard_category"].dropna().unique()) if "hazard_category" in df.columns else []
    selected_hazards = st.sidebar.multiselect("Hazard Category", hazards, default=hazards)
    if selected_hazards:
        df = df[df["hazard_category"].isin(selected_hazards)]

    risk_levels = ["Low Risk", "Medium Risk", "High Risk", "Critical Risk"]
    selected_risk = st.sidebar.multiselect("Risk Level", risk_levels, default=risk_levels)
    if "risk_level" in df.columns and selected_risk:
        df = df[df["risk_level"].isin(selected_risk)]

    return df


def kpi_card(label: str, value: str, help_text: str = ""):
    st.metric(label=label, value=value, help=help_text)


def main():
    st.title("🦺 AI-Powered HSE Incident Analytics & Risk Prediction Dashboard")
    st.caption("Portfolio project using the uploaded real-world HSE incident dataset. No fake records or fake results are used.")

    uploaded_file = st.sidebar.file_uploader("Upload HSE CSV/XLSX file", type=["csv", "xlsx", "xls"])
    if uploaded_file is not None:
        df = load_hse_data(uploaded_file)
        df = clean_hse_data(df)
        df = add_hse_features(df)
    else:
        df = load_default_data()

    filtered = apply_sidebar_filters(df)

    model = load_model()
    metrics = {}
    if METRICS_PATH.exists():
        metrics = json.loads(METRICS_PATH.read_text(encoding="utf-8"))

    tab_overview, tab_trends, tab_risk, tab_model, tab_recommendations, tab_data = st.tabs(
        [
            "1. Project Overview",
            "2. Incident Trends & EDA",
            "3. High-Risk Categories",
            "4. Prediction Tool & Model",
            "5. PPE & Controls",
            "6. Data Quality",
        ]
    )

    with tab_overview:
        st.subheader("Project Overview")
        st.write(
            """
            This dashboard helps HSE teams analyze severe workplace incident patterns, identify high-risk
            industries and hazards, classify critical outcomes, and generate practical control/PPE recommendations.
            """
        )

        c1, c2, c3, c4, c5 = st.columns(5)
        c1.metric("Incidents", f"{len(filtered):,}")
        c2.metric("Hospitalizations", f"{filtered['hospitalized'].sum():,.0f}")
        c3.metric("Amputations", f"{filtered['amputation'].sum():,.0f}")
        c4.metric("Loss of Eye", f"{filtered['loss_of_eye'].sum():,.0f}")
        c5.metric("Critical Outcome Rate", f"{filtered['critical_outcome'].mean() * 100:.1f}%" if len(filtered) else "0.0%")

        st.markdown("### Dataset Scope")
        left, right = st.columns(2)
        with left:
            if "event_date" in df.columns:
                st.write(f"**Date range:** {df['event_date'].min().date()} to {df['event_date'].max().date()}")
            st.write(f"**Rows loaded:** {len(df):,}")
            st.write(f"**Columns loaded:** {df.shape[1]:,}")
        with right:
            st.write("**Target used:** Critical outcome")
            st.write("Critical outcome = amputation OR loss of eye OR 2+ hospitalizations.")
            st.write("The classifier avoids direct outcome-leakage fields such as injury nature and body-part title.")

    with tab_trends:
        st.subheader("Incident Trend Analysis")

        if "year" in filtered.columns:
            yearly = (
                filtered.groupby("year", dropna=False)
                .agg(
                    incidents=("id", "count"),
                    critical_rate=("critical_outcome", "mean"),
                    amputations=("amputation", "sum"),
                    hospitalizations=("hospitalized", "sum"),
                )
                .reset_index()
            )
            fig = px.line(yearly, x="year", y="incidents", markers=True, title="Incident Count by Year")
            st.plotly_chart(fig, use_container_width=True)

        if "month" in filtered.columns:
            monthly = (
                filtered.groupby("month", dropna=False)
                .agg(incidents=("id", "count"), critical_rate=("critical_outcome", "mean"))
                .reset_index()
            )
            fig = px.bar(monthly, x="month", y="incidents", title="Incident Count by Month")
            st.plotly_chart(fig, use_container_width=True)

        col_a, col_b = st.columns(2)
        with col_a:
            top_injury = filtered["naturetitle"].value_counts().head(15).reset_index()
            top_injury.columns = ["Injury Nature", "Incidents"]
            st.plotly_chart(px.bar(top_injury, x="Incidents", y="Injury Nature", orientation="h", title="Top Injury Types"), use_container_width=True)
        with col_b:
            top_body = filtered["part_of_body_title"].value_counts().head(15).reset_index()
            top_body.columns = ["Body Part", "Incidents"]
            st.plotly_chart(px.bar(top_body, x="Incidents", y="Body Part", orientation="h", title="Top Body Parts Affected"), use_container_width=True)

    with tab_risk:
        st.subheader("High-Risk Categories")

        col1, col2 = st.columns(2)
        with col1:
            industry = (
                filtered.groupby("industry_group")
                .agg(incidents=("id", "count"), critical_rate=("critical_outcome", "mean"), amputations=("amputation", "sum"))
                .reset_index()
                .sort_values("incidents", ascending=False)
                .head(15)
            )
            st.plotly_chart(px.bar(industry, x="incidents", y="industry_group", orientation="h", title="Top Industries by Incident Count"), use_container_width=True)
        with col2:
            hazard = (
                filtered.groupby("hazard_category")
                .agg(incidents=("id", "count"), critical_rate=("critical_outcome", "mean"))
                .reset_index()
                .sort_values("incidents", ascending=False)
            )
            st.plotly_chart(px.bar(hazard, x="incidents", y="hazard_category", orientation="h", title="Hazard Category Distribution"), use_container_width=True)

        st.markdown("### Critical Outcome Rate by Event Type")
        event_rate = (
            filtered.groupby("eventtitle")
            .agg(incidents=("id", "count"), critical_rate=("critical_outcome", "mean"))
            .reset_index()
        )
        event_rate = event_rate[event_rate["incidents"] >= 100].sort_values("critical_rate", ascending=False).head(20)
        event_rate["critical_rate"] = (event_rate["critical_rate"] * 100).round(1)
        st.dataframe(event_rate, use_container_width=True)

    with tab_model:
        st.subheader("Risk Prediction Tool")

        st.write(
            """
            The model estimates whether a selected incident profile is likely to fall into the
            critical-outcome class. This should support HSE prioritization, not replace professional judgement.
            """
        )

        model_cols = st.columns(2)
        with model_cols[0]:
            state = st.selectbox("State", sorted(df["state"].dropna().unique()))
            industry = st.selectbox("NAICS sector", sorted(df["naics_sector"].dropna().unique()))
            month = st.slider("Month", 1, 12, 6)
            federal_state = st.selectbox("Federal/State flag", sorted(df["federalstate"].dropna().unique()))
        with model_cols[1]:
            event_title = st.selectbox("Event Type", sorted(df["eventtitle"].dropna().unique()))
            source_title = st.selectbox("Source", sorted(df["sourcetitle"].dropna().unique()))
            secondary_options = ["Missing"] + sorted(df["secondary_source_title"].dropna().unique())
            secondary_source = st.selectbox("Secondary Source", secondary_options)

        input_row = pd.DataFrame(
            [
                {
                    "state": state,
                    "naics_sector": industry,
                    "month": month,
                    "eventtitle": event_title,
                    "sourcetitle": source_title,
                    "secondary_source_title": None if secondary_source == "Missing" else secondary_source,
                    "federalstate": federal_state,
                }
            ]
        )

        if model is not None:
            prob = model.predict_proba(input_row)[0, 1]
            pred = model.predict(input_row)[0]
            st.metric("Predicted Critical Outcome Probability", f"{prob * 100:.1f}%")
            st.write(f"**Predicted class:** {'Critical outcome' if pred == 1 else 'Non-critical outcome within severe injury dataset'}")
        else:
            st.warning("No trained model found. Run `python src/model_training.py` first.")

        st.markdown("### Model Performance")
        if metrics:
            perf_cols = st.columns(5)
            perf_cols[0].metric("Accuracy", f"{metrics.get('accuracy', 0):.3f}")
            perf_cols[1].metric("Precision", f"{metrics.get('precision', 0):.3f}")
            perf_cols[2].metric("Recall", f"{metrics.get('recall', 0):.3f}")
            perf_cols[3].metric("F1", f"{metrics.get('f1', 0):.3f}")
            perf_cols[4].metric("ROC-AUC", f"{metrics.get('roc_auc', 0):.3f}")
            st.json({"Confusion Matrix": metrics.get("confusion_matrix")})
        else:
            st.info("Model metrics file not found.")

    with tab_recommendations:
        st.subheader("PPE & Control Recommendations")

        hazard_choice = st.selectbox("Select Hazard Category", sorted(df["hazard_category"].dropna().unique()))
        risk_choice = st.selectbox("Select Risk Level", ["Low Risk", "Medium Risk", "High Risk", "Critical Risk"], index=2)
        rec = recommend_controls(hazard_choice, risk_choice)

        for section, items in rec.items():
            st.markdown(f"#### {section.replace('_', ' ').title()}")
            for item in items:
                st.write(f"- {item}")

    with tab_data:
        st.subheader("Data Quality & Download")
        st.markdown("### Missing Value Summary")
        st.dataframe(missing_value_summary(df), use_container_width=True)

        st.markdown("### Filtered Data Preview")
        st.dataframe(filtered.head(500), use_container_width=True)

        csv = filtered.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="Download filtered data as CSV",
            data=csv,
            file_name="filtered_hse_incidents.csv",
            mime="text/csv",
        )


if __name__ == "__main__":
    main()
