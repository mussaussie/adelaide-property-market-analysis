# Adelaide Property Market — Machine Learning Analysis

> A comprehensive data science project analysing **414 suburbs** across **29 quarters** (Q1 2019–Q1 2026) of Adelaide's property market, combining property prices, crime statistics, Census demographics, rental data, and cultural community patterns to build predictive models and investment strategies.

**Author:** Abdul Mussavir | **Date:** February 2026

---

## Disclaimer

> **This project is for educational and portfolio demonstration purposes only.** It is not financial advice. The analysis, predictions, and investment strategies presented here are based on publicly available historical data and statistical modelling — they do not guarantee future performance. Property markets are influenced by factors beyond the scope of this dataset (interest rates, government policy, global events, supply/demand dynamics, etc.). Any investment decisions should be made in consultation with qualified financial and real estate professionals. The author accepts no liability for decisions made based on this analysis.
>
> **Data limitations:** Crime statistics are sourced from SA Government open data and represent *reported* offences only. Census data is from 2021 and may not reflect current demographics. Property prices are median values per quarter and may not capture the full distribution within a suburb. Some suburbs have incomplete data across all 29 quarters. All derived metrics (risk scores, fair rent, greediness index) are calculated using assumptions documented in the respective notebooks — reasonable people may disagree with these assumptions or arrive at different conclusions using alternative methodologies.

---

## Key Statistics at a Glance

> **Latest refresh:** Outputs were regenerated on **24 April 2026** after adding `lsg_stats_2026_q1.xlsx`, `data_sa_crime_q2_2025-26.csv`, and **16 quarterly private rental bond reports (2022 Q1 to 2025 Q4)**. Some output filenames still contain `2019_2025`, `Q4_2025`, or `2025_2026` for downstream compatibility, but the contents now include the latest property quarter, crime data, and rental analysis listed below.

### Market Overview (Latest Quarter: Q1 2026)

| Metric | Value |
|--------|-------|
| Suburbs Analysed | 414 |
| Features Engineered | 1,102 per suburb |
| Quarterly Records | 11,454 across 29 quarters |
| Median Property Price (Q1 2026) | $1,120,375 |
| Mean Property Price (Q1 2026) | $1,276,034 |
| Price Range | $536,000 – $6,572,500 |
| Median Historical Growth | 111.6% |
| Average Historical Growth | 111.9% |
| Maximum Growth (Hackney) | 794.5% |

### Sales Count & Market Liquidity

The latest refresh now extracts quarterly sales volume from the property price source files. Clean outputs include `Sales_Count` in the time series and suburb-level fields such as `Current_Sales_Count`, `Avg_Sales_Count`, `Total_Sales_Count`, and `Market_Liquidity_Category`. These fields are used for dashboard context because they show how many transactions support each suburb median. They were also tested as model inputs, but were not kept in the final prediction model because validation performance decreased slightly.

### Rental & Affordability

| Metric | Value |
|--------|-------|
| Suburbs with Actual Rental Bond Rent | 414 |
| Median Actual Market Rent | $600/week |
| Median Market Rent Premium vs Fair Baseline | 40.5% |
| High-Confidence Bond Rent Suburbs | 182 |
| Medium-Confidence Bond Rent Suburbs | 113 |
| Low-Confidence Bond Rent Suburbs | 119 |
| Affordable Suburbs (< 30% income) | 24 |
| Stressed Suburbs (30–40% income) | 134 |
| Severe Crisis Suburbs (> 40% income) | 254 |

### Risk & Investment Strategy

| Category | Suburbs | % |
|----------|---------|---|
| Low Risk / High Return (BEST) | 92 | 25.3% |
| Low Risk / Low Return (SAFE) | 217 | 59.8% |
| High Risk / High Return (AGGRESSIVE) | 18 | 5.0% |
| High Risk / Low Return (AVOID) | 7 | 1.9% |
| Unknown Growth | 29 | 8.0% |

### ML Model Performance

| Metric | Value |
|--------|-------|
| Best Model | Ridge Regression |
| R² Score | 0.9695 |
| Mean Absolute Error | $41,864 |
| Cross-Validation Mean R² | 0.9627 |
| Median Historical Growth Signal | 16.8% |

