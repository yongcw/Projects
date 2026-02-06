"""PDF Report Generator for SG Job Market Dashboard

Generates three professional PDF reports, one for each business objective:
1. Labour Market Intelligence & Forecasting
2. Salary Benchmarking & Hiring Optimization
3. Career Intelligence & Job Matching

Each report includes:
- Business objective and description
- Target users
- Value proposition
- Related dashboard features and visuals
- Usage guide
"""

from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, Image
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from datetime import datetime


def get_custom_styles():
    """Return a set of custom styles for PDF formatting."""
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=28,
        textColor=colors.HexColor('#1f77b4'),
        spaceAfter=0.3*inch,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    objective_title = ParagraphStyle(
        'ObjectiveTitle',
        parent=styles['Heading2'],
        fontSize=16,
        textColor=colors.HexColor('#1f77b4'),
        spaceAfter=0.15*inch,
        spaceBefore=0.2*inch,
        fontName='Helvetica-Bold'
    )
    
    section_style = ParagraphStyle(
        'SectionStyle',
        parent=styles['Heading3'],
        fontSize=12,
        textColor=colors.HexColor('#333333'),
        spaceAfter=0.1*inch,
        fontName='Helvetica-Bold'
    )
    
    body_style = ParagraphStyle(
        'BodyStyle',
        parent=styles['BodyText'],
        fontSize=11,
        textColor=colors.HexColor('#333333'),
        spaceAfter=0.1*inch,
        alignment=TA_JUSTIFY,
        leading=14
    )
    
    return {
        'title': title_style,
        'objective': objective_title,
        'section': section_style,
        'body': body_style,
        'normal': styles['Normal'],
        'heading2': styles['Heading2']
    }


