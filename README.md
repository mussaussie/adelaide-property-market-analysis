# Adelaide Property Market — Machine Learning Analysis

> A comprehensive data science project analysing **414 suburbs** across **7 years** (2019–2025) of Adelaide's property market, combining property prices, crime statistics, Census demographics, rental data, and cultural community patterns to build predictive models and investment strategies.

**Author:** Abdul Mussavir | **Date:** February 2026

---

## Disclaimer

> **This project is for educational and portfolio demonstration purposes only.** It is not financial advice. The analysis, predictions, and investment strategies presented here are based on publicly available historical data and statistical modelling — they do not guarantee future performance. Property markets are influenced by factors beyond the scope of this dataset (interest rates, government policy, global events, supply/demand dynamics, etc.). Any investment decisions should be made in consultation with qualified financial and real estate professionals. The author accepts no liability for decisions made based on this analysis.
>
> **Data limitations:** Crime statistics are sourced from SA Government open data and represent *reported* offences only. Census data is from 2021 and may not reflect current demographics. Property prices are median values per quarter and may not capture the full distribution within a suburb. Some suburbs have incomplete data across all 28 quarters. All derived metrics (risk scores, fair rent, greediness index) are calculated using assumptions documented in the respective notebooks — reasonable people may disagree with these assumptions or arrive at different conclusions using alternative methodologies.

---

## Key Statistics at a Glance

### Market Overview (2025)

| Metric | Value |
|--------|-------|
| Suburbs Analysed | 414 |
| Features Engineered | 1,093 per suburb |
| Quarterly Records | 11,058 across 28 quarters |
| Median Property Price (2025) | $1,085,000 |
| Mean Property Price (2025) | $1,236,853 |
| Price Range | $535,000 – $4,037,900 |
| Median 7-Year Growth | 108.9% |
| Average 7-Year Growth | 110.8% |
| Maximum Growth (Direk) | 369.7% |

### Rental & Affordability

| Metric | Value |
|--------|-------|
| Suburbs with Rental Data | 368 |
| Median Rental Yield (House) | 2.89% |
| Mean Rental Yield (House) | 2.80% |
| Affordable Suburbs (< 30% income) | 28 (7.6%) |
| Stressed Suburbs (30–40% income) | 225 (61.1%) |
| Severe Crisis Suburbs (> 40% income) | 115 (31.3%) |

### Risk & Investment Strategy

| Category | Suburbs | % |
|----------|---------|---|
| Low Risk / High Return (BEST) | 65 | 17.6% |
| Low Risk / Low Return (SAFE) | 244 | 65.9% |
| High Risk / High Return (AGGRESSIVE) | 18 | 4.9% |
| High Risk / Low Return (AVOID) | 9 | 2.4% |
| Unknown Growth | 34 | 9.2% |

### ML Model Performance

| Metric | Value |
|--------|-------|
| Best Model | Ridge Regression |
| R² Score | 0.9918 |
| Mean Absolute Error | $31,905 |
| Median Forecast Growth (2026) | 16.0% |

---

## Top 10 Growth Suburbs (2019–2025)

| Rank | Suburb | Price 2019 | Price 2025 | Growth |
|------|--------|-----------|-----------|--------|
| 1 | **Direk** | $165,000 | $775,000 | 369.7% |
| 2 | **Manningham** | $457,500 | $1,875,000 | 309.8% |
| 3 | **Gillman** | $311,000 | $1,134,000 | 264.6% |
| 4 | **Medindie** | $1,050,000 | $3,825,000 | 264.3% |
| 5 | **Gilberton** | $1,135,000 | $4,037,900 | 255.8% |
| 6 | **Frewville** | $687,444 | $2,312,500 | 236.4% |
| 7 | **Elizabeth Downs** | $203,500 | $635,000 | 212.0% |
| 8 | **Elizabeth East** | $220,000 | $681,000 | 209.5% |
| 9 | **Elizabeth North** | $210,000 | $625,000 | 197.6% |
| 10 | **Elizabeth South** | $210,000 | $620,000 | 195.2% |

> The growth story is split: premium inner-ring suburbs (Medindie, Gilberton, Manningham) have surged on wealth concentration, while outer-north budget suburbs (Elizabeth corridor) have benefited from first-home buyer demand and affordability migration.

