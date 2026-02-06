"""Streamlit dashboard for SG Job Market Analysis.

Run with:
    streamlit run app_streamlit.py

Implements three business objective tabs:
- Labour Market Intelligence: demand trends, hiring patterns, salary trends
- Salary Benchmarking: salary ranges, percentiles, role comparisons
- Career Intelligence: top roles, role profiles, demand insights
"""
import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta

from data_prep import find_csv_path, load_data, clean_basic_fields, aggregate_for_overview, aggregate_for_salary_benchmarking, aggregate_for_career_intelligence

st.set_page_config(layout='wide', page_title='SG Job Market Dashboard')

st.title('🇸🇬 Singapore Job Market Dashboard')
st.markdown('_Data-driven labour market intelligence for workforce planning, salary benchmarking, and career guidance._')

with st.sidebar:
    st.header('⚙️ Settings')
    csv_path = find_csv_path()
    st.markdown('**Data file:**\n' + (csv_path if csv_path else '❌ Not found'))
    
    st.subheader('Data Load')
    sample_size = st.selectbox('Sample size', [10000, 25000, 50000, 100000, None], format_func=lambda x: f'{x:,} rows' if x else 'Full dataset')
    
    if sample_size is None:
        st.warning('⚠️ Full dataset may be slow. Consider starting with a sample.')

# Load and clean data
@st.cache_data
def get_data(nrows):
    try:
        df = load_data(nrows=nrows)
        df = clean_basic_fields(df)
        return df
    except Exception as e:
        st.error(f'Could not load data: {e}')
        return None

df = get_data(sample_size)
if df is None:
    st.stop()

# === TABS ===
tab1, tab2, tab3 = st.tabs(['📊 Labour Market Intelligence', '💰 Salary Benchmarking', '🎯 Career Intelligence'])

# ============ TAB 1: LABOUR MARKET INTELLIGENCE ============
with tab1:
    st.header('Labour Market Intelligence & Forecasting')
    st.markdown('_Insights on job demand, hiring patterns, salary trends, and workforce planning indicators._')
    
    agg = aggregate_for_overview(df)
    
    # KPI Row
    kpi_col1, kpi_col2, kpi_col3, kpi_col4, kpi_col5 = st.columns(5)
    with kpi_col1:
        st.metric('Total Postings', f'{agg["total_postings"]:,}')
    with kpi_col2:
        st.metric('Avg Applications', f'{agg["avg_applications"]:.1f}')
    with kpi_col3:
        st.metric('Avg Views', f'{agg["avg_views"]:.0f}')
    with kpi_col4:
        st.metric('Median Salary', f'S${agg["median_salary"]:,.0f}')
    with kpi_col5:
        st.metric('Avg Vacancies', f'{agg["avg_vacancies"]:.1f}')
    
    st.divider()
    
    # Time series
    if 'timeseries' in agg:
        st.subheader('Job Postings Over Time')
        fig_ts = go.Figure()
        fig_ts.add_trace(go.Scatter(
            x=agg['timeseries'].index,
            y=agg['timeseries'].values,
            mode='lines+markers',
            name='Postings',
            line=dict(color='#1f77b4', width=3)
        ))
        fig_ts.update_layout(
            xaxis_title='Month',
            yaxis_title='Number of Postings',
            hovermode='x unified',
            height=400
        )
        st.plotly_chart(fig_ts, use_container_width=True)
    
    st.divider()
    
    # Heatmap and categories side-by-side
    col_heat, col_top = st.columns([2, 1])
    
    with col_heat:
        if 'heatmap_data' in agg:
            st.subheader('Demand Heatmap: Category × Month')
            fig_heat = go.Figure(data=go.Heatmap(
                z=agg['heatmap_data'].values,
                x=agg['heatmap_data'].columns,
                y=agg['heatmap_data'].index,
                colorscale='Viridis'
            ))
            fig_heat.update_layout(height=500)
            st.plotly_chart(fig_heat, use_container_width=True)
    
    with col_top:
        if 'top_categories' in agg:
            st.subheader('Top Categories')
            fig_bar = go.Figure()
            fig_bar.add_trace(go.Bar(
                y=agg['top_categories'].index,
                x=agg['top_categories'].values,
                orientation='h',
                marker=dict(color='#2ca02c')
            ))
            fig_bar.update_layout(height=500, yaxis={'categoryorder': 'total ascending'})
            st.plotly_chart(fig_bar, use_container_width=True)
    
    st.divider()
    
    # Employment type breakdown
    if 'employment_types' in agg:
        st.subheader('Employment Type Distribution')
        fig_empl = go.Figure()
        fig_empl.add_trace(go.Pie(
            labels=agg['employment_types'].index,
            values=agg['employment_types'].values,
            hole=0.3
        ))
        fig_empl.update_layout(height=400)
        st.plotly_chart(fig_empl, use_container_width=True)

