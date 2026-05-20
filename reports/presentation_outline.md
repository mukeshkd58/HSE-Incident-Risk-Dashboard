# 10-Slide Presentation Outline

## Slide 1 - Title Slide
**Bullets**
- AI-Powered HSE Incident Analytics & Risk Prediction Dashboard
- HSE + Data Science Portfolio Project
- Mukesh Kumar
**Suggested Visual**
- Dashboard preview image
**Speaker Notes**
Introduce the project as a practical bridge between HSE domain knowledge and data science.

## Slide 2 - Problem Statement
**Bullets**
- Severe workplace incidents cause injuries, downtime, legal exposure, and financial loss.
- Incident data is often underused for prevention.
- HSE teams need decision-ready insights from raw records.
**Suggested Visual**
- Simple problem-to-solution diagram
**Speaker Notes**
Explain why analyzing incident trends can support proactive safety management.

## Slide 3 - Dataset Overview
**Bullets**
- 103,750 incident records
- Date range: 2015-01-01 to 2025-08-31
- Key fields: date, state, NAICS, hospitalization, amputation, loss of eye, event, source, narrative
**Suggested Visual**
- Dataset summary table
**Speaker Notes**
Mention that only the uploaded dataset was used and no fake data was created.

## Slide 4 - Data Cleaning and Feature Engineering
**Bullets**
- Cleaned column names and text values
- Parsed event dates
- Created year, month, quarter
- Created NAICS sector and industry group
- Created hazard category from narrative and event/source fields
- Created critical outcome target
**Suggested Visual**
- Workflow diagram
**Speaker Notes**
Explain that the target was derived transparently because no direct severity column existed.

## Slide 5 - Exploratory Data Analysis
**Bullets**
- Incident counts by year and month
- Top states and industries
- Top injury types and affected body parts
- Top event mechanisms and sources
**Suggested Visual**
- Trend chart and top-category bar chart
**Speaker Notes**
Focus on how EDA turns raw incident data into safety priorities.

## Slide 6 - Key Insights
**Bullets**
- Manufacturing has the highest incident volume and high critical-outcome rate.
- Machinery/caught-in/crushing hazards dominate critical outcomes.
- Falls/slips/trips are frequent but mostly hospitalization-related.
- Finger/fingertip injuries are strongly associated with amputation outcomes.
**Suggested Visual**
- Hazard category chart
**Speaker Notes**
Connect insights to practical HSE controls.

## Slide 7 - Machine Learning and Risk Scoring
**Bullets**
- Target: critical_outcome = amputation OR loss of eye OR 2+ hospitalizations
- Model: Logistic Regression with preprocessing pipeline
- Rule-based score: severity + hazard + industry risk
- Risk levels: Low, Medium, High, Critical
**Suggested Visual**
- Model pipeline and risk matrix
**Speaker Notes**
State clearly that the model supports prioritization and is not a replacement for professional HSE judgment.

## Slide 8 - Dashboard Features
**Bullets**
- KPI cards
- Sidebar filters
- Interactive Plotly charts
- Risk prediction form
- PPE and control recommendations
- Downloadable filtered data
**Suggested Visual**
- Dashboard screenshots
**Speaker Notes**
Show how recruiters or managers can interact with the project.

## Slide 9 - Results and Recommendations
**Bullets**
- Prioritize machine guarding and lockout/tagout.
- Strengthen fall prevention and walking-working surface controls.
- Improve forklift/vehicle-pedestrian separation.
- Use data trends for toolbox talks and management review.
**Suggested Visual**
- Recommendation table
**Speaker Notes**
Translate analytics into HSE action.

## Slide 10 - Limitations and Future Work
**Bullets**
- Severe reports only; not all incidents or near misses
- No exposure denominator such as hours worked
- Some missing fields
- Future: geospatial maps, SHAP explainability, near-miss data, corrective-action tracking
**Suggested Visual**
- Future roadmap
**Speaker Notes**
Close with GitHub link, live demo link, and contact details.
