# SG Job Market Dashboard — Complete Deliverables

## 📋 Three Comprehensive PDF Reports

Each report includes the business objective, target users, value proposition, and related dashboard features.

### 1. 1_Labour_Market_Intelligence.pdf (6.2 KB)
**Contents:**
- Labour Market Intelligence & Forecasting objective
- Target users: Government agencies, economic planners, workforce boards, enterprises
- Value proposition and key benefits
- Dashboard tab details: KPI cards, time series, heatmap, category charts
- Use cases: Workforce planning, policy analysis, sector forecasting
- Key metrics and data available

**Primary Audience:** Government, policy makers, HR strategists

---

### 2. 2_Salary_Benchmarking_Hiring.pdf (5.7 KB)
**Contents:**
- Salary Benchmarking & Hiring Optimization objective
- Target users: HR teams, recruiters, talent acquisition managers, consultancies
- Value proposition and key benefits
- Dashboard tab details: Percentile tables, salary by level, scatter plots, volume indicators
- Use cases: Salary setting, equity analysis, negotiation strategy, budget forecasting
- Key metrics and analytics

**Primary Audience:** HR teams, recruiters, talent acquisition professionals

---

### 3. 3_Career_Intelligence_Matching.pdf (6.1 KB)
**Contents:**
- Career Intelligence & Job Matching objective
- Target users: Job seekers, graduates, mid-career professionals, educational institutions
- Value proposition and key benefits
- Dashboard tab details: Role leaderboards, employer rankings, role profiles
- Use cases: Career exploration, salary research, employer analysis, education planning
- Role profile examples and insights

**Primary Audience:** Job seekers, career advisors, educational institutions

---

## 🎯 Key Metrics by Report

### Report 1: Labour Market Intelligence
- Total Job Postings, Avg Applications, Avg Views
- Median Salary, Avg Vacancies
- Time series trends, category heatmaps, top roles
- Employment type distribution
- Seasonality and demand forecasting

### Report 2: Salary Benchmarking
- Salary percentiles (10/25/50/75/90) by category
- Salary by seniority level
- Salary vs. experience correlation
- Posting volume indicators
- Time-to-hire proxies

### Report 3: Career Intelligence
- Top 20 in-demand roles
- Top 20 employers by hiring volume
- Role profiles: demand, median salary, required experience, employment type
- Role trend analysis
- Career path insights

---

## 📂 File Inventory

| File | Purpose | Type |
|------|---------|------|
| `1_Labour_Market_Intelligence.pdf` | Business objective + dashboard features | PDF |
| `2_Salary_Benchmarking_Hiring.pdf` | Business objective + dashboard features | PDF |
| `3_Career_Intelligence_Matching.pdf` | Business objective + dashboard features | PDF |
| `app_streamlit.py` | Interactive dashboard (3 tabs) | Python |
| `data_prep.py` | Data loading, cleaning, aggregations | Python |
| `report_generator.py` | PDF generation script | Python |
| `requirements.txt` | Python dependencies (reportlab added) | TXT |
| `README.md` | Full documentation | Markdown |

---

## 🚀 Quick Start

```bash
# Install dependencies (includes reportlab for PDF generation)
python -m pip install -r requirements.txt

# Run the interactive dashboard
python -m streamlit run app_streamlit.py

# Regenerate PDFs (optional)
python report_generator.py
```

The dashboard will open at `http://localhost:8501`.

---

## 📊 Data Source

**File:** `SGJobData.csv` (200,000+ Singapore job postings)

**Fields:** Categories, employment types, salary ranges, company names, dates, experience requirements, engagement metrics

---

## 📋 Distribution Guide

- **PDF 1 (Labour Market Intelligence):** Share with government, policy makers, strategic planners
- **PDF 2 (Salary Benchmarking):** Share with HR, recruitment, compensation teams
- **PDF 3 (Career Intelligence):** Share with job seekers, graduates, educational institutions

---

**Generated:** February 2026  
**Version:** 2.0  
**Format:** 3 Separate PDFs (One per Business Objective)
