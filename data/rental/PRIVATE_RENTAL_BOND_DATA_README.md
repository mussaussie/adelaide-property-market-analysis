# Private Rental Bond Dataset

This folder now includes cleaned SA private rental bond data for 2022 Q1 to 2025 Q4.

## Source

- Raw reports: `data/privare_rental/private-rental-report-YYYY-MM.xlsx`
- Source sheet: `Suburb`
- Source description in reports: Rental Bond Data Set of the Tenancies Branch / SA Housing Trust

## Outputs

| File | Purpose |
| --- | --- |
| `private_rental_bond_timeseries_2022_2025.csv` | Full cleaned suburb-quarter rental time series from all 16 source reports. |
| `private_rental_bond_latest_by_suburb.csv` | One row per project suburb, merged with property, crime, sales, income, fair baseline, actual bond rent, yield, affordability, and premium fields. Best file for dashboard rental analysis. |
| `private_rental_bond_training_next_quarter.csv` | Training-ready dataset where current-quarter rent/history predicts next-quarter rent. Uses safe lag features and avoids target leakage. |
| `private_rental_bond_prediction_input_Q1_2026.csv` | Latest available features for each suburb to predict Q1 2026 rent. Includes a freshness flag because most suburbs use Q4 2025 data, while a small number use older fallback data. |
| `private_rental_bond_summary.json` | Machine-readable processing summary and row counts. |

## Rent Definitions

Fair baseline rent:

```text
Fair_Baseline_Rent_2025 = 2021 Census weekly rent * 1.30
```

Actual market rent:

```text
Actual_Market_Rent_2025 = latest total median weekly rent from the SA private rental bond reports
```

Market premium:

```text
Market_Rent_Premium_Weekly = Actual_Market_Rent_2025 - Fair_Baseline_Rent_2025
Market_Rent_Premium_Percent = Market_Rent_Premium_Weekly / Fair_Baseline_Rent_2025
```

## Training Notes

The training file predicts the next quarter, not the current quarter. Safe feature examples:

- `Current_Total_Rent`
- `Lag_1Q_Total_Rent`
- `Lag_4Q_Total_Rent`
- `Previous_1Q_Total_Rent_Growth_Pct`
- `Previous_4Q_Total_Rent_Growth_Pct`
- suburb context such as property price, crime, income, sales count, and liquidity

Target columns:

- `Target_Next_Q_Total_Rent`
- `Target_Next_Q_House_Rent`
- `Target_Next_Q_Unit_Rent`

Do not use columns derived from the target quarter as model features.

## Data Quality

Bond reports suppress counts where there are 1 to 5 dwellings. Suppressed counts are kept as blank numeric values and flagged with `*_Count_Suppressed`.

Confidence fields:

- `High`: count is 20 or more
- `Medium`: count is 6 to 19
- `Low`: suppressed, missing, or below 6
- `Missing`: no median rent available
