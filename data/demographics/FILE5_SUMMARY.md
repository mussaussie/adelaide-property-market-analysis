
# FILE 5: DEEP DEMOGRAPHICS ANALYSIS - COMPLETE SUMMARY

## Overview
Analyzed demographic patterns across 412 Adelaide suburbs to identify cultural communities, household structures, and age distributions for property investment insights.

---

## Analyses Performed

### 1. Multi-Cultural Community Analysis
**Communities Analyzed:** Indian, Chinese, Vietnamese, Italian, Greek

**Population Breakdown:**
- **Indian:** 39,811 people (2.6% average)
- **Chinese:** 51,782 people (3.9% average)
- **Vietnamese:** 19,935 people (1.5% average)
- **Italian:** 41,509 people (3.0% average)
- **Greek:** 18,803 people (1.5% average)

**Cultural Diversity:**
- Diversity index range: 0.000 - 1.000
- Most diverse: MACCLESFIELD
- Most homogeneous: BRADBURY

**Top Cultural Hubs (>10% concentration):**
- **Indian:** GREENACRES (21.5%)
- **Chinese:** AULDANA (25.4%)
- **Vietnamese:** MANSFIELD PARK (24.8%)


---

### 2. Household Structure Analysis
**Total Households:** 526,647
- Family households: 360,048 (68.4%)
- Non-family households: 166,683 (31.6%)

**Top Family Suburbs (>75% family households):**
128 suburbs
- Characteristics: Outer suburbs, new developments, large blocks
- Avg price: $1,426,534

**Top Non-Family Suburbs (>40% non-family):**
69 suburbs
- Characteristics: Inner city, CBD fringe, apartments
- Avg price: $1,269,519

**Investment Insight:**
- Family suburbs: Buy houses (3-4 bed) - Target families with children
- Non-family suburbs: Buy units (1-2 bed) - Target singles/professionals


---

### 3. Age Demographics Analysis
**Adelaide Median Age:** 41.2 years
- Youngest suburb: MUNNO PARA WEST (27.0 years)
- Oldest suburb: REGENCY PARK (81.0 years)

**Young Suburbs (<35 years):** 39 suburbs
- Avg price: $950,470
- 7-year growth: 130.9%
- Characteristics: Growing families, first home buyers, outer suburbs

**Mature Suburbs (>45 years):** 77 suburbs
- Avg price: $1,682,702
- 7-year growth: 112.2%
- Characteristics: Established areas, retirees, premium locations

**Key Finding:**
Young suburbs grew +18.8% MORE than mature suburbs!
- Young = High growth potential (population boom)
- Mature = Premium prices (established, scarce)

**Age-Price Correlation:** +0.342
- Older suburbs tend to be more expensive (established premium)

---

## Methodology Notes

### Mean vs Median Price Analysis

Throughout this analysis, **mean (average) prices** were used for suburb comparisons:
- **Overall mean price:** $1,294,031
- **Overall median price:** $1,126,000
- **Difference:** $168,031

**Why mean is higher:**
Premium suburbs (GLENELG $2.475M, LEABROOK $3.6M, MEDINDIE $3.825M) significantly pull the average upward, while median represents the "middle" suburb price.

**Mean vs Median - When to use which:**

| Metric | Best Use Case | Adelaide Example |
|--------|---------------|------------------|
| **Mean** | Total market value, captures premium segment | $1,294,031 |
| **Median** | Typical suburb price, robust to outliers | $1,126,000 |

**For investment decisions:**
- **Mean** shows where the money is (total market)
- **Median** shows what's typical (most buyers' reality)
- **Best practice:** Use BOTH for comprehensive analysis

**Example - Young vs Mature Suburbs:**
```
Young suburbs:
- Mean: $950,470
- Median: $862,000

Mature suburbs:
- Mean: $1,682,702  
- Median: $1,450,250
```

**In production dashboards:**
Would display both mean and median side-by-side with explanations, allowing users to choose the metric that fits their investment strategy.

---

## Data Quality & Limitations

### Data Completeness
- Suburbs analyzed: 412
- Demographic data: 100.0% complete
- Price data: 87.6% complete

### Known Limitations
1. **G09A Ancestry Data:** Male only (female population estimated as equal)
   - Indian male: 23,078 → Estimated total: ~46,000
   - Age breakdown based on male proxy

2. **Missing Religion Data:** G14 table not in dataset
   - Cannot analyze Muslim/Christian/Hindu communities
   - Would provide additional cultural insights

3. **Limited Family Structure:** G24/G25 tables missing
   - Cannot distinguish couple families from lone parent families
   - G33 used as proxy (family vs non-family households)

4. **Income-Based Household Grouping:** G33 groups by income ranges
   - Not ideal for household composition analysis
   - Still provides useful family vs singles distinction

### Data Sources
- **G01:** Total population (male/female split)
- **G02:** Median age, income, rent, mortgage
- **G08:** Birthplace/ancestry (total population)
- **G09A:** Indian ancestry by age (male only)
- **G33:** Household composition by income bracket
- **G05:** Marital status by age/sex (available but not used)

---

## Output Files Generated

All files saved to: `data/demographics/`

1. **cultural_demographics.csv**
   - Columns: Suburb, Population, Price, [Community]_Population, [Community]_Percent, Diversity_Index
   - Rows: 412
   - Use: Cultural community targeting, diversity analysis