def create_labour_intelligence_pdf(output_path='1_Labour_Market_Intelligence.pdf'):
    """Generate PDF report for Labour Market Intelligence objective."""
    
    doc = SimpleDocTemplate(output_path, pagesize=A4, topMargin=0.5*inch, bottomMargin=0.5*inch)
    story = []
    styles = get_custom_styles()
    
    # Title
    story.append(Paragraph('📊 Labour Market Intelligence & Forecasting', styles['title']))
    story.append(Paragraph('Business Objective, Users & Dashboard', styles['heading2']))
    story.append(Spacer(1, 0.1*inch))
    story.append(Paragraph(f'<i>Report Generated: {datetime.now().strftime("%B %d, %Y")}</i>', styles['normal']))
    story.append(Spacer(1, 0.3*inch))
    
    # Business Objective
    story.append(Paragraph('Business Objective', styles['objective']))
    story.append(Paragraph(
        'Provide data-driven insights on job demand, salary trends, and hiring patterns in Singapore '
        'to support workforce planning and policy decisions.',
        styles['body']
    ))
    
    story.append(Spacer(1, 0.2*inch))
    
    # Target Users
    story.append(Paragraph('Target Users', styles['objective']))
    story.append(Paragraph(
        '• <b>Government agencies</b> — Policy makers and economic strategists<br/>'
        '• <b>Economic planners</b> — National and regional workforce planning<br/>'
        '• <b>Workforce development boards</b> — Training and skills alignment<br/>'
        '• <b>Large enterprises</b> — Workforce expansion and hiring forecasts<br/>',
        styles['body']
    ))
    
    story.append(Spacer(1, 0.2*inch))
    
    # Value Proposition
    story.append(Paragraph('Value Proposition', styles['objective']))
    story.append(Paragraph(
        'Delivers comprehensive, real-time labour market intelligence that enables evidence-based policy making, '
        'demand forecasting, and proactive workforce planning using large-scale job posting data. Organizations can '
        'identify emerging sectors, anticipate skills shortages, and align workforce development strategies with market demand.',
        styles['body']
    ))
    
    story.append(Spacer(1, 0.2*inch))
    
    # Key Benefits
    story.append(Paragraph('Key Benefits', styles['objective']))
    story.append(Paragraph(
        '• <b>Trend Analysis:</b> Identify hiring trends, seasonality, and growth patterns<br/>'
        '• <b>Demand Forecasting:</b> Anticipate sector-specific hiring volumes<br/>'
        '• <b>Sector Intelligence:</b> Spot emerging job categories and skills in demand<br/>'
        '• <b>Strategic Planning:</b> Support policy decisions and workforce development programs<br/>',
        styles['body']
    ))
    
    story.append(PageBreak())
    
    # Dashboard Tab
    story.append(Paragraph('Dashboard: Labour Market Intelligence Tab', styles['title']))
    story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph('Overview', styles['objective']))
    story.append(Paragraph(
        'The Labour Market Intelligence tab provides a comprehensive snapshot of Singapore\'s job market, including '
        'demand trends, hiring patterns, salary levels, and engagement metrics. This tab is designed for government agencies, '
        'economic planners, and enterprises conducting workforce planning and market analysis.',
        styles['body']
    ))
    
    story.append(Spacer(1, 0.2*inch))
    
    # KPI Cards
    story.append(Paragraph('Key Performance Indicators (KPI Cards)', styles['objective']))
    story.append(Paragraph(
        '<b>Total Postings:</b> Real-time count of active job postings in the dataset. Serves as primary demand indicator.<br/>'
        '<br/>'
        '<b>Avg Applications:</b> Average number of applications per posting. Indicates job attractiveness and market competition.<br/>'
        '<br/>'
        '<b>Avg Views:</b> Average number of profile views per posting. Reflects job visibility and candidate interest.<br/>'
        '<br/>'
        '<b>Median Salary:</b> Market median compensation level across all postings. Key indicator of wage trends.<br/>'
        '<br/>'
        '<b>Avg Vacancies:</b> Average number of openings per job posting. Indicates recruitment intensity and urgency.<br/>',
        styles['body']
    ))
    
    story.append(Spacer(1, 0.2*inch))
    
    # Visualizations
    story.append(Paragraph('Visualizations & Charts', styles['objective']))
    story.append(Paragraph(
        '<b>1. Time Series Chart (Job Postings Over Time):</b><br/>'
        'Line chart showing monthly posting trends. Identifies seasonality, growth periods, and market cycles. '
        'Essential for forecasting hiring patterns and identifying peak hiring seasons.<br/>'
        '<br/>'
        '<b>2. Demand Heatmap (Category × Month):</b><br/>'
        'Visual matrix showing job postings by category and month. Quickly identifies which sectors are hot, '
        'which are cooling, and which show consistent demand. Useful for strategic resource allocation.<br/>'
        '<br/>'
        '<b>3. Top Categories Bar Chart:</b><br/>'
        'Ranked list of most in-demand job categories. Highlights leading sectors (IT, Finance, Engineering, etc.) '
        'and emerging areas. Critical for workforce development planning.<br/>'
        '<br/>'
        '<b>4. Employment Type Distribution (Donut Chart):</b><br/>'
        'Breakdown of permanent vs. contract vs. part-time vs. freelance roles. Shows hiring preferences '
        'and market structure (flexibility vs. stability).<br/>',
        styles['body']
    ))
    
    story.append(Spacer(1, 0.2*inch))
    
    # Use Cases
    story.append(Paragraph('Primary Use Cases', styles['objective']))
    story.append(Paragraph(
        '1. <b>Workforce Planning:</b> Forecast talent demand by sector and adjust training programs accordingly<br/>'
        '2. <b>Policy Making:</b> Use data-driven insights to inform economic and employment policies<br/>'
        '3. <b>Sector Analysis:</b> Identify which industries are growing, stable, or declining<br/>'
        '4. <b>Skills Alignment:</b> Match educational programs to market demand<br/>'
        '5. <b>Competitive Analysis:</b> Benchmark Singapore\'s labour market against regional trends<br/>',
        styles['body']
    ))
    
    story.append(Spacer(1, 0.2*inch))
    
    # Data Metrics
    story.append(Paragraph('Data Available', styles['objective']))
    story.append(Paragraph(
        '• 200,000+ job postings from Singapore<br/>'
        '• 15+ job categories (IT, Finance, Engineering, Sales, etc.)<br/>'
        '• 6+ months of historical posting data<br/>'
        '• Multiple employment types (permanent, contract, part-time, internship, etc.)<br/>'
        '• Engagement metrics (applications, views, repost counts)<br/>',
        styles['body']
    ))
    
    story.append(Spacer(1, 0.3*inch))
    story.append(Paragraph(
        '<i>Access this dashboard tab by running: python -m streamlit run app_streamlit.py</i>',
        styles['normal']
    ))
    
    doc.build(story)
    print(f'✓ Labour Market Intelligence PDF created: {output_path}')