### AutoML Benchmark

Google Vertex AI AutoML was tested as a benchmark, not as the production forecast. After removing leaky growth features derived from the target, the corrected Vertex model achieved **R² = 0.84**, **MAE = $90,526**, **MAPE = 9.0%**, and **RMSE = $205,083**. The manually engineered Ridge model remained clearly stronger, so Ridge stays the main forecast model in this project.

---

## Top 10 Growth Suburbs (to Q1 2026)

| Rank | Suburb | First Price | Latest Price | Growth |
|------|--------|-----------|-----------|--------|
| 1 | **Hackney** | $436,000 | $3,900,000 | 794.5% |
| 2 | **Bradbury** | $412,000 | $2,392,600 | 480.7% |
| 3 | **Direk** | $165,000 | $785,000 | 375.8% |
| 4 | **Springfield** | $1,655,000 | $6,572,500 | 297.1% |
| 5 | **Kent Town** | $782,000 | $3,100,000 | 296.4% |
| 6 | **Gillman** | $311,000 | $1,134,000 | 264.6% |
| 7 | **Tennyson** | $1,030,000 | $3,720,000 | 261.2% |
| 8 | **Frewville** | $687,444 | $2,480,000 | 260.8% |
| 9 | **Gilberton** | $1,135,000 | $4,037,900 | 255.8% |
| 10 | **Elizabeth** | $236,100 | $817,500 | 246.3% |

> The growth story is split: premium inner-ring suburbs (Springfield, Kent Town, Tennyson, Frewville, Gilberton) have surged on wealth concentration, while selected outer and fringe suburbs have benefited from affordability migration and low-base effects. Extreme growth results should be interpreted alongside transaction volume and data completeness.

---

## The Story in 10 Charts

### 1. Twenty-Nine Quarters of Adelaide Property Prices

![Price Timeline](visualizations/viz05_price_timeline.png)

Our story begins with the big picture. Adelaide's median property price tracked across 29 quarters (Q1 2019 – Q1 2026) reveals the full narrative arc — a COVID dip in 2020 that proved brief, an explosive recovery boom through 2021–2022, and sustained growth into 2026. The question is: *what's driving this, and where is the opportunity?*

---

### 2. Where Do Prices Sit Today?

![Price Distribution](visualizations/viz01_price_distribution.png)

The distribution of prices across all 414 suburbs shows a right-skewed market — many suburbs cluster below the market average, but a long tail of premium suburbs stretches well beyond $1.5M. The latest-quarter gap between the median ($1.12M) and mean ($1.28M) reveals the inequality that runs through Adelaide's housing market. This isn't one market — it's many.

---

### 3. Winners and Losers — Historical Growth Extremes

![Top Bottom Growth](visualizations/viz08_top_bottom_growth.png)

Not all suburbs are created equal. The top 10 have delivered extraordinary returns — some tripling in value — while the bottom 10 have gone backwards. This shatters the myth that "all property goes up." Adelaide is hundreds of micro-markets with vastly different trajectories. **Suburb selection is everything.**

---

### 4. Income is King — The Wealth-Price Connection

![Income vs Price](visualizations/viz11_income_vs_price.png)

The single most powerful predictor in our dataset: **household income**. This clear upward trend confirms that wealthier suburbs command premium prices. Suburbs above the trend line may be overvalued; those below it could be undervalued bargains. For investors, this chart is a treasure map.

---

### 5. The Safety Premium — Crime Rate vs Property Price

![Crime vs Price](visualizations/viz13_crime_vs_price.png)

Buyers pay a measurable premium for safety. The negative correlation between crime rate and property price confirms the "safety premium" — low-crime suburbs consistently achieve higher values. Even after controlling for income, crime rate remains one of the most powerful predictors in our models.

---

### 6. The Greediness Gap — Fair Rent vs Actual Rent

![Greediness Gap](visualizations/viz17_greediness_gap.png)

We calculated what rent *should* be (based on income, inflation, and market fundamentals) versus what landlords actually charge. The gap — the "greediness gap" — shows how much above fair market value tenants are paying. With 92.8% of suburbs in affordability stress or crisis, this is the hidden tax on renters.

