"""Data preparation helpers for SGJobData.csv

This module provides small, import-safe helpers to locate and load the CSV,
clean basic fields, and produce aggregated datasets for the dashboard.

It intentionally delays heavy imports (pandas) until functions are called so the
module can be syntax-checked without requiring all packages installed.
"""
from typing import Optional, Tuple
import os
import json

CANDIDATE_PATHS = [
    r"\\wsl.localhost\Ubuntu\home\dsai\Projects\SGJobData.csv",
    '/home/dsai/Projects/SGJobData.csv',
    'SGJobData.csv'
]


def find_csv_path() -> Optional[str]:
    """Return the first existing path for SGJobData.csv or None."""
    for p in CANDIDATE_PATHS:
        try:
            if os.path.exists(p):
                return p
        except Exception:
            continue
    return None


def load_data(path: Optional[str] = None, nrows: Optional[int] = None):
    """Load CSV into a pandas DataFrame.

    - If pandas is not installed, raises ImportError with install hint.
    - Pass `nrows` to load a sample for quick dev.
    """
    if path is None:
        path = find_csv_path()
    if path is None:
        raise FileNotFoundError('SGJobData.csv not found in expected locations')

    try:
        import pandas as pd
    except Exception as e:
        raise ImportError('pandas is required to load the full dataset. Install with `pip install pandas`.')

    df = pd.read_csv(path, low_memory=False, nrows=nrows)
    return df


def clean_basic_fields(df):
    """Apply minimal cleaning and add derived fields used by the dashboard.

    - Parse date columns (if present).
    - Normalize salary fields to numeric and compute `salary_mid`.
    - Explode `categories` JSON-ish field into a single string `primary_category`.

    The function mutates and returns the DataFrame.
    """
    # local import to avoid top-level dependency
    import pandas as pd
    # Dates
    for col in ['metadata_newPostingDate', 'metadata_originalPostingDate', 'metadata_expiryDate']:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors='coerce')
    if 'metadata_newPostingDate' in df.columns:
        df['posting_month'] = df['metadata_newPostingDate'].dt.to_period('M')

    # Salary cleaning helper
    def to_num(x):
        try:
            if pd.isna(x):
                return pd.NA
            s = str(x).replace(',', '').replace('$', '').strip()
            if s == '' or s.lower() in ['none', 'nan', 'null']:
                return pd.NA
            return float(s)
        except Exception:
            return pd.NA

    for col in ['salary_minimum', 'salary_maximum', 'average_salary']:
        if col in df.columns:
            df[col] = df[col].apply(to_num)

    # salary_mid
    if 'salary_minimum' in df.columns and 'salary_maximum' in df.columns:
        df['salary_mid'] = df[['salary_minimum', 'salary_maximum']].mean(axis=1)
    if 'salary_mid' not in df.columns and 'average_salary' in df.columns:
        df['salary_mid'] = df['average_salary']

    # categories: attempt to parse first item as primary
    def extract_primary(cat):
        try:
            if pd.isna(cat):
                return pd.NA
            # Some rows are JSON-like lists of dicts
            if isinstance(cat, str) and cat.strip().startswith('['):
                arr = json.loads(cat)
                if isinstance(arr, list) and len(arr) > 0 and isinstance(arr[0], dict):
                    return arr[0].get('category')
            return str(cat)
        except Exception:
            return str(cat)

    if 'categories' in df.columns:
        df['primary_category'] = df['categories'].apply(extract_primary)

    # standardize postedCompany_name
    if 'postedCompany_name' in df.columns:
        df['postedCompany_name'] = df['postedCompany_name'].astype(str).str.strip().str.upper()

    return df


