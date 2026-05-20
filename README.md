# AI-Powered HSE Incident Analytics & Risk Prediction Dashboard

![Dashboard Preview](images/dashboard_preview.png)

## Project Overview

This project analyzes a real-world Health, Safety & Environment (HSE) workplace incident dataset and converts it into a professional data science portfolio project. The dashboard helps identify high-risk industries, states, injury types, event mechanisms, and hazard categories. It also includes a transparent rule-based HSE risk scoring system and a machine learning classifier for critical incident outcomes.

The project is designed for entry-level and junior roles such as:

- Data Analyst
- Junior Data Scientist
- HSE Data Analyst
- Safety Data Analyst
- Machine Learning Intern

## Problem Statement

Workplace incidents create serious human, operational, legal, and financial consequences. HSE teams often collect incident data, but the data is not always converted into decision-ready insights. This project addresses that gap by using Python, exploratory data analysis, machine learning, and a Streamlit dashboard to identify patterns in severe workplace incidents and support data-driven prevention planning.

## Dataset Description

The dataset used in this project is the uploaded file:

`data/January2015toAugust2025.csv`

Dataset audit:

- Rows: **103,750**
- Original columns: **28**
- Incident date range: **2015-01-01 to 2025-08-31**
- Main outcome columns: `Hospitalized`, `Amputation`, `Loss of Eye`
- Text column: `Final Narrative`
- Classification/code columns: `NatureTitle`, `Part of Body Title`, `EventTitle`, `SourceTitle`, `Secondary Source Title`
- Location columns: `State`, `City`, `Zip`, `Latitude`, `Longitude`
- Industry column: `Primary NAICS`

Important data-quality notes:

- `Address2` is mostly missing and should generally be ignored.
- `Inspection` has many missing values, so it is not reliable as a required modeling field.
- `Secondary Source Title` is useful but missing for many records, so the model treats missing values as `Missing`.
- `ID` has a small number of repeated values, so exact duplicate-row checks should be used instead of assuming ID is perfectly unique.
- This dataset contains severe reported incidents only, so it should not be interpreted as a complete picture of all workplace injuries.

## Tools and Technologies

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Plotly
- Matplotlib
- Joblib
- Excel/CSV data handling
- Basic NLP-style keyword extraction from incident narratives

## Project Workflow

![Workflow](images/workflow_diagram.png)

1. Load the uploaded HSE incident dataset.
2. Clean column names and data types.
3. Parse event dates and create time features.
4. Analyze incident trends, injury types, industries, states, event types, and sources.
5. Engineer HSE features such as NAICS sector, industry group, hazard category, risk score, and critical outcome target.
6. Train a machine learning classifier.
7. Build a Streamlit dashboard for analysis, prediction, and PPE/control recommendations.

## Key Features

- Interactive Streamlit dashboard
- Sidebar filters by year, state, industry, hazard category, and risk level
- KPI cards for incidents, hospitalizations, amputations, loss of eye, and critical outcome rate
- Incident trend analysis by year and month
- Top injury types, affected body parts, industries, locations, event types, and sources
- Rule-based HSE risk scoring:
  - Low Risk
  - Medium Risk
  - High Risk
  - Critical Risk
- Machine learning risk prediction form
- PPE and preventive control recommendations
- Download filtered data as CSV

## EDA Insights

Based on the uploaded dataset:

- Total incidents analyzed: **103,750**
- Total hospitalizations recorded: **84,689**
- Total amputations recorded: **27,386**
- Total loss-of-eye cases recorded: **35**
- Most frequent state by record count: **TEXAS**
- Most frequent industry group: **Manufacturing**
- Most frequent hazard category: **Machinery / caught-in / crushing**
- Critical outcome rate using the project definition: **27.0%**
- Manufacturing has the highest incident volume and a high critical-outcome rate in this dataset.
- Machinery/caught-in/crushing hazards dominate critical outcomes, especially amputation-related events.
- Falls/slips/trips are very frequent but are mostly hospitalization-related rather than amputation-related.

## Machine Learning Approach

### Target Variable

The dataset does not contain a single ready-made severity label, so this project creates a transparent target:

`critical_outcome = 1` if:

- `Amputation > 0`, or
- `Loss of Eye > 0`, or
- `Hospitalized >= 2`

Otherwise:

`critical_outcome = 0`

### Model Used

- Logistic Regression
- One-hot encoding for categorical variables
- Median imputation for numeric variables
- Constant imputation for missing categorical values
- Class weighting to handle imbalance

### Features Used

The model avoids direct outcome-leakage fields such as `NatureTitle` and `Part of Body Title`.

Features used:

- State
- NAICS sector
- Month
- Event title
- Source title
- Secondary source title
- Federal/state flag

### Model Performance

Performance on a stratified 20% test split:

- Accuracy: **0.859**
- Precision: **0.687**
- Recall: **0.880**
- F1-score: **0.772**
- ROC-AUC: **0.923**

Important: these results are for portfolio analysis and decision support. They should not be used as a production safety-critical prediction system without more site-specific exposure, workforce, hours-worked, near-miss, and control-effectiveness data.

## Dashboard Screenshots

Add your own screenshots after running the app:

```text
images/dashboard_preview.png
images/workflow_diagram.png
```

## How to Run Locally

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/hse-incident-risk-dashboard.git
cd hse-incident-risk-dashboard
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

Mac/Linux:

```bash
source .venv/bin/activate
```

### 3. Install Requirements

```bash
pip install -r requirements.txt
```

### 4. Train or Re-train the Model

```bash
python src/model_training.py
```

### 5. Run the Dashboard

```bash
streamlit run app.py
```

## Deployment Instructions

### Streamlit Community Cloud

1. Push this project to GitHub.
2. Go to Streamlit Community Cloud.
3. Select your repository.
4. Main file path: `app.py`
5. Deploy.

Note: for large datasets, consider using a smaller sample file in GitHub and allowing users to upload the full dataset through the dashboard.

## Results

This project converts raw HSE incident records into a dashboard that can help safety teams:

- Identify the most frequent incident mechanisms.
- Detect high-risk industries and hazard categories.
- Prioritize machinery, guarding, lockout/tagout, fall prevention, and material handling controls.
- Use a transparent risk scoring approach for communication with management.
- Demonstrate how data science can support incident prevention and safety decision-making.

## Limitations

- The dataset includes severe reported incidents, not all workplace injuries or near misses.
- Incident counts do not include exposure denominators such as employee hours, number of workers, or production volume.
- Some important fields have high missingness.
- The model predicts patterns from historical records but does not prove causation.
- Narrative text may include outcome information, so it is used mainly for hazard categorization and recommendations, not as the main model input.

## Future Improvements

- Add hours-worked or employee exposure data for true incident rates.
- Add company/site-level department data if available.
- Add near-miss data and corrective-action closure data.
- Improve NLP using TF-IDF or transformer embeddings after removing outcome leakage.
- Add geospatial maps if latitude/longitude quality is sufficient.
- Add SHAP explainability for model predictions.
- Deploy a polished version with authentication for HSE teams.

## Author

**Mukesh Kumar**  
HSE + Data Science Portfolio Project  
GitHub: `https://github.com/YOUR_USERNAME`  
LinkedIn: `https://www.linkedin.com/in/YOUR_LINKEDIN/`
