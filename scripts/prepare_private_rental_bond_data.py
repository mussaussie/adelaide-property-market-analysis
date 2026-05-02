"""Prepare SA private rental bond reports for analysis and model training.

Source files live in data/privare_rental. The folder name is kept as-is because
that is the current project folder. The script writes cleaned CSV outputs into
data/rental without modifying the source Excel files.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
SOURCE_DIR = ROOT / "data" / "privare_rental"
OUTPUT_DIR = ROOT / "data" / "rental"
MASTER_PATH = ROOT / "data" / "clean" / "master_dataset_by_suburb.csv"

FAIR_RENT_INFLATION_FACTOR = 1.30
HOUSE_RENT_PREMIUM = 1.15
UNIT_RENT_DISCOUNT = 0.90
HOUSEHOLD_INCOME_GROWTH_FACTOR = 1.1425

SUBURB_ALIASES = {
    "O HALLORAN HILL": "O'HALLORAN HILL",
    "O SULLIVAN BEACH": "O'SULLIVAN BEACH",
}


OLD_SCHEMA = {
    "Flat_1BR_Count": 1,
    "Flat_1BR_Median": 2,
    "Flat_2BR_Count": 3,
    "Flat_2BR_Median": 4,
    "Flat_3BR_Count": 5,
    "Flat_3BR_Median": 6,
    "Flat_4PlusBR_Count": 7,
    "Flat_4PlusBR_Median": 8,
    "Flat_UnknownBR_Count": 9,
    "Flat_UnknownBR_Median": 10,
    "Flat_Total_Count": 11,
    "Flat_Total_Median_Rent": 12,
    "House_1BR_Count": 13,
    "House_1BR_Median": 14,
    "House_2BR_Count": 15,
    "House_2BR_Median": 16,
    "House_3BR_Count": 17,
    "House_3BR_Median": 18,
    "House_4PlusBR_Count": 19,
    "House_4PlusBR_Median": 20,
    "House_UnknownBR_Count": 21,
    "House_UnknownBR_Median": 22,
    "House_Total_Count": 23,
    "House_Total_Median_Rent": 24,
    "Other_NotApplicable_Count": 25,
    "Other_NotApplicable_Median": 26,
    "Other_Total_Count": 27,
    "Other_Total_Median_Rent": 28,
    "Total_Count": 29,
    "Total_Median_Rent": 30,
}

NEW_SCHEMA = {
    "Flat_1BR_Count": 1,
    "Flat_1BR_Median": 2,
    "Flat_2BR_Count": 3,
    "Flat_2BR_Median": 4,
    "Flat_3BR_Count": 5,
    "Flat_3BR_Median": 6,
    "Flat_4PlusBR_Count": 7,
    "Flat_4PlusBR_Median": 8,
    "Flat_Total_Count": 9,
    "Flat_Total_Median_Rent": 10,
    "House_1BR_Count": 11,
    "House_1BR_Median": 12,
    "House_2BR_Count": 13,
    "House_2BR_Median": 14,
    "House_3BR_Count": 15,
    "House_3BR_Median": 16,
    "House_4PlusBR_Count": 17,
    "House_4PlusBR_Median": 18,
    "House_Total_Count": 19,
    "House_Total_Median_Rent": 20,
    "Other_NotApplicable_Count": 21,
    "Other_NotApplicable_Median": 22,
    "Other_Total_Count": 23,
    "Other_Total_Median_Rent": 24,
    "Total_Count": 25,
    "Total_Median_Rent": 26,
}


def clean_suburb(value: object) -> str:
    if pd.isna(value):
        return ""
    text = str(value).replace("\u2019", "'").replace("\u2018", "'")
    text = re.sub(r"\s+", " ", text.strip())
    text = text.upper()
    return SUBURB_ALIASES.get(text, text)


def parse_period(path: Path) -> tuple[str, int, int, str]:
    match = re.search(r"(\d{4})-(\d{2})", path.name)
    if not match:
        raise ValueError(f"Could not parse period from {path.name}")
    year = int(match.group(1))
    month = int(match.group(2))
    quarter = (month - 1) // 3 + 1
    return f"{year}-{month:02d}", year, quarter, f"Q{quarter}"


def as_number(value: object) -> float:
    if pd.isna(value):
        return np.nan
    text = str(value).strip().replace(",", "")
    if text in {"", "-", "*", "nan", "None"}:
        return np.nan
    return pd.to_numeric(text, errors="coerce")


def is_suppressed(value: object) -> bool:
    return isinstance(value, str) and value.strip() == "*"


def confidence_from_count(count: float, median: float, suppressed: bool) -> str:
    if pd.isna(median):
        return "Missing"
    if suppressed or pd.isna(count):
        return "Low"
    if count < 6:
        return "Low"
    if count < 20:
        return "Medium"
    return "High"


def schema_for_row(row: pd.Series) -> dict[str, int]:
    populated_cols = [idx for idx, value in row.items() if pd.notna(value)]
    max_col = max(populated_cols) if populated_cols else 0
    return OLD_SCHEMA if max_col >= 30 else NEW_SCHEMA


def read_cell(row: pd.Series, col_idx: int) -> object:
    if col_idx in row.index:
        return row[col_idx]
    return np.nan


def parse_report(path: Path) -> pd.DataFrame:
    report_period, year, quarter, quarter_label = parse_period(path)
    raw = pd.read_excel(path, sheet_name="Suburb", header=None, dtype=object)

    records: list[dict[str, object]] = []
    area_group = None
    aggregate_labels = {"METRO TOTAL", "COUNTRY TOTAL", "GRAND TOTAL", "TOTAL"}

    for _, row in raw.iterrows():
        suburb = clean_suburb(read_cell(row, 0))
        if not suburb:
            continue
        if suburb == "METRO":
            area_group = "Metro"
            continue
        if suburb == "COUNTRY":
            area_group = "Country"
            continue
        if suburb in aggregate_labels or suburb.endswith(" TOTAL"):
            continue
        if area_group is None:
            continue
        if suburb in {"ROW LABELS", "COUNT", "SUBURB"}:
            continue

        schema = schema_for_row(row)
        record: dict[str, object] = {
            "Suburb": suburb,
            "Source_Suburb": str(read_cell(row, 0)).strip(),
            "Report_Period": report_period,
            "Year": year,
            "Quarter": quarter_label,
            "Quarter_Number": quarter,
            "Area_Group": area_group,
            "Source_File": path.name,
            "Report_Schema": "old_with_unknown_bedrooms" if schema is OLD_SCHEMA else "new_without_unknown_bedrooms",
        }

        any_value = False
        for column_name, col_idx in schema.items():
            value = read_cell(row, col_idx)
            if column_name.endswith("_Count"):
                suppressed = is_suppressed(value)
                record[column_name] = as_number(value)
                record[f"{column_name}_Suppressed"] = suppressed
                any_value = any_value or suppressed or pd.notna(record[column_name])
            else:
                record[column_name] = as_number(value)
                any_value = any_value or pd.notna(record[column_name])

        if not any_value:
            continue

        for prefix in ("Total", "House_Total", "Flat_Total"):
            count_col = f"{prefix}_Count"
            median_col = f"{prefix}_Median_Rent"
            if prefix == "Total":
                count_col = "Total_Count"
                median_col = "Total_Median_Rent"
            suppressed = bool(record.get(f"{count_col}_Suppressed", False))
            record[f"{prefix}_Rent_Confidence"] = confidence_from_count(
                record.get(count_col, np.nan),
                record.get(median_col, np.nan),
                suppressed,
            )

        records.append(record)

    return pd.DataFrame(records)


def weighted_average(values: pd.Series, weights: pd.Series) -> float:
    values = pd.to_numeric(values, errors="coerce")
    weights = pd.to_numeric(weights, errors="coerce")
    valid = values.notna()
    if not valid.any():
        return np.nan
    valid_weights = valid & weights.notna() & (weights > 0)
    if valid_weights.any():
        return float(np.average(values[valid_weights], weights=weights[valid_weights]))
    return float(values[valid].median())


def latest_non_null(group: pd.DataFrame, value_col: str, count_col: str) -> pd.Series:
    usable = group[group[value_col].notna()].sort_values("Time_Index")
    if usable.empty:
        return pd.Series(
            {
                value_col: np.nan,
                count_col: np.nan,
                f"{value_col}_Period": pd.NA,
                f"{value_col}_Confidence": "Missing",
            }
        )
    row = usable.iloc[-1]
    confidence_col = {
        "Total_Median_Rent": "Total_Rent_Confidence",
        "House_Total_Median_Rent": "House_Total_Rent_Confidence",
        "Flat_Total_Median_Rent": "Flat_Total_Rent_Confidence",
    }[value_col]
    return pd.Series(
        {
            value_col: row[value_col],
            count_col: row[count_col],
            f"{value_col}_Period": row["Report_Period"],
            f"{value_col}_Confidence": row[confidence_col],
        }
    )


def build_latest_dataset(timeseries: pd.DataFrame, master: pd.DataFrame) -> pd.DataFrame:
    latest_parts = []
    for suburb, group in timeseries.groupby("Suburb", sort=False):
        latest_total = latest_non_null(group, "Total_Median_Rent", "Total_Count")
        latest_house = latest_non_null(group, "House_Total_Median_Rent", "House_Total_Count")
        latest_flat = latest_non_null(group, "Flat_Total_Median_Rent", "Flat_Total_Count")
        latest_parts.append(
            {
                "Suburb": suburb,
                "Latest_Total_Median_Rent": latest_total["Total_Median_Rent"],
                "Latest_Total_Bond_Count": latest_total["Total_Count"],
                "Latest_Total_Rent_Period": latest_total["Total_Median_Rent_Period"],
                "Latest_Total_Rent_Confidence": latest_total["Total_Median_Rent_Confidence"],
                "Latest_House_Median_Rent": latest_house["House_Total_Median_Rent"],
                "Latest_House_Bond_Count": latest_house["House_Total_Count"],
                "Latest_House_Rent_Period": latest_house["House_Total_Median_Rent_Period"],
                "Latest_House_Rent_Confidence": latest_house["House_Total_Median_Rent_Confidence"],
                "Latest_Unit_Median_Rent": latest_flat["Flat_Total_Median_Rent"],
                "Latest_Unit_Bond_Count": latest_flat["Flat_Total_Count"],
                "Latest_Unit_Rent_Period": latest_flat["Flat_Total_Median_Rent_Period"],
                "Latest_Unit_Rent_Confidence": latest_flat["Flat_Total_Median_Rent_Confidence"],
            }
        )

    latest = pd.DataFrame(latest_parts)

    annual_2025 = (
        timeseries[timeseries["Year"] == 2025]
        .groupby("Suburb")
        .apply(
            lambda g: pd.Series(
                {
                    "Annual_2025_Total_Median_Rent": weighted_average(g["Total_Median_Rent"], g["Total_Count"]),
                    "Annual_2025_House_Median_Rent": weighted_average(g["House_Total_Median_Rent"], g["House_Total_Count"]),
                    "Annual_2025_Unit_Median_Rent": weighted_average(g["Flat_Total_Median_Rent"], g["Flat_Total_Count"]),
                    "Annual_2025_Total_Bond_Count": pd.to_numeric(g["Total_Count"], errors="coerce").sum(min_count=1),
                    "Annual_2025_Observed_Quarters": int(g["Report_Period"].nunique()),
                }
            ),
            include_groups=False,
        )
        .reset_index()
    )

    latest = latest.merge(annual_2025, on="Suburb", how="left")

    master_cols = [
        "Suburb",
        "Current_Price_2025",
        "G02_Median_rent_weekly",
        "G02_Median_tot_hhd_inc_weekly",
        "G02_Median_tot_prsnl_inc_weekly",
        "Total_Crime_Count",
        "Crime_Rate_Per_1000",
        "Current_Sales_Count",
        "Market_Liquidity_Category",
    ]
    available_master_cols = [col for col in master_cols if col in master.columns]
    latest = master[available_master_cols].merge(latest, on="Suburb", how="left")

    latest["Census_Rent_2021"] = pd.to_numeric(latest["G02_Median_rent_weekly"], errors="coerce")
    latest["Fair_Baseline_Rent_2025"] = latest["Census_Rent_2021"] * FAIR_RENT_INFLATION_FACTOR
    latest["Fair_Baseline_House_Rent_2025"] = latest["Fair_Baseline_Rent_2025"] * HOUSE_RENT_PREMIUM
    latest["Fair_Baseline_Unit_Rent_2025"] = latest["Fair_Baseline_Rent_2025"] * UNIT_RENT_DISCOUNT
    latest["Fair_Baseline_Method"] = "2021 Census rent + 30% inflation"

    latest["Actual_Market_Rent_2025"] = latest["Latest_Total_Median_Rent"]
    latest["Actual_House_Rent_2025"] = latest["Latest_House_Median_Rent"]
    latest["Actual_Unit_Rent_2025"] = latest["Latest_Unit_Median_Rent"]
    latest["Actual_Rent_Source"] = "SA private rental bond report"

    latest["Market_Rent_Premium_Weekly"] = (
        latest["Actual_Market_Rent_2025"] - latest["Fair_Baseline_Rent_2025"]
    )
    latest["Market_Rent_Premium_Percent"] = (
        latest["Market_Rent_Premium_Weekly"] / latest["Fair_Baseline_Rent_2025"] * 100
    )
    latest["House_Market_Rent_Premium_Percent"] = (
        (latest["Actual_House_Rent_2025"] - latest["Fair_Baseline_House_Rent_2025"])
        / latest["Fair_Baseline_House_Rent_2025"]
        * 100
    )
    latest["Unit_Market_Rent_Premium_Percent"] = (
        (latest["Actual_Unit_Rent_2025"] - latest["Fair_Baseline_Unit_Rent_2025"])
        / latest["Fair_Baseline_Unit_Rent_2025"]
        * 100
    )
    latest["Actual_Total_Rental_Yield_Percent"] = (
        latest["Actual_Market_Rent_2025"] * 52 / latest["Current_Price_2025"] * 100
    )
    latest["Actual_House_Rental_Yield_Percent"] = (
        latest["Actual_House_Rent_2025"] * 52 / latest["Current_Price_2025"] * 100
    )
    latest["Actual_Unit_Rental_Yield_Percent"] = (
        latest["Actual_Unit_Rent_2025"] * 52 / latest["Current_Price_2025"] * 100
    )
    latest["Estimated_Household_Income_2025"] = (
        latest["G02_Median_tot_hhd_inc_weekly"] * HOUSEHOLD_INCOME_GROWTH_FACTOR
    )
    latest["Actual_Rent_To_Household_Income_Percent"] = (
        latest["Actual_Market_Rent_2025"] / latest["Estimated_Household_Income_2025"] * 100
    )
    latest["Has_Private_Rental_Bond_Data"] = latest["Actual_Market_Rent_2025"].notna()

    return latest


def add_training_features(timeseries: pd.DataFrame, master: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    master_cols = [
        "Suburb",
        "Current_Price_2025",
        "Current_Sales_Count",
        "Market_Liquidity_Category",
        "Total_Crime_Count",
        "Crime_Rate_Per_1000",
        "G01_Population_Total",
        "G02_Median_age_persons",
        "G02_Median_rent_weekly",
        "G02_Median_tot_hhd_inc_weekly",
        "G02_Median_tot_prsnl_inc_weekly",
        "G43_Percent_Unem_loyment_P",
    ]
    available_master_cols = [col for col in master_cols if col in master.columns]

    model = timeseries[timeseries["In_Master_Suburb"]].copy()
    model = model.sort_values(["Suburb", "Time_Index"])
    grouped = model.groupby("Suburb", sort=False)

    rent_series = {
        "Total": "Total_Median_Rent",
        "House": "House_Total_Median_Rent",
        "Unit": "Flat_Total_Median_Rent",
    }
    for label, col in rent_series.items():
        model[f"Current_{label}_Rent"] = model[col]
        model[f"Lag_1Q_{label}_Rent"] = grouped[col].shift(1)
        model[f"Lag_4Q_{label}_Rent"] = grouped[col].shift(4)
        model[f"Previous_1Q_{label}_Rent_Growth_Pct"] = (
            (model[f"Current_{label}_Rent"] - model[f"Lag_1Q_{label}_Rent"])
            / model[f"Lag_1Q_{label}_Rent"]
            * 100
        )
        model[f"Previous_4Q_{label}_Rent_Growth_Pct"] = (
            (model[f"Current_{label}_Rent"] - model[f"Lag_4Q_{label}_Rent"])
            / model[f"Lag_4Q_{label}_Rent"]
            * 100
        )
        model[f"Target_Next_Q_{label}_Rent"] = grouped[col].shift(-1)

    model["Target_Period"] = grouped["Report_Period"].shift(-1)
    model["Census_Rent_2021"] = model["Suburb"].map(
        master.set_index("Suburb")["G02_Median_rent_weekly"]
    )
    model["Fair_Baseline_Rent_2025"] = model["Census_Rent_2021"] * FAIR_RENT_INFLATION_FACTOR
    model["Fair_Baseline_Method"] = "2021 Census rent + 30% inflation"

    model = model.merge(master[available_master_cols], on="Suburb", how="left", suffixes=("", "_Master"))

    training = model[model["Target_Next_Q_Total_Rent"].notna()].copy()
    prediction_input = model.sort_values(["Suburb", "Time_Index"]).groupby("Suburb", as_index=False).tail(1).copy()
    prediction_input["Prediction_Target_Period"] = "2026-03"
    prediction_input["Prediction_Target_Quarter"] = "Q1 2026"
    prediction_input["Prediction_Feature_Freshness"] = np.select(
        [
            prediction_input["Report_Period"].eq("2025-12"),
            prediction_input["Report_Period"].isin(["2025-09", "2025-06"]),
        ],
        ["Fresh_Q4_2025", "Recent_2025"],
        default="Older_Fallback",
    )

    return training, prediction_input


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    files = sorted(SOURCE_DIR.glob("private-rental-report-*.xlsx"))
    if not files:
        raise FileNotFoundError(f"No rental bond reports found in {SOURCE_DIR}")

    master = pd.read_csv(MASTER_PATH)
    master["Suburb"] = master["Suburb"].map(clean_suburb)
    master_suburbs = set(master["Suburb"])

    frames = [parse_report(path) for path in files]
    timeseries = pd.concat(frames, ignore_index=True)

    period_order = {
        period: idx + 1 for idx, period in enumerate(sorted(timeseries["Report_Period"].unique()))
    }
    timeseries["Time_Index"] = timeseries["Report_Period"].map(period_order)
    timeseries["In_Master_Suburb"] = timeseries["Suburb"].isin(master_suburbs)
    timeseries["Has_Total_Rent"] = timeseries["Total_Median_Rent"].notna()
    timeseries["Has_House_Rent"] = timeseries["House_Total_Median_Rent"].notna()
    timeseries["Has_Unit_Rent"] = timeseries["Flat_Total_Median_Rent"].notna()

    timeseries_path = OUTPUT_DIR / "private_rental_bond_timeseries_2022_2025.csv"
    latest_path = OUTPUT_DIR / "private_rental_bond_latest_by_suburb.csv"
    training_path = OUTPUT_DIR / "private_rental_bond_training_next_quarter.csv"
    prediction_input_path = OUTPUT_DIR / "private_rental_bond_prediction_input_Q1_2026.csv"
    summary_path = OUTPUT_DIR / "private_rental_bond_summary.json"

    latest = build_latest_dataset(timeseries, master)
    training, prediction_input = add_training_features(timeseries, master)

    timeseries.to_csv(timeseries_path, index=False)
    latest.to_csv(latest_path, index=False)
    training.to_csv(training_path, index=False)
    prediction_input.to_csv(prediction_input_path, index=False)

    summary = {
        "source_folder": str(SOURCE_DIR),
        "source_file_count": len(files),
        "periods": sorted(timeseries["Report_Period"].unique().tolist()),
        "timeseries_rows": int(len(timeseries)),
        "unique_source_suburbs": int(timeseries["Suburb"].nunique()),
        "master_suburb_rows": int(len(master)),
        "master_suburbs_with_latest_total_rent": int(latest["Actual_Market_Rent_2025"].notna().sum()),
        "master_suburbs_with_latest_house_rent": int(latest["Actual_House_Rent_2025"].notna().sum()),
        "master_suburbs_with_latest_unit_rent": int(latest["Actual_Unit_Rent_2025"].notna().sum()),
        "training_rows": int(len(training)),
        "prediction_input_rows": int(len(prediction_input)),
        "fair_baseline_method": "2021 Census rent + 30% inflation",
        "actual_rent_source": "SA private rental bond report",
        "outputs": {
            "timeseries": str(timeseries_path),
            "latest_by_suburb": str(latest_path),
            "training": str(training_path),
            "prediction_input": str(prediction_input_path),
        },
    }
    summary_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