---

## The Story in 10 Charts

### 1. Seven Years of Adelaide Property Prices

![Price Timeline](visualizations/viz05_price_timeline.png)

Our story begins with the big picture. Adelaide's median property price tracked across 28 quarters (Q1 2019 – Q4 2025) reveals the full narrative arc — a COVID dip in 2020 that proved brief, an explosive recovery boom through 2021–2022, and sustained growth into 2025. The question is: *what's driving this, and where is the opportunity?*

---

### 2. Where Do Prices Sit Today?

![Price Distribution](visualizations/viz01_price_distribution.png)

The distribution of prices across all 414 suburbs shows a right-skewed market — most suburbs cluster below $800K, but a long tail of premium suburbs stretches well beyond $1.5M. The gap between the median ($1.08M) and mean ($1.24M) reveals the inequality that runs through Adelaide's housing market. This isn't one market — it's many.

---

### 3. Winners and Losers — 7-Year Growth Extremes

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

We calculated what rent *should* be (based on income, inflation, and market fundamentals) versus what landlords actually charge. The gap — the "greediness gap" — shows how much above fair market value tenants are paying. With 92.4% of suburbs in affordability stress or crisis, this is the hidden tax on renters.

---

### 7. Adelaide's Affordability Crisis

![Affordability Pie](visualizations/viz20_affordability_pie.png)

Breaking every suburb into affordability categories: only **28 suburbs (7.6%)** are genuinely affordable. A staggering **225 suburbs (61.1%)** are in rental stress, and **115 suburbs (31.3%)** are in severe crisis — exceeding the 40% rent-to-income threshold.

---

### 8. Risk vs Return — The Investment Quadrant

![Risk vs Return](visualizations/viz23_risk_vs_return.png)

Every suburb plotted by its composite risk score against expected growth for 2026, creating four quadrants: **Best** (low risk, high return), **Aggressive** (high risk, high return), **Safe** (low risk, low return), and **Avoid** (high risk, low return). Smart investors target the top-left quadrant — and 65 suburbs sit there.

---

### 9. Machine Learning — How Accurate Are Our Predictions?

![Actual vs Predicted](visualizations/viz27_actual_vs_predicted.png)

The moment of truth. Our Ridge regression model achieves an **R² of 0.9918** with a mean absolute error of just **$31,905** — across the full spectrum from $535K to $4M+ suburbs. The model isn't just academically interesting; it's practically reliable.

---

### 10. The Final Verdict — Price x Growth x Yield x Risk

![Final Verdict](visualizations/viz30_final_verdict.png)

The ultimate investment view combining four dimensions: current price (x-axis), historical growth (y-axis), rental yield (bubble size), and risk score (colour). **Large green bubbles in the top-left** represent the holy grail — affordable suburbs with strong growth, high yields, and low risk.

---

## Project Overview

### Data Sources

| Source | Records | Timeframe | Details |
|--------|---------|-----------|---------|
| **Property Prices** | 11,058 | Q1 2019 – Q4 2025 | 28 quarters, 414 suburbs |
| **Crime Statistics** | 7 files | FY 2019-20 – Q1 2025-26 | SA Government open data |
| **Census 2021** | 11 tables | 2021 | ABS Census (G01–G43) |
| **Rental Market** | 368 suburbs | 2021–2026 | Fair rent, yields, affordability |
| **Cultural Demographics** | 414 suburbs | 2021 | Indian, Chinese, Vietnamese, Italian, Greek communities |

### Feature Engineering

The master dataset contains **1,093 features** per suburb, engineered from raw data:

- **Property**: Price growth, volatility, quarterly trends, price tiers
- **Crime**: Annualised crime rates, crime rate per 1,000 residents
- **Census**: Income, education, household composition, age distribution
- **Rental**: Fair rent, greediness index, yields, affordability ratios
- **Risk**: Crime risk, economic risk, market risk, composite investment score

### Machine Learning Pipeline

| Model | Purpose | Performance |
|-------|---------|-------------|
| **Ridge Regression** | Price prediction (Best) | R² = 0.9918, MAE = $31,905 |
| **Random Forest** | Price prediction | Strong but higher variance |
| **Gradient Boosting** | Price prediction | Good generalisation |
| **5-Fold Cross-Validation** | Model validation | Consistent across folds |