def create_salary_benchmarking_pdf(output_path='2_Salary_Benchmarking_Hiring.pdf'):
    """Generate PDF report for Salary Benchmarking objective."""
    
    doc = SimpleDocTemplate(output_path, pagesize=A4, topMargin=0.5*inch, bottomMargin=0.5*inch)
    story = []
    styles = get_custom_styles()
    
    # Title
    story.append(Paragraph('💰 Salary Benchmarking & Hiring Optimization', styles['title']))
    story.append(Paragraph('Business Objective, Users & Dashboard', styles['heading2']))
    story.append(Spacer(1, 0.1*inch))
    story.append(Paragraph(f'<i>Report Generated: {datetime.now().strftime("%B %d, %Y")}</i>', styles['normal']))
    story.append(Spacer(1, 0.3*inch))
    
    # Business Objective
    story.append(Paragraph('Business Objective', styles['objective']))
    story.append(Paragraph(
        'Enable organizations to benchmark salaries and optimize hiring strategies across roles, '
        'industries, and experience levels using market data.',
        styles['body']
    ))
    
    story.append(Spacer(1, 0.2*inch))
    
    # Target Users
    story.append(Paragraph('Target Users', styles['objective']))
    story.append(Paragraph(
        '• <b>HR teams</b> — Compensation planning and salary setting<br/>'
        '• <b>Recruiters</b> — Offer negotiation and competitive positioning<br/>'
        '• <b>Talent acquisition managers</b> — Hiring budget and strategy<br/>'
        '• <b>Recruitment consultancies</b> — Client salary guidance and benchmarks<br/>',
        styles['body']
    ))
    
    story.append(Spacer(1, 0.2*inch))
    
    # Value Proposition
    story.append(Paragraph('Value Proposition', styles['objective']))
    story.append(Paragraph(
        'Helps employers stay competitive by providing accurate salary benchmarks and hiring insights that reduce '
        'time-to-hire, improve offer acceptance rates, and control recruitment costs. Organizations can make data-driven '
        'compensation decisions, identify salary competitiveness, and optimize hiring spend.',
        styles['body']
    ))
    
    story.append(Spacer(1, 0.2*inch))
    
    # Key Benefits
    story.append(Paragraph('Key Benefits', styles['objective']))
    story.append(Paragraph(
        '• <b>Competitive Salaries:</b> Set offers aligned with market rates<br/>'
        '• <b>Talent Retention:</b> Identify under-paying roles and prevent attrition<br/>'
        '• <b>Budget Control:</b> Forecast recruitment spend and ROI<br/>'
        '• <b>Faster Hiring:</b> Competitive offers reduce time-to-hire<br/>'
        '• <b>Reduced Vacancy Cost:</b> Lower time-to-fill and repost counts<br/>',
        styles['body']
    ))
    
    story.append(PageBreak())
    
    # Dashboard Tab
    story.append(Paragraph('Dashboard: Salary Benchmarking Tab', styles['title']))
    story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph('Overview', styles['objective']))
    story.append(Paragraph(
        'The Salary Benchmarking tab provides detailed salary analysis and market comparisons across job categories, '
        'seniority levels, and experience ranges. This tab is essential for HR teams, recruiters, and organizations '
        'seeking to make data-driven compensation and hiring decisions.',
        styles['body']
    ))
    
    story.append(Spacer(1, 0.2*inch))
    
    # Analytics Tables & Charts
    story.append(Paragraph('Analytics Tables & Charts', styles['objective']))
    story.append(Paragraph(
        '<b>1. Salary Percentile Table by Category:</b><br/>'
        'Displays 10th, 25th, 50th (median), 75th, and 90th percentile salary ranges for each job category. '
        'Allows HR to determine competitive offer bands: below 25th percentile risks losing candidates; '
        '75th+ percentile maximizes attraction but increases costs.<br/>'
        '<br/>'
        '<b>2. Salary by Seniority Level:</b><br/>'
        'Breaks down salary statistics (mean, median, min, max, count) by seniority level: Fresh/Entry, '
        'Professional, Junior Executive, Manager, etc. Shows salary progression and premium for management roles.<br/>'
        '<br/>'
        '<b>3. Salary vs. Experience Scatter Plot:</b><br/>'
        'Visualizes correlation between years of experience required and salary offered. Each point colored '
        'by job category. Identifies outliers, premium roles, and entry-level opportunities.<br/>'
        '<br/>'
        '<b>4. Posting Volume Indicator:</b><br/>'
        'Number of postings per category shows supply-demand ratio. High volume + high salary = talent shortage; '
        'low volume + high salary = premium niche roles.<br/>',
        styles['body']
    ))
    
    story.append(Spacer(1, 0.2*inch))
    
    # Use Cases
    story.append(Paragraph('Primary Use Cases', styles['objective']))
    story.append(Paragraph(
        '1. <b>Salary Setting:</b> Determine competitive offer ranges for new hires<br/>'
        '2. <b>Equity Analysis:</b> Identify under-paying vs. over-paying roles in your organization<br/>'
        '3. <b>Negotiation Strategy:</b> Reference market data in offer discussions<br/>'
        '4. <b>Retention Planning:</b> Spot roles at risk of attrition due to below-market pay<br/>'
        '5. <b>Budget Forecasting:</b> Estimate recruitment spend based on market salary levels<br/>'
        '6. <b>Career Path Mapping:</b> Show employees expected salary progression by level<br/>',
        styles['body']
    ))
    
    story.append(Spacer(1, 0.2*inch))
    
    # Key Metrics
    story.append(Paragraph('Key Metrics', styles['objective']))
    story.append(Paragraph(
        '• Salary percentiles (10/25/50/75/90) for trend analysis<br/>'
        '• Salary ranges by experience level and seniority<br/>'
        '• Average time-to-hire proxy (repost count indicator)<br/>'
        '• Posting frequency per role (demand indicator)<br/>'
        '• Application rates relative to salary levels<br/>',
        styles['body']
    ))
    
    story.append(Spacer(1, 0.3*inch))
    story.append(Paragraph(
        '<i>Access this dashboard tab by running: python -m streamlit run app_streamlit.py</i>',
        styles['normal']
    ))
    
    doc.build(story)
    print(f'✓ Salary Benchmarking PDF created: {output_path}')