---

### 7. Adelaide's Affordability Crisis

![Affordability Pie](visualizations/viz20_affordability_pie.png)

Breaking every suburb into affordability categories: only **26 suburbs (7.2%)** are genuinely affordable. A staggering **221 suburbs (61.2%)** are in rental stress, and **114 suburbs (31.6%)** are in severe crisis — exceeding the 40% rent-to-income threshold.

---

### 8. Risk vs Return — The Investment Quadrant

![Risk vs Return](visualizations/viz23_risk_vs_return.png)

Every suburb plotted by its composite risk score against expected growth, creating four quadrants: **Best** (low risk, high return), **Aggressive** (high risk, high return), **Safe** (low risk, low return), and **Avoid** (high risk, low return). Smart investors target the top-left quadrant — and 92 suburbs sit there in the latest run.

---

### 9. Machine Learning — How Accurate Are Our Predictions?

![Actual vs Predicted](visualizations/viz27_actual_vs_predicted.png)

The moment of truth. Our Ridge regression model achieves an **R² of 0.9695** with a mean absolute error of **$41,864** on the latest run — across the full spectrum from entry-level to premium suburbs. The model remains strongly predictive, with cross-validation mean R² of **0.9627**.

---

### 10. The Final Verdict — Price x Growth x Yield x Risk

![Final Verdict](visualizations/viz30_final_verdict.png)

The ultimate investment view combining four dimensions: current price (x-axis), historical growth (y-axis), rental yield (bubble size), and risk score (colour). **Large green bubbles in the top-left** represent the holy grail — affordable suburbs with strong growth, high yields, and low risk.

---

## Project Overview

### Data Sources

| Source | Records | Timeframe | Details |
|--------|---------|-----------|---------|
| **Property Prices** | 11,454 | Q1 2019 – Q1 2026 | 29 quarters, 414 suburbs |
| **Crime Statistics** | 8 files | FY 2019-20 – Q2 2025-26 | SA Government open data |
| **Census 2021** | 11 tables | 2021 | ABS Census (G01–G43) |
| **Rental Market** | 16 bond reports + 414 suburb outputs | 2021 baseline + 2022 Q1 – 2025 Q4 bond data | Fair baseline, actual market rent, yields, affordability, bond confidence |
| **Cultural Demographics** | 414 suburbs | 2021 | Indian, Chinese, Vietnamese, Italian, Greek communities |

### Feature Engineering

The master dataset contains **1,102 features** per suburb, engineered from raw data:

- **Property**: Price growth, volatility, quarterly trends, price tiers, sales count, market liquidity
- **Crime**: Annualised crime rates, crime rate per 1,000 residents
- **Census**: Income, education, household composition, age distribution
- **Rental**: Fair baseline rent, private rental bond market rent, market premium, bond confidence, yields, affordability ratios
- **Risk**: Crime risk, economic risk, market risk, composite investment score

### Machine Learning Pipeline

| Model | Purpose | Performance |
|-------|---------|-------------|
| **Ridge Regression** | Price prediction (Best) | R² = 0.9695, MAE = $41,864 |
| **Random Forest** | Price prediction | Strong but higher variance |
| **Gradient Boosting** | Price prediction | Good generalisation |
| **Vertex AI AutoML** | Benchmark experiment | R² = 0.84, MAE = $90,526 after leakage fix |
| **5-Fold Cross-Validation** | Model validation | Consistent across folds |

Three prediction scenarios were tested:
1. **All Features** — full 1,093 feature set
2. **Top 30 Features** — selected by correlation
3. **Domain Expert** — 28 hand-picked meaningful features

Sales-count features were evaluated after the Q1 2026 refresh. The no-sales Ridge model remained stronger (R² = 0.9695, MAE = $41,864), while adding sales features reduced the best test result to R² = 0.9680 and MAE = $47,050. Sales count is therefore retained as dashboard context, not as a model input.

---

## Analysis Pipeline

