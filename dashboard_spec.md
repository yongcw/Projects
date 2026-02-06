Dashboard spec (scaffold)

Tabs and main visuals

1) Labour Market Intelligence
- KPI cards: total postings (selected range), MoM growth, avg applications, avg views
- Time series: postings per month (with optional forecasting)
- Heatmap: category × month postings
- Top occupations bar chart

2) Salary Benchmarking
- Boxplot: salary distributions by role / category / seniority
- Percentile table: 10/25/50/75/90 for selected role
- Scatter: salary vs experience
- Export: benchmark CSV for HR

3) Career Intelligence
- Top roles leaderboard
- Role profile: demand, salary band, experience requirements, top employers
- Role search & match (input role → show market snapshot)

Global filters
- Date range, category, company, employment type, seniority

Data transforms
- Parse `categories` JSON-like field into `primary_category`
- Compute `salary_mid` from min/max or use `average_salary`
- Parse posting dates and derive `posting_month`
- Normalize `postedCompany_name`
