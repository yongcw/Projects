# SG Job Market Dashboard

An interactive Streamlit dashboard providing labour market intelligence, salary benchmarking, and career guidance for Singapore's job market using 200,000+ job postings.

## 🎯 Three Business Objectives

1. **📊 Labour Market Intelligence & Forecasting** — Workforce planning, demand trends, policy insights
2. **💰 Salary Benchmarking & Hiring Optimization** — Competitive salaries, hiring strategy, budget optimization  
3. **🎯 Career Intelligence & Job Matching** — Role demand, career guidance, employer insights

## 🚀 Quick Start

### Option 1: Run Locally

```bash
# Clone repository
git clone https://github.com/YOUR_USERNAME/sg-job-market-dashboard.git
cd sg-job-market-dashboard

# Install dependencies
pip install -r requirements.txt

# Run dashboard
streamlit run app_streamlit.py
```

Open browser to `http://localhost:8501`

### Option 2: Deploy to Streamlit Cloud (Recommended)

1. Fork this repository on GitHub
2. Go to [Streamlit Cloud](https://streamlit.io/cloud)
3. Click "New app" and select this repository
4. Set main file path to `app_streamlit.py`
5. Deploy!

**Live Dashboard:** https://sg-job-market-dashboard.streamlit.app/

## 📋 Three PDF Reports

Download the comprehensive business objective reports:

- [1_Labour_Market_Intelligence.pdf](./1_Labour_Market_Intelligence.pdf) — For policy makers and government agencies
- [2_Salary_Benchmarking_Hiring.pdf](./2_Salary_Benchmarking_Hiring.pdf) — For HR and recruitment teams
- [3_Career_Intelligence_Matching.pdf](./3_Career_Intelligence_Matching.pdf) — For job seekers and educators

## 📊 Dashboard Features

### Labour Market Intelligence Tab
- KPI metrics: total postings, applications, views, median salary, vacancies
- Time series chart: posting trends by month
- Heatmap: demand by category and month
- Top categories and employment type breakdown

### Salary Benchmarking Tab
- Percentile tables: salary ranges by job category
- Salary by seniority level breakdown
- Scatter plot: salary vs. experience correlation
- Posting volume indicators

### Career Intelligence Tab
- Top 20 in-demand roles leaderboard
- Top 20 employers ranking
- Detailed role profiles: demand, salary, experience, employment type

## 📂 File Structure

```
sg-job-market-dashboard/
├── app_streamlit.py           # Main Streamlit application
├── data_prep.py               # Data loading and cleaning pipeline
├── report_generator.py        # PDF report generation
├── requirements.txt           # Python dependencies
├── .gitignore                 # Git ignore file
├── README.md                  # This file
├── 1_Labour_Market_Intelligence.pdf
├── 2_Salary_Benchmarking_Hiring.pdf
├── 3_Career_Intelligence_Matching.pdf
└── SGJobData.csv              # Data source (not tracked in git)
```

## 🔧 Installation

### Requirements
- Python 3.7+
- Pip or Conda

### Dependencies
```bash
pip install -r requirements.txt
```

Includes:
- streamlit >= 1.28.0
- pandas >= 1.5.0
- plotly >= 5.14.0
- reportlab >= 4.0.0

## 📊 Data Source

**SGJobData.csv** — 200,000+ Singapore job postings

**Fields:**
- Job categories (IT, Finance, Engineering, Sales, etc.)
- Employment types (Permanent, Contract, Part-time, etc.)
- Salary ranges and averages
- Company names and recruiters
- Posting dates and expiry
- Experience requirements
- Engagement metrics (applications, views)

## 🎨 Dashboard Usage

1. **Select Sample Size** (sidebar): Choose 10k-100k rows for faster loading or full dataset for comprehensive analysis
2. **View Tabs**: Switch between Labour Market Intelligence, Salary Benchmarking, and Career Intelligence
3. **Interactive Charts**: Hover, zoom, pan on Plotly charts; right-click to export as PNG

## 📈 Use Cases

### Government & Policy Makers
- Forecast workforce demand by sector
- Align education and training programs
- Support economic policy decisions

### HR & Recruitment Teams
- Set competitive salary offers
- Benchmark salaries against market
- Optimize hiring budgets and timelines

### Job Seekers & Educators
- Identify high-demand career paths
- Research salary expectations
- Explore leading employers

## 🚀 Deployment Options

### Streamlit Cloud (Recommended - Free)
- Automatic deployment from GitHub
- Built-in scaling and authentication
- Perfect for Streamlit apps
- **[Deploy Now](https://streamlit.io/cloud)**

### Alternative Hosting
- **Heroku** — Traditional web hosting (paid)
- **AWS/Azure/GCP** — Full cloud infrastructure (pay-per-use)
- **Railway.app** — Simple deployment (free tier)
- **Render** — Modern cloud platform (free tier)

## 📝 Development

### Running Tests
```bash
python test_simple.py  # Test data pipeline
```

### Regenerating PDFs
```bash
python report_generator.py  # Create/update PDF reports
```

### Data Pipeline
The `data_prep.py` module handles:
1. **Loading**: Read SGJobData.csv with fallback paths
2. **Cleaning**: Parse dates, normalize names, extract categories
3. **Transforming**: Compute derived fields (salary_mid, primary_category)
4. **Aggregating**: Generate time series, percentiles, rankings

## 📞 Support

- **Documentation**: See [README.md](./README.md) for detailed usage
- **Issues**: Report bugs via GitHub Issues
- **Contributions**: Submit pull requests for improvements

## 📄 License

This project is open source. Please cite the data source if republishing.

---

**Version:** 2.0  
**Last Updated:** February 2026  
**Author:** Data Science Team  

**Hosted on:** [Streamlit Cloud](https://streamlit.io/cloud)  
**Repository:** https://github.com/YOUR_USERNAME/sg-job-market-dashboard