```
sa_property_ML/
|
|-- 1. data_preparation_2019-2025.ipynb    -> Clean, merge & engineer 1,102 features
|-- 2. Price_prediction_model.ipynb        -> Train Ridge, RF, GBR across 3 scenarios
|-- 3. Investment_risk_analysis.ipynb      -> Multi-factor risk scoring framework
|-- 4. historical_trend_analysis.ipynb     -> Historical market trends & COVID impact
|-- 5. Deep_demo_analysis.ipynb            -> Cultural demographics deep-dive
|-- 6. Rental_analysis.ipynb               -> Fair baseline vs rental bond market rent analysis
|-- 7. viz.ipynb                           -> All 30 production visualizations
|
|-- data/
|   |-- clean/                             -> master_dataset_by_suburb.csv (414 x 1,102)
|   |-- property_prices/                   -> 29 quarterly price files
|   |-- demographics/                      -> Census & cultural data
|   |-- rental/                            -> Rental analysis outputs + rental bond prep files
|   |-- risk_analysis/                     -> Risk scoring outputs
|   +-- predictions/                       -> ML prediction outputs
|
+-- visualizations/                        -> 30 PNG charts (150 dpi)
```

> **Note**: Run notebooks 1–6 sequentially as each produces CSV outputs consumed by later notebooks. File 7 (`viz.ipynb`) generates all 30 charts.

## All 30 Visualizations

| # | Chart | Chapter |
|---|-------|---------|
| 1 | Property Price Distribution (latest quarter) | Data Foundation |
| 2 | Data Completeness — Quarters per Suburb | Data Foundation |
| 3 | Correlation Matrix — Price Drivers | Data Foundation |
| 4 | Price Range by Market Tier | Data Foundation |
| 5 | Adelaide Median Price Timeline (29 Quarters) | Market Trends |
| 6 | Quarter-over-Quarter Growth Rate | Market Trends |
| 7 | Seasonality — Best & Worst Quarters to Buy | Market Trends |
| 8 | Top 10 vs Bottom 10 — Historical Growth | Market Trends |
| 9 | Volatility vs Return (Risk-Reward Tradeoff) | Market Trends |
| 10 | Price Growth Heatmap — Top 30 Suburbs | Market Trends |
| 11 | Income vs House Price | Demographics |
| 12 | Top 15 Wealthiest Suburbs | Demographics |
| 13 | Crime Rate vs Price (Safety Premium) | Demographics |
| 14 | Education Impact on Prices | Demographics |
| 15 | Indian Community Hotspots | Demographics |
| 16 | Cultural Diversity — Top Communities | Demographics |
| 17 | Fair Rent vs Actual Rent — Market Premium Gap | Rental Crisis |
| 18 | Rental Yield Distribution | Rental Crisis |
| 19 | Top 15 Highest Yield Suburbs | Rental Crisis |
| 20 | Affordability Crisis — Pie Chart | Rental Crisis |
| 21 | Rent-to-Income Ratio by Suburb | Rental Crisis |
| 22 | Risk Score Distribution | Investment Risk |
| 23 | Risk vs Return — Quadrant Chart | Investment Risk |
| 24 | Risk Component Breakdown — Safest vs Riskiest | Investment Risk |
| 25 | Top 20 Investment Opportunities | Investment Risk |
| 26 | Investment Strategy Distribution | Investment Risk |
| 27 | Actual vs Predicted Latest Price — Model Accuracy | Predictions |
| 28 | Prediction Residuals Distribution | Predictions |
| 29 | Top 15 Next-Year Growth Forecasts | Predictions |
| 30 | The Final Verdict — Price x Growth x Yield Bubble | Predictions |

## Tech Stack

- **Python 3.10+** — pandas, numpy, scikit-learn
- **Visualisation** — matplotlib, seaborn
- **Data** — ABS Census 2021, SA Government Crime Data, Property Price Records, SA Private Rental Bond Reports
- **ML** — Ridge Regression, Random Forest, Gradient Boosting, 5-Fold CV

## How to Run

```bash
# Clone the repository
git clone https://github.com/yourusername/sa_property_ML.git
cd sa_property_ML

# Install dependencies
pip install pandas numpy matplotlib seaborn scikit-learn

# Run notebooks in order (1 -> 6), then visualisation
jupyter notebook
```

---

*Built with Python, pandas, scikit-learn, and 29 quarters of Adelaide property data.*