def aggregate_for_overview(df):
    """Return aggregations for the Labour Market Intelligence tab.

    Returns a dict with:
      - timeseries: postings per month (pandas Series)
      - top_categories: Series of top categories
      - heatmap_data: pivot table of category x month postings
      - kpi: dict of key metrics
    """
    import pandas as pd
    out = {}

    # KPIs
    out['total_postings'] = len(df)
    out['avg_applications'] = df['metadata_totalNumberJobApplication'].mean() if 'metadata_totalNumberJobApplication' in df.columns else 0
    out['avg_views'] = df['metadata_totalNumberOfView'].mean() if 'metadata_totalNumberOfView' in df.columns else 0
    out['median_salary'] = df['salary_mid'].median() if 'salary_mid' in df.columns else 0
    out['avg_vacancies'] = df['numberOfVacancies'].mean() if 'numberOfVacancies' in df.columns else 0

    # Time series
    if 'posting_month' in df.columns:
        ts = df.groupby('posting_month').size().sort_index()
        ts.index = ts.index.astype(str)  # convert Period to string for plotting
        out['timeseries'] = ts

    # Top categories
    if 'primary_category' in df.columns:
        top = df['primary_category'].value_counts().head(15)
        out['top_categories'] = top

    # Heatmap: category x month
    if 'primary_category' in df.columns and 'posting_month' in df.columns:
        heatmap = df.groupby(['posting_month', 'primary_category']).size().unstack(fill_value=0)
        heatmap.index = heatmap.index.astype(str)
        # keep top 12 categories for readability
        top_cats = df['primary_category'].value_counts().head(12).index
        heatmap = heatmap[[c for c in top_cats if c in heatmap.columns]]
        out['heatmap_data'] = heatmap

    # Employment type breakdown
    if 'employmentTypes' in df.columns:
        empl_types = df['employmentTypes'].value_counts().head(10)
        out['employment_types'] = empl_types

    return out


def aggregate_for_salary_benchmarking(df):
    """Return aggregations for the Salary Benchmarking tab.

    Returns a dict with:
      - percentile_table: salary percentiles by role/category
      - salary_by_level: grouped salary stats by seniority
      - salary_scatter_data: df for scatter (experience vs salary)
    """
    import pandas as pd
    out = {}

    if 'primary_category' in df.columns and 'salary_mid' in df.columns:
        percentiles = df.groupby('primary_category')['salary_mid'].quantile([0.1, 0.25, 0.5, 0.75, 0.9]).unstack()
        percentiles.columns = ['10%', '25%', '50%', '75%', '90%']
        percentiles['Count'] = df.groupby('primary_category').size()
        out['percentile_table'] = percentiles.round(0).astype('int64')

    if 'positionLevels' in df.columns and 'salary_mid' in df.columns:
        salary_by_level = df.groupby('positionLevels')['salary_mid'].agg(['mean', 'median', 'min', 'max', 'count']).round(0).astype('int64')
        out['salary_by_level'] = salary_by_level

    # Scatter data
    if 'minimumYearsExperience' in df.columns and 'salary_mid' in df.columns:
        scatter = df[['minimumYearsExperience', 'salary_mid', 'primary_category']].dropna(subset=['salary_mid'])
        scatter = scatter[scatter['salary_mid'] > 0]
        scatter = scatter[scatter['minimumYearsExperience'] <= 50]  # filter outliers
        out['salary_scatter_data'] = scatter

    return out


def aggregate_for_career_intelligence(df):
    """Return aggregations for the Career Intelligence tab.

    Returns a dict with:
      - top_roles: demand by title
      - role_profiles: profile data per role (demand, salary, exp)
      - top_employers: companies by postings
    """
    import pandas as pd
    out = {}

    if 'title' in df.columns:
        top_roles = df['title'].value_counts().head(20)
        out['top_roles'] = top_roles

    if 'postedCompany_name' in df.columns:
        top_employers = df['postedCompany_name'].value_counts().head(20)
        out['top_employers'] = top_employers

    # Role profiles: for each top role, compute median salary, avg experience, count
    if 'title' in df.columns and 'salary_mid' in df.columns and 'minimumYearsExperience' in df.columns:
        top_titles = df['title'].value_counts().head(10).index
        profiles = []
        for title in top_titles:
            subset = df[df['title'] == title]
            profiles.append({
                'Role': title,
                'Postings': len(subset),
                'Median Salary': subset['salary_mid'].median(),
                'Avg Experience': subset['minimumYearsExperience'].mean(),
                'Employment Type': subset['employmentTypes'].mode()[0] if len(subset) > 0 else 'N/A'
            })
        out['role_profiles'] = pd.DataFrame(profiles)

    return out