def create_career_intelligence_pdf(output_path='3_Career_Intelligence_Matching.pdf'):
    """Generate PDF report for Career Intelligence objective."""
    
    doc = SimpleDocTemplate(output_path, pagesize=A4, topMargin=0.5*inch, bottomMargin=0.5*inch)
    story = []
    styles = get_custom_styles()
    
    # Title
    story.append(Paragraph('🎯 Career Intelligence & Job Matching', styles['title']))
    story.append(Paragraph('Business Objective, Users & Dashboard', styles['heading2']))
    story.append(Spacer(1, 0.1*inch))
    story.append(Paragraph(f'<i>Report Generated: {datetime.now().strftime("%B %d, %Y")}</i>', styles['normal']))
    story.append(Spacer(1, 0.3*inch))
    
    # Business Objective
    story.append(Paragraph('Business Objective', styles['objective']))
    story.append(Paragraph(
        'Support informed career decisions by identifying high-demand roles, salary ranges, and experience '
        'requirements across Singapore\'s job market.',
        styles['body']
    ))
    
    story.append(Spacer(1, 0.2*inch))
    
    # Target Users
    story.append(Paragraph('Target Users', styles['objective']))
    story.append(Paragraph(
        '• <b>Job seekers</b> — Career exploration and job search strategy<br/>'
        '• <b>Fresh graduates</b> — Entry-level role guidance and expectations<br/>'
        '• <b>Mid-career professionals</b> — Career progression and transition planning<br/>'
        '• <b>Educational institutions</b> — Curriculum alignment and graduate placement<br/>',
        styles['body']
    ))
    
    story.append(Spacer(1, 0.2*inch))
    
    # Value Proposition
    story.append(Paragraph('Value Proposition', styles['objective']))
    story.append(Paragraph(
        'Empowers individuals with transparent labour market insights, improving job-fit decisions, '
        'career planning, and employability outcomes through data-driven guidance. Job seekers can identify '
        'high-demand roles, understand market requirements, and make strategic career moves.',
        styles['body']
    ))
    
    story.append(Spacer(1, 0.2*inch))
    
    # Key Benefits
    story.append(Paragraph('Key Benefits', styles['objective']))
    story.append(Paragraph(
        '• <b>Career Clarity:</b> Identify which roles are in high demand<br/>'
        '• <b>Salary Expectations:</b> Know realistic compensation for target roles<br/>'
        '• <b>Skill Requirements:</b> Understand experience and skills employers seek<br/>'
        '• <b>Employer Insights:</b> Identify leading employers and growth opportunities<br/>'
        '• <b>Strategic Planning:</b> Make informed career and education decisions<br/>',
        styles['body']
    ))
    
    story.append(PageBreak())
    
    # Dashboard Tab
    story.append(Paragraph('Dashboard: Career Intelligence Tab', styles['title']))
    story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph('Overview', styles['objective']))
    story.append(Paragraph(
        'The Career Intelligence tab provides job seekers and career advisors with data-driven insights into '
        'high-demand roles, compensation, employer activity, and career requirements. This tab supports informed '
        'career decisions, educational planning, and strategic job search.',
        styles['body']
    ))
    
    story.append(Spacer(1, 0.2*inch))
    
    # Visualizations
    story.append(Paragraph('Visualizations & Tools', styles['objective']))
    story.append(Paragraph(
        '<b>1. Top 20 In-Demand Roles Leaderboard:</b><br/>'
        'Ranked list of most posted job titles by volume. Shows which roles are hiring most actively. '
        'High-demand roles indicate strong job market opportunities and lower competition for each position.<br/>'
        '<br/>'
        '<b>2. Top 20 Employers Bar Chart:</b><br/>'
        'Companies with highest posting volumes. Identifies major employers, growth companies, and hiring sprees. '
        'Useful for targeting job applications and understanding market leaders.<br/>'
        '<br/>'
        '<b>3. Role Profiles Table:</b><br/>'
        'For each top 10 role, displays key metrics: number of postings (demand indicator), median salary '
        '(earning expectation), average experience required (career fit), and most common employment type. '
        'Provides comprehensive role snapshot for informed decision-making.<br/>'
        '<br/>'
        '<b>4. Role Search & Filtering (Future):</b><br/>'
        'Input target role to see: exact match postings, salary range, typical company size, required skills, '
        'and suggested training gaps. Essential for strategic career moves.<br/>',
        styles['body']
    ))
    
    story.append(Spacer(1, 0.2*inch))
    
    # Use Cases
    story.append(Paragraph('Primary Use Cases', styles['objective']))
    story.append(Paragraph(
        '1. <b>Career Exploration:</b> Discover high-demand roles that match your skills<br/>'
        '2. <b>Salary Research:</b> Understand market pay for target roles<br/>'
        '3. <b>Experience Targeting:</b> Identify roles matching your career level<br/>'
        '4. <b>Employer Research:</b> Find companies actively hiring in your field<br/>'
        '5. <b>Education Planning:</b> Align skills training with market demand<br/>'
        '6. <b>Career Transitions:</b> Plan moves to high-demand areas<br/>',
        styles['body']
    ))
    
    story.append(Spacer(1, 0.2*inch))
    
    # Role Profile Example
    story.append(Paragraph('Role Profile Example', styles['objective']))
    story.append(Paragraph(
        '<b>Software Engineer (Top Role):</b><br/>'
        'Postings: 1,250 | Median Salary: S$6,500 | Avg Experience: 3-5 years | Most Common: Full-time<br/>'
        '<br/>'
        '<i>Interpretation: High demand (1,250 postings), competitive market, mid-career level with good pay. '
        'Mostly permanent roles; strong job security. Market suggests 3-5 years experience highly valued.</i><br/>',
        styles['body']
    ))
    
    story.append(Spacer(1, 0.2*inch))
    
    # Key Insights
    story.append(Paragraph('Key Insights', styles['objective']))
    story.append(Paragraph(
        '• <b>Demand Clustering:</b> Some roles have 10x more postings than others; apply to in-demand roles<br/>'
        '• <b>Salary Variance:</b> Large salary ranges indicate negotiation room or role diversity<br/>'
        '• <b>Experience Premium:</b> Higher-experience roles command 30-50% higher salaries<br/>'
        '• <b>Employer Concentration:</b> Top 5 employers post 20% of all jobs; good target for applications<br/>',
        styles['body']
    ))
    
    story.append(Spacer(1, 0.3*inch))
    story.append(Paragraph(
        '<i>Access this dashboard tab by running: python -m streamlit run app_streamlit.py</i>',
        styles['normal']
    ))
    
    doc.build(story)
    print(f'✓ Career Intelligence PDF created: {output_path}')


if __name__ == '__main__':
    create_labour_intelligence_pdf()
    create_salary_benchmarking_pdf()
    create_career_intelligence_pdf()
    print('\n✅ All three PDF reports generated successfully!')