# ============ TAB 2: SALARY BENCHMARKING ============
with tab2:
    st.header('Salary Benchmarking & Hiring Optimization')
    st.markdown('_Market salary ranges, percentiles, and role comparisons for competitive hiring._')
    
    agg_sal = aggregate_for_salary_benchmarking(df)
    
    if 'percentile_table' in agg_sal:
        st.subheader('Salary Percentiles by Category')
        st.dataframe(agg_sal['percentile_table'], use_container_width=True)
    
    st.divider()
    
    col_level, col_scatter = st.columns([1, 2])
    
    with col_level:
        if 'salary_by_level' in agg_sal:
            st.subheader('Salary by Seniority Level')
            st.dataframe(agg_sal['salary_by_level'], use_container_width=True)
    
    with col_scatter:
        if 'salary_scatter_data' in agg_sal:
            st.subheader('Salary vs. Experience Required')
            scatter_df = agg_sal['salary_scatter_data']
            fig_scatter = px.scatter(
                scatter_df,
                x='minimumYearsExperience',
                y='salary_mid',
                color='primary_category',
                opacity=0.6,
                labels={'minimumYearsExperience': 'Years Experience', 'salary_mid': 'Salary (S$)'},
                height=400
            )
            st.plotly_chart(fig_scatter, use_container_width=True)

# ============ TAB 3: CAREER INTELLIGENCE ============
with tab3:
    st.header('Career Intelligence & Job Matching')
    st.markdown('_Insights on high-demand roles, salary ranges, and career progression._')
    
    agg_career = aggregate_for_career_intelligence(df)
    
    col_demand, col_emp = st.columns(2)
    
    with col_demand:
        if 'top_roles' in agg_career:
            st.subheader('Top 20 In-Demand Roles')
            fig_roles = go.Figure()
            fig_roles.add_trace(go.Bar(
                y=agg_career['top_roles'].index[-10:],
                x=agg_career['top_roles'].values[-10:],
                orientation='h',
                marker=dict(color='#ff7f0e')
            ))
            fig_roles.update_layout(height=400, yaxis={'categoryorder': 'total ascending'})
            st.plotly_chart(fig_roles, use_container_width=True)
    
    with col_emp:
        if 'top_employers' in agg_career:
            st.subheader('Top 20 Employers')
            fig_emp = go.Figure()
            fig_emp.add_trace(go.Bar(
                y=agg_career['top_employers'].index[-10:],
                x=agg_career['top_employers'].values[-10:],
                orientation='h',
                marker=dict(color='#d62728')
            ))
            fig_emp.update_layout(height=400, yaxis={'categoryorder': 'total ascending'})
            st.plotly_chart(fig_emp, use_container_width=True)
    
    st.divider()
    
    if 'role_profiles' in agg_career:
        st.subheader('Top Roles Profile')
        st.dataframe(agg_career['role_profiles'].round(2), use_container_width=True)

st.sidebar.markdown('---')
st.sidebar.markdown('✅ Dashboard v1.0 | Data prepared: ' + df['metadata_newPostingDate'].max().strftime('%Y-%m-%d') if 'metadata_newPostingDate' in df.columns else 'N/A')