Three prediction scenarios were tested:
1. **All Features** — full 1,093 feature set
2. **Top 30 Features** — selected by correlation
3. **Domain Expert** — 28 hand-picked meaningful features

---

## Analysis Pipeline

```
sa_property_ML/
|
|-- 1. data_preparation_2019-2025.ipynb    -> Clean, merge & engineer 1,093 features
|-- 2. Price_prediction_model.ipynb        -> Train Ridge, RF, GBR across 3 scenarios
|-- 3. Investment_risk_analysis.ipynb      -> Multi-factor risk scoring framework
|-- 4. historical_trend_analysis.ipynb     -> 7-year market trends & COVID impact
|-- 5. Deep_demo_analysis.ipynb            -> Cultural demographics deep-dive
|-- 6. Rental_analysis.ipynb               -> Rental crisis & affordability analysis
|-- 7. viz.ipynb                           -> All 30 production visualizations
|
|-- data/
|   |-- clean/                             -> master_dataset_by_suburb.csv (414 x 1,093)
|   |-- property_prices/                   -> 28 quarterly price files
|   |-- demographics/                      -> Census & cultural data
|   |-- rental/                            -> Rental analysis outputs
|   |-- risk_analysis/                     -> Risk scoring outputs
|   +-- predictions/                       -> ML prediction outputs
|
+-- visualizations/                        -> 30 PNG charts (150 dpi)
```

> **Note**: Run notebooks 1–6 sequentially as each produces CSV outputs consumed by later notebooks. File 7 (`viz.ipynb`) generates all 30 charts.

## All 30 Visualizations

| # | Chart | Chapter |
|---|-------|---------|
| 1 | Property Price Distribution (2025) | Data Foundation |
| 2 | Data Completeness — Quarters per Suburb | Data Foundation |
| 3 | Correlation Matrix — Price Drivers | Data Foundation |
| 4 | Price Range by Market Tier | Data Foundation |
| 5 | Adelaide Median Price Timeline (28 Quarters) | Market Trends |
| 6 | Quarter-over-Quarter Growth Rate | Market Trends |
| 7 | Seasonality — Best & Worst Quarters to Buy | Market Trends |
| 8 | Top 10 vs Bottom 10 — 7-Year Growth | Market Trends |
| 9 | Volatility vs Return (Risk-Reward Tradeoff) | Market Trends |
| 10 | Price Growth Heatmap — Top 30 Suburbs | Market Trends |
| 11 | Income vs House Price | Demographics |
| 12 | Top 15 Wealthiest Suburbs | Demographics |
| 13 | Crime Rate vs Price (Safety Premium) | Demographics |
| 14 | Education Impact on Prices | Demographics |
| 15 | Indian Community Hotspots | Demographics |
| 16 | Cultural Diversity — Top Communities | Demographics |
| 17 | Fair Rent vs Actual Rent — Greediness Gap | Rental Crisis |
| 18 | Rental Yield Distribution | Rental Crisis |
| 19 | Top 15 Highest Yield Suburbs | Rental Crisis |
| 20 | Affordability Crisis — Pie Chart | Rental Crisis |
| 21 | Rent-to-Income Ratio by Suburb | Rental Crisis |
| 22 | Risk Score Distribution | Investment Risk |
| 23 | Risk vs Return — Quadrant Chart | Investment Risk |
| 24 | Risk Component Breakdown — Safest vs Riskiest | Investment Risk |
| 25 | Top 20 Investment Opportunities | Investment Risk |
| 26 | Investment Strategy Distribution | Investment Risk |
| 27 | Actual vs Predicted 2025 — Model Accuracy | Predictions |
| 28 | Prediction Residuals Distribution | Predictions |
| 29 | Top 15 Growth Forecasts for 2026 | Predictions |
| 30 | The Final Verdict — Price x Growth x Yield Bubble | Predictions |

## Tech Stack

- **Python 3.10+** — pandas, numpy, scikit-learn
- **Visualisation** — matplotlib, seaborn
- **Data** — ABS Census 2021, SA Government Crime Data, Property Price Records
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

*Built with Python, pandas, scikit-learn, and 7 years of Adelaide property data.*