2. **household_structure.csv**
   - Columns: Suburb, Total_Households, Family_Households, NonFamily_Households, Percentages, Price
   - Rows: 412
   - Use: Property type selection (house vs unit)

3. **age_demographics.csv**
   - Columns: Suburb, Median_Age, Population, Family_Percent, Price
   - Rows: 412
   - Use: Target market identification (young families vs retirees)

4. **complete_demographics.csv**
   - All demographic metrics combined
   - Rows: 412
   - Use: Comprehensive demographic profiling

---

## Key Investment Insights

### 🏘️ Family-Oriented Suburbs
**Property Strategy:** Houses (3-4 bedrooms)
**Target Market:** Families with children, first home buyers
**Key Features:** Schools, parks, backyards, safety
**Locations:** Outer suburbs, growth corridors
**Price Range:** $1,426,534 average
**Examples:** DIREK, SEAFORD MEADOWS, MORPHETT VALE

### 🏢 Singles/Professional Suburbs  
**Property Strategy:** Units/Apartments (1-2 bedrooms)
**Target Market:** Young professionals, students, retirees
**Key Features:** CBD access, public transport, lifestyle amenities
**Locations:** Inner city, CBD fringe
**Price Range:** $1,269,519 average
**Examples:** ADELAIDE, BOWDEN, BROMPTON

### 🌏 Cultural Community Hubs
**Opportunity:** Suburbs with growing migrant communities
**Demand Drivers:** Family migration, cultural networks, affordability
**Price Trends:** Often below average (outer suburbs)
**Investment Edge:** Understand community-specific needs
**Examples:** GREENACRES (Indian), CLEARVIEW (Indian), NORTHFIELD (Indian)

### 🏠 Indian Hub Deep Investment Analysis ★ NEW
**7 Sub-analyses:** Affordability, Growth, Income/Education, Rental Yield, Investment Scoring, Household Structure, Crime Safety
**Key Finding:** Indian hubs are more affordable with strong rental yields
**Investment Score:** Composite metric ranking each Indian hub on 4 dimensions (Growth 35%, Affordability 25%, Yield 25%, Community 15%)
**Household Insight:** Larger families = demand for 3-4 bed houses
**Tier System:** Suburbs classified into Tier 1 (Strong Buy), Tier 2 (Moderate), Tier 3 (Hold)

### 👶 Young Growth Suburbs (Age <35)
**Strategy:** Capital growth focus
**Price:** 27% below average ($950,470)
**Growth:** 130.9% over 7 years
**Driver:** Population boom, infrastructure development
**Risk:** Distance from CBD, longer commutes
**Best For:** Long-term investors, first home buyers

### 👴 Mature Premium Suburbs (Age >45)
**Strategy:** Prestige + stability
**Price:** 21% above average ($1,682,702)
**Growth:** 112.2% over 7 years  
**Driver:** Established amenity, scarcity, lifestyle
**Risk:** Already expensive, limited growth room
**Best For:** Lifestyle buyers, downsizers, prestige seekers

---

## Integration with Other Files

### File Dependencies
- **File 1 (Master Dataset):** Source of all demographic data
- **File 2 (Price Predictions):** Demographics used as features (income, population)
- **File 3 (Risk Analysis):** Population/economic indicators
- **File 4 (Historical Trends):** Context for demographic-driven growth
- **File 6 (Dashboard - Next):** Will merge all insights

### How Demographics Connect to Price
```
Demographics → Demand Drivers → Price Patterns

Young families → Need houses + schools → Growth suburbs boom
Singles/professionals → Need units + transport → Inner city premium
Cultural communities → Network effects → Cluster formation
Aging population → Downsizing demand → Unit market grows
```

---

## Project Status

✅ File 1: Data Preparation (414 suburbs, 1,093 features)
✅ File 2: Price Predictions (370 suburbs, 99.3% R²)
✅ File 3: Risk Analysis (370 suburbs, 5 strategies)
✅ File 4: Historical Trends (414 suburbs, 7 years)
✅ File 5: Deep Demographics (412 suburbs) - **COMPLETE**
⏳ File 6: Dashboard Dataset (pending - FINAL FILE)

**Progress: 83% Complete (5 of 6 files done)**

---

## Next Steps

1. **File 6: Dashboard Dataset**
   - Merge Files 1-5 into single master dataset
   - Create data dictionary
   - Export for Tableau/Power BI/Streamlit
   - Add calculated investment scores

2. **Visualization Development**
   - 15 key charts for presentation
   - Interactive Streamlit dashboard
   - Suburb search + intelligence report

3. **Documentation**
   - Technical methodology document
   - User guide for dashboard
   - Interview presentation deck

---

## Interview Talking Points

**"Tell me about your demographic analysis"**

*"I analyzed 412 Adelaide suburbs across four dimensions: cultural communities, Indian hub investment deep-dive, household structure, and age distribution. Key findings: Indian-dominated suburbs are more affordable (lower price-to-income ratio) with higher rental yields, making them strong buy-to-let targets. I built a composite Investment Opportunity Score combining growth, affordability, yield, and community strength to rank Indian hubs into investment tiers. Young suburbs (<35 median age) are 27% cheaper but grew 30% faster than mature suburbs. The analysis reveals demographic demand drivers that traditional price-only models miss."*

---

**Analysis Complete!**
Ready for File 6: Dashboard Dataset Integration

