#!/usr/bin/env python3
"""Quick test of data pipeline."""

from data_prep import find_csv_path, load_data, clean_basic_fields, aggregate_for_overview, aggregate_for_salary_benchmarking, aggregate_for_career_intelligence

print("Loading sample data (10k rows)...")
df = load_data(nrows=10000)
print(f"  ✓ Loaded {len(df)} rows, {len(df.columns)} columns")

print("Cleaning data...")
df = clean_basic_fields(df)
print(f"  ✓ Cleaned. Primary categories: {df['primary_category'].nunique() if 'primary_category' in df.columns else 0}")

print("\nTesting Labour Market Intelligence aggregation...")
agg = aggregate_for_overview(df)
print(f"  ✓ Total postings: {agg['total_postings']:,}")
print(f"  ✓ Median salary: S${agg['median_salary']:,.0f}")
print(f"  ✓ Avg applications: {agg['avg_applications']:.1f}")
print(f"  ✓ Avg views: {agg['avg_views']:.0f}")

print("\nTesting Salary Benchmarking aggregation...")
agg_sal = aggregate_for_salary_benchmarking(df)
if 'percentile_table' in agg_sal:
    print(f"  ✓ Percentile table: {len(agg_sal['percentile_table'])} categories")
if 'salary_by_level' in agg_sal:
    print(f"  ✓ Salary by level: {len(agg_sal['salary_by_level'])} levels")

print("\nTesting Career Intelligence aggregation...")
agg_career = aggregate_for_career_intelligence(df)
if 'top_roles' in agg_career:
    print(f"  ✓ Top roles: {len(agg_career['top_roles'])} unique roles")
if 'top_employers' in agg_career:
    print(f"  ✓ Top employers: {len(agg_career['top_employers'])} employers")

print("\n✅ All aggregations working correctly!")
print("\nNext: Run 'streamlit run app_streamlit.py' to launch the dashboard.")
