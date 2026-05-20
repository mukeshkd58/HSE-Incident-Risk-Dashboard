# Cleaned Project Plan

## Project Title

AI-Powered HSE Incident Analytics & Risk Prediction Dashboard

## Real-World Problem

HSE teams need to understand where severe incidents are happening, what mechanisms are causing injuries, which industries and hazard categories are most exposed, and what controls should be prioritized. Raw incident data is often difficult for managers to interpret, so this project converts the dataset into analytics, risk scoring, prediction, and practical recommendations.

## Project Objectives

1. Analyze workplace incident trends from 2015 to August 2025.
2. Identify high-risk states, industries, event types, sources, injury types, and affected body parts.
3. Create transparent engineered HSE features from the uploaded dataset.
4. Build a critical-outcome classifier only if a defensible target exists.
5. Build a rule-based risk scoring system for practical HSE use.
6. Generate preventive control, PPE, training, emergency response, and management recommendations.
7. Build a professional Streamlit dashboard suitable for GitHub, LinkedIn, and resume portfolios.

## Recommended Target

The dataset does not provide a clean severity level field. The project therefore creates a transparent derived target:

critical_outcome = amputation OR loss of eye OR 2+ hospitalizations.

## Recommended ML Approach

Use logistic regression with one-hot encoding and class weighting as the main model. This is more explainable for an entry-level portfolio than a black-box model and is suitable for categorical HSE incident fields.

## Why the Project Is Realistic

- It uses the real uploaded dataset only.
- It does not invent columns or fake performance.
- It avoids direct target leakage in the model.
- It includes honest limitations.
- It combines HSE domain logic with data science.
