# Dataset Audit - AI-Powered HSE Incident Analytics & Risk Prediction Dashboard

## Uploaded File

- Uploaded filename used in project: `January2015toAugust2025.csv`
- Note: the user described an Excel file, but the uploaded file is a CSV. The project code supports both CSV and Excel uploads.
- Main data source rule: only this uploaded dataset is used.

## Dataset Shape

- Rows: 103,750
- Columns: 28
- Date range: 2015-01-01 to 2025-08-31

## Original Columns

- `ID`
- `UPA`
- `EventDate`
- `Employer`
- `Address1`
- `Address2`
- `City`
- `State`
- `Zip`
- `Latitude`
- `Longitude`
- `Primary NAICS`
- `Hospitalized`
- `Amputation`
- `Loss of Eye`
- `Inspection`
- `Final Narrative`
- `Nature`
- `NatureTitle`
- `Part of Body`
- `Part of Body Title`
- `Event`
- `EventTitle`
- `Source`
- `SourceTitle`
- `Secondary Source`
- `Secondary Source Title`
- `FederalState`

## Important Columns for HSE Analytics

- `EventDate`: incident trend analysis by year, month, and quarter.
- `Employer`: employer-level aggregation, useful for internal analysis but sensitive for public dashboard interpretation.
- `City`, `State`, `Latitude`, `Longitude`: location-based analysis.
- `Primary NAICS`: industry classification and sector grouping.
- `Hospitalized`, `Amputation`, `Loss of Eye`: outcome fields used to create the project target and risk score.
- `Final Narrative`: text description used for hazard keyword classification and recommendations.
- `NatureTitle`: injury nature analysis.
- `Part of Body Title`: body part affected analysis.
- `EventTitle`: event mechanism analysis.
- `SourceTitle`, `Secondary Source Title`: source/equipment/object analysis.
- `FederalState`: administrative flag.

## Columns to Remove or Ignore in Most Modeling

- `Address2`: 91.2% missing.
- `Inspection`: 66.3% missing.
- `Address1`: granular address information; not recommended for a public portfolio dashboard.
- `UPA`: identifier field; not predictive.
- `ID`: identifier field; useful for counting but not a model feature.
- `NatureTitle` and `Part of Body Title`: useful for EDA, but avoided in the main ML model because they can leak the outcome.

## Missing Value Summary

| Column | Missing % |
|---|---:|
| Address2 | 91.2% |
| Inspection | 66.3% |
| Secondary Source Title | 53.4% |
| Latitude | 0.067% |
| Longitude | 0.067% |
| Zip | 0.023% |
| City | 0.016% |
| Primary NAICS | 0.002% |

## Duplicate Check

- Exact duplicate rows: 0
- Duplicate `ID` values: 5

The duplicate `ID` values appear to represent different incident records that reuse an ID pattern, so the project removes exact duplicate rows only and does not automatically drop duplicate IDs.

## Target Variable

The dataset does not contain a single ready-made severity target. The best transparent target for this portfolio project is:

`critical_outcome = 1` when:

- `Amputation > 0`, or
- `Loss of Eye > 0`, or
- `Hospitalized >= 2`

Otherwise:

`critical_outcome = 0`

Target distribution:

- Non-critical within severe dataset: 75,722
- Critical outcome: 28,028
- Critical outcome rate: 27.0%

## Biases and Limitations

- The data covers severe injury reports, not all workplace injuries.
- Counts are not normalized by workforce size, hours worked, number of sites, or production volume.
- Some states or industries may appear high-risk because of reporting coverage or employment size.
- Narrative text may contain outcome terms such as “amputation” or “hospitalized,” which can create data leakage if used carelessly for ML.
- The dashboard should be used for pattern discovery and portfolio demonstration, not as a standalone production safety-critical tool.
