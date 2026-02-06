# SG Job Market Dashboard

A comprehensive, interactive Streamlit dashboard for labour market intelligence, salary benchmarking, and career guidance using Singapore job posting data.

## Overview

This dashboard serves three business objectives:

1. **Labour Market Intelligence & Forecasting** — Job demand trends, hiring patterns, and workforce planning insights
2. **Salary Benchmarking & Hiring Optimization** — Market salary ranges, percentiles, and competitive hiring insights
3. **Career Intelligence & Job Matching** — High-demand roles, salary ranges, and career guidance

## Quick Start

### 1. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

Or install individually:
```bash
python -m pip install streamlit pandas plotly
```

### 2. Run the Dashboard

```bash
python -m streamlit run app_streamlit.py
```

The app will open in your browser at `http://localhost:8501` by default.

### 3. Load Data

- **Default:** Loads a 50,000-row sample for quick exploration
- **Settings sidebar:** Choose from 10k, 25k, 50k, 100k samples, or load the full dataset (requires more memory/time)

## Dashboard Tabs

### 📊 Labour Market Intelligence

Key metrics and visualizations:
- **KPI Cards:** Total postings, avg applications, avg views, median salary, avg vacancies
- **Time Series:** Job postings trend by month
- **Heatmap:** Demand by category × month (top 12 categories)
- **Top Categories:** Bar chart of top 15 job categories
- **Employment Type:** Distribution of permanent, full-time, contract, etc.

Use this tab to:
- Identify hiring trends and seasonality
- Spot emerging high-demand sectors
- Support workforce planning decisions

### 💰 Salary Benchmarking

Salary analysis and market comparisons:
- **Percentile Table:** Salary ranges (10th, 25th, 50th, 75th, 90th percentile) by category
- **Salary by Level:** Salary stats grouped by seniority (Executive, Manager, etc.)
- **Scatter Plot:** Salary vs. required experience (colored by category)

Use this tab to:
- Set competitive salary ranges
- Compare your offers to market medians
- Understand salary progression by experience level

### 🎯 Career Intelligence

Role demand and career insights:
- **Top In-Demand Roles:** Top 20 job titles by posting count
- **Top Employers:** Companies with most postings
- **Role Profiles:** Demand, median salary, avg experience, employment type for top 10 roles

Use this tab to:
- Identify high-demand careers
- Understand market requirements for target roles
- Explore leading employers and hiring volumes

## Files

- `app_streamlit.py` — Main dashboard application
- `data_prep.py` — Data loading, cleaning, and aggregation functions
- `requirements.txt` — Python package dependencies
- `dashboard_spec.md` — Detailed visual specification and design notes
- `test_simple.py` — Quick validation test for the data pipeline

## Data Source

- **File:** `SGJobData.csv` (located in the same directory)
- **Size:** ~200k+ job postings from Singapore
- **Fields:** Job categories, employment types, dates, salaries, company names, experience requirements, and engagement metrics

## Data Pipeline

The `data_prep.py` module provides:

1. **CSV Loading:** Locates and loads SGJobData.csv with fallback paths
2. **Field Cleaning:**
   - Parse dates (posting, expiry)
   - Convert salary fields to numeric, compute `salary_mid`
   - Extract primary job category from JSON-like arrays
   - Normalize company names
3. **Aggregations:**
   - Time series by posting month
   - Percentiles and distributions by role/category/level
   - Top roles, employers, and categories

## Example Usage

```python
from data_prep import load_data, clean_basic_fields, aggregate_for_overview

df = load_data(nrows=50000)
df = clean_basic_fields(df)
agg = aggregate_for_overview(df)

print(f"Total postings: {agg['total_postings']}")
print(f"Median salary: S${agg['median_salary']:,.0f}")
print(f"Top category: {agg['top_categories'].index[0]}")
```

## Performance Notes

- **Sample loads (10k–100k rows):** ~2–10 seconds
- **Full dataset (200k rows):** ~30–60 seconds (depends on system RAM)
- **Streamlit caching:** Data and aggregations are cached in-memory; select a sample size once and refresh charts

## Next Steps

- Add forecasting overlay (Prophet/ARIMA) to time series
- Export benchmark tables to CSV/PDF for HR teams
- Implement role search and fuzzy matching for career intelligence
- Add filters (date range, company, category, level) to all tabs
- Deploy to Streamlit Cloud for online access

---

**Version:** 1.0 | **Last Updated:** February 2026
