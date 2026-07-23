"""
Task 5: Dashboard Development
Ethiopia Financial Inclusion Forecasting Dashboard

Author: Your Name
Date: 2026-07-22

Run with: streamlit run dashboard/app.py
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import json
import os
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Ethiopia Financial Inclusion Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.5rem;
        color: #2c3e50;
        margin-top: 1rem;
        margin-bottom: 0.5rem;
    }
    .metric-card {
        background-color: #f8f9fa;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
        margin-bottom: 0.5rem;
    }
    .highlight {
        color: #1f77b4;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)

# Load data
@st.cache_data
def load_data():
    """Load all data files"""
    data = {}
    
    # Load enriched dataset
    if os.path.exists('data/processed/enriched_financial_inclusion_data.csv'):
        data['df'] = pd.read_csv('data/processed/enriched_financial_inclusion_data.csv')
        data['df']['observation_date'] = pd.to_datetime(data['df']['observation_date'], errors='coerce')
    
    # Load forecast results
    if os.path.exists('models/forecast_results.json'):
        with open('models/forecast_results.json', 'r') as f:
            data['forecast_results'] = json.load(f)
    
    # Load forecast table
    if os.path.exists('models/forecast_table.csv'):
        data['forecast_table'] = pd.read_csv('models/forecast_table.csv')
    
    # Load impact summary
    if os.path.exists('models/key_event_impacts.csv'):
        data['impact_summary'] = pd.read_csv('models/key_event_impacts.csv')
    
    # Load recommendations
    if os.path.exists('models/recommendations.csv'):
        data['recommendations'] = pd.read_csv('models/recommendations.csv')
    
    return data

# Load all data
data = load_data()

# Sidebar
with st.sidebar:
    st.image("https://img.icons8.com/color/96/000000/ethiopia.png", width=80)
    st.title("📊 Navigation")
    
    page = st.radio(
        "Select Page",
        ["🏠 Overview", "📈 Trends", "🔮 Forecasts", "📊 Impact Analysis", "📋 Insights"]
    )
    
    st.markdown("---")
    st.markdown("### 📌 Quick Links")
    st.markdown("[Global Findex](https://www.worldbank.org/globalfindex)")
    st.markdown("[NBE](https://nbe.gov.et)")
    st.markdown("[GSMA](https://www.gsma.com)")
    
    st.markdown("---")
    st.markdown(f"**Last Updated:** {datetime.now().strftime('%Y-%m-%d')}")

# Page content
if page == "🏠 Overview":
    st.markdown('<div class="main-header">🇪🇹 Ethiopia Financial Inclusion Dashboard</div>', unsafe_allow_html=True)
    st.markdown("### Tracking Ethiopia's Digital Financial Transformation")
    
    # Key metrics in columns
    col1, col2, col3, col4 = st.columns(4)
    
    # Get latest values
    df = data.get('df', pd.DataFrame())
    if not df.empty:
        observations = df[df['record_type'] == 'observation']
        
        # Account Ownership
        acc_ownership = observations[observations['indicator_code'] == 'ACC_OWNERSHIP']
        if not acc_ownership.empty:
            latest_acc = acc_ownership.iloc[-1]['value_numeric']
            with col1:
                st.metric(
                    label="Account Ownership (2024)",
                    value=f"{latest_acc:.0f}%",
                    delta="+3pp from 2021",
                    delta_color="normal"
                )
        
        # Mobile Money
        mm_account = observations[observations['indicator_code'] == 'ACC_MM_ACCOUNT']
        if not mm_account.empty:
            latest_mm = mm_account.iloc[-1]['value_numeric']
            with col2:
                st.metric(
                    label="Mobile Money Accounts (2024)",
                    value=f"{latest_mm:.1f}%",
                    delta="+4.75pp from 2021",
                    delta_color="normal"
                )
        
        # Digital Payment
        dig_payment = observations[observations['indicator_code'] == 'USG_DIGITAL_PAYMENT']
        if not dig_payment.empty:
            latest_dp = dig_payment.iloc[-1]['value_numeric']
            with col3:
                st.metric(
                    label="Digital Payment Usage (2024)",
                    value=f"{latest_dp:.0f}%",
                    delta="+5pp from 2021",
                    delta_color="normal"
                )
        
        # Gender Gap
        female_data = observations[observations['indicator_code'] == 'ACC_OWNERSHIP_FEMALE']
        male_data = observations[observations['indicator_code'] == 'ACC_OWNERSHIP_MALE']
        if not female_data.empty and not male_data.empty:
            female_val = female_data.iloc[0]['value_numeric']
            male_val = male_data.iloc[0]['value_numeric']
            gap = male_val - female_val
            with col4:
                st.metric(
                    label="Gender Gap (2024)",
                    value=f"{gap:.0f}pp",
                    delta="Men have higher access",
                    delta_color="inverse"
                )
    
    st.markdown("---")
    
    # Two columns for charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📈 Account Ownership Trajectory")
        if not df.empty:
            acc_data = observations[observations['indicator_code'] == 'ACC_OWNERSHIP'].sort_values('observation_date')
            if not acc_data.empty:
                fig = px.line(
                    acc_data,
                    x='observation_date',
                    y='value_numeric',
                    title='Account Ownership Rate (2011-2024)',
                    labels={'value_numeric': 'Percentage (%)', 'observation_date': 'Year'}
                )
                fig.add_hline(y=60, line_dash="dash", line_color="red", annotation_text="NFIS-II Target (2027)")
                fig.update_layout(showlegend=False)
                st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("### 📊 Indicator Comparison")
        if not df.empty:
            # Get latest values for key indicators
            indicators = ['ACC_OWNERSHIP', 'ACC_MM_ACCOUNT', 'USG_DIGITAL_PAYMENT']
            latest_values = []
            for ind in indicators:
                ind_data = observations[observations['indicator_code'] == ind]
                if not ind_data.empty:
                    latest_values.append({
                        'Indicator': ind,
                        'Value': ind_data.iloc[-1]['value_numeric'],
                        'Year': ind_data.iloc[-1]['observation_date'].year
                    })
            
            if latest_values:
                comp_df = pd.DataFrame(latest_values)
                fig = px.bar(
                    comp_df,
                    x='Indicator',
                    y='Value',
                    title='Financial Inclusion Indicators (2024)',
                    labels={'Value': 'Percentage (%)'},
                    color='Indicator',
                    text='Value'
                )
                fig.update_traces(texttemplate='%{text:.1f}%', textposition='outside')
                fig.update_layout(showlegend=False)
                st.plotly_chart(fig, use_container_width=True)
    
    # Third row - Gender and Urban/Rural
    st.markdown("### 👥 Inclusion Gaps")
    col1, col2 = st.columns(2)
    
    with col1:
        # Gender gap
        if not female_data.empty and not male_data.empty:
            gender_df = pd.DataFrame([
                {'Gender': 'Female', 'Account Ownership': female_val},
                {'Gender': 'Male', 'Account Ownership': male_val}
            ])
            fig = px.bar(
                gender_df,
                x='Gender',
                y='Account Ownership',
                title='Gender Gap in Account Ownership (2024)',
                color='Gender',
                text='Account Ownership'
            )
            fig.update_traces(texttemplate='%{text:.1f}%', textposition='outside')
            fig.update_layout(showlegend=False)
            st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Urban/Rural gap
        urban_data = observations[observations['indicator_code'] == 'USG_DIGITAL_URBAN']
        rural_data = observations[observations['indicator_code'] == 'USG_DIGITAL_RURAL']
        if not urban_data.empty and not rural_data.empty:
            urban_val = urban_data.iloc[0]['value_numeric']
            rural_val = rural_data.iloc[0]['value_numeric']
            location_df = pd.DataFrame([
                {'Location': 'Rural', 'Digital Payment Usage': rural_val},
                {'Location': 'Urban', 'Digital Payment Usage': urban_val}
            ])
            fig = px.bar(
                location_df,
                x='Location',
                y='Digital Payment Usage',
                title='Urban vs Rural Digital Payment Usage (2024)',
                color='Location',
                text='Digital Payment Usage'
            )
            fig.update_traces(texttemplate='%{text:.1f}%', textposition='outside')
            fig.update_layout(showlegend=False)
            st.plotly_chart(fig, use_container_width=True)

elif page == "📈 Trends":
    st.markdown('<div class="sub-header">📈 Trends Analysis</div>', unsafe_allow_html=True)
    
    df = data.get('df', pd.DataFrame())
    if not df.empty:
        observations = df[df['record_type'] == 'observation']
        
        # Select indicators to display
        all_indicators = observations['indicator_code'].unique().tolist()
        selected_indicators = st.multiselect(
            "Select Indicators to Display",
            all_indicators,
            default=['ACC_OWNERSHIP', 'ACC_MM_ACCOUNT', 'USG_DIGITAL_PAYMENT']
        )
        
        if selected_indicators:
            # Filter data
            filtered_data = observations[observations['indicator_code'].isin(selected_indicators)]
            filtered_data = filtered_data.sort_values('observation_date')
            
            # Create line chart
            fig = px.line(
                filtered_data,
                x='observation_date',
                y='value_numeric',
                color='indicator_code',
                title='Financial Inclusion Trends',
                labels={'value_numeric': 'Percentage (%)', 'observation_date': 'Year'}
            )
            
            # Add target line
            for _, row in targets.iterrows():
                if row.get('indicator_code') in selected_indicators:
                    fig.add_hline(
                        y=row['value_numeric'],
                        line_dash="dash",
                        line_color="red",
                        annotation_text=f"Target: {row['value_numeric']}%"
                    )
            
            fig.update_layout(legend_title="Indicator")
            st.plotly_chart(fig, use_container_width=True)
            
            # Show data table
            with st.expander("📊 View Data Table"):
                display_data = filtered_data[['indicator_code', 'value_numeric', 'observation_date', 'confidence']]
                display_data = display_data.rename(columns={
                    'indicator_code': 'Indicator',
                    'value_numeric': 'Value (%)',
                    'observation_date': 'Year',
                    'confidence': 'Confidence'
                })
                st.dataframe(display_data, use_container_width=True)
    
    # Events timeline
    st.markdown("### 📅 Events Timeline")
    if not df.empty:
        events = df[df['record_type'] == 'event']
        if not events.empty:
            events = events[events['observation_date'].notna()].sort_values('observation_date')
            
            # Create events timeline
            fig = px.scatter(
                events,
                x='observation_date',
                y=[1] * len(events),
                text='event_name',
                color='category',
                title='Key Events Timeline',
                labels={'observation_date': 'Date', 'category': 'Event Type'}
            )
            fig.update_traces(marker=dict(size=15))
            fig.update_yaxes(showticklabels=False, title='')
            st.plotly_chart(fig, use_container_width=True)

elif page == "🔮 Forecasts":
    st.markdown('<div class="sub-header">🔮 Forecasts (2025-2027)</div>', unsafe_allow_html=True)
    
    forecast_results = data.get('forecast_results', {})
    forecast_table = data.get('forecast_table', pd.DataFrame())
    
    if forecast_results:
        # Scenario selector
        scenario = st.selectbox(
            "Select Scenario",
            ["Base", "Pessimistic", "Optimistic"],
            help="Base: Normal event impacts | Pessimistic: 60% of impacts | Optimistic: 140% of impacts"
        )
        
        # Get forecast data
        forecast_years = forecast_results.get('forecast_years', [2025, 2026, 2027])
        
        # Create figure
        fig = go.Figure()
        
        # Add historical data
        df = data.get('df', pd.DataFrame())
        if not df.empty:
            observations = df[df['record_type'] == 'observation']
            for indicator in ['ACC_OWNERSHIP', 'ACC_MM_ACCOUNT', 'USG_DIGITAL_PAYMENT']:
                ind_data = observations[observations['indicator_code'] == indicator].sort_values('observation_date')
                if not ind_data.empty:
                    fig.add_trace(go.Scatter(
                        x=ind_data['observation_date'],
                        y=ind_data['value_numeric'],
                        mode='lines+markers',
                        name=f'{indicator} (Historical)',
                        line=dict(dash='solid')
                    ))
        
        # Add forecasts
        colors = {
            'ACC_OWNERSHIP': '#1f77b4',
            'ACC_MM_ACCOUNT': '#ff7f0e',
            'USG_DIGITAL_PAYMENT': '#2ca02c'
        }
        
        for indicator in ['ACC_OWNERSHIP', 'ACC_MM_ACCOUNT', 'USG_DIGITAL_PAYMENT']:
            if indicator in forecast_results.get('scenario_forecasts', {}):
                scenario_values = forecast_results['scenario_forecasts'][indicator].get(scenario, [])
                if scenario_values:
                    # Create forecast years
                    forecast_years_dates = [pd.Timestamp(f'{year}-12-31') for year in forecast_years]
                    
                    fig.add_trace(go.Scatter(
                        x=forecast_years_dates,
                        y=scenario_values,
                        mode='lines+markers',
                        name=f'{indicator} ({scenario})',
                        line=dict(dash='dash', color=colors.get(indicator, 'gray'))
                    ))
        
        # Add target lines
        if not df.empty:
            targets = df[df['record_type'] == 'target']
            for _, row in targets.iterrows():
                fig.add_hline(
                    y=row['value_numeric'],
                    line_dash="dot",
                    line_color="red",
                    annotation_text=f"{row['indicator_code']} Target: {row['value_numeric']}%"
                )
        
        fig.update_layout(
            title='Financial Inclusion Forecasts',
            xaxis_title='Year',
            yaxis_title='Percentage (%)',
            legend_title='Indicator',
            height=600
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Display forecast table
        if not forecast_table.empty:
            st.markdown("### 📊 Forecast Table")
            
            # Filter for selected scenario
            scenario_cols = ['Year', 'Indicator', f'{scenario} (%)', '95% CI Lower (%)', '95% CI Upper (%)']
            available_cols = [col for col in scenario_cols if col in forecast_table.columns]
            
            if available_cols:
                display_table = forecast_table[available_cols]
                st.dataframe(display_table, use_container_width=True)
            
            # Download button
            csv = forecast_table.to_csv(index=False)
            st.download_button(
                label="📥 Download Forecast Data (CSV)",
                data=csv,
                file_name=f"forecast_{scenario.lower()}_{datetime.now().strftime('%Y%m%d')}.csv",
                mime="text/csv"
            )
    else:
        st.warning("No forecast data available. Please run Task 4 first.")

elif page == "📊 Impact Analysis":
    st.markdown('<div class="sub-header">📊 Event Impact Analysis</div>', unsafe_allow_html=True)
    
    impact_summary = data.get('impact_summary', pd.DataFrame())
    
    if not impact_summary.empty:
        st.markdown("### 🎯 Key Events and Their Impacts")
        
        # Sort by impact
        impact_summary = impact_summary.sort_values('Impact (pp)', ascending=False)
        
        # Create impact visualization
        fig = px.bar(
            impact_summary,
            x='Event',
            y='Impact (pp)',
            color='Confidence',
            title='Projected Event Impacts on Financial Inclusion',
            labels={'Impact (pp)': 'Impact (percentage points)'},
            hover_data=['Indicator', 'Year']
        )
        fig.update_layout(xaxis_tickangle=-45)
        st.plotly_chart(fig, use_container_width=True)
        
        # Show impact table
        st.markdown("### 📋 Impact Details")
        st.dataframe(impact_summary, use_container_width=True)
        
        # Impact by indicator
        st.markdown("### 📊 Impact by Indicator")
        impact_by_indicator = impact_summary.groupby('Indicator')['Impact (pp)'].sum().reset_index()
        impact_by_indicator = impact_by_indicator.sort_values('Impact (pp)', ascending=False)
        
        fig = px.pie(
            impact_by_indicator,
            values='Impact (pp)',
            names='Indicator',
            title='Total Impact by Indicator',
            hole=0.4
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("No impact data available. Please run Task 3 first.")

elif page == "📋 Insights":
    st.markdown('<div class="sub-header">📋 Key Insights and Recommendations</div>', unsafe_allow_html=True)
    
    # Key insights from EDA
    st.markdown("### 💡 Key Insights")
    
    insights = [
        {
            "title": "Account Ownership Growth Slowing",
            "description": "Growth slowed from +11pp (2017-2021) to only +3pp (2021-2024)",
            "impact": "Need to accelerate efforts to reach 60% target by 2027"
        },
        {
            "title": "Mobile Money is the Growth Engine",
            "description": "Mobile money accounts grew from 4.7% to 9.45% (2021-2024)",
            "impact": "Telebirr and M-Pesa are driving inclusion"
        },
        {
            "title": "Significant Gender Gap",
            "description": "8pp gap in account ownership (Male: 53% vs Female: 45%)",
            "impact": "Targeted programs needed for women's financial inclusion"
        },
        {
            "title": "Urban-Rural Digital Divide",
            "description": "20pp gap in digital payment usage (Urban: 45% vs Rural: 25%)",
            "impact": "Agent network expansion in rural areas critical"
        }
    ]
    
    for insight in insights:
        with st.container():
            st.markdown(f"**{insight['title']}**")
            st.markdown(f"*{insight['description']}*")
            st.markdown(f"*Impact:* {insight['impact']}")
            st.markdown("---")
    
    # Recommendations
    recommendations = data.get('recommendations', pd.DataFrame())
    if not recommendations.empty:
        st.markdown("### 📌 Policy Recommendations")
        
        for stakeholder in recommendations['Stakeholder'].unique():
            st.markdown(f"**{stakeholder}:**")
            stakeholder_recs = recommendations[recommendations['Stakeholder'] == stakeholder]
            for _, row in stakeholder_recs.iterrows():
                st.markdown(f"- **Priority {row['Priority']}:** {row['Action']} (Impact: {row['Impact']})")
    
    # Data quality note
    st.markdown("### 📊 Data Quality Notes")
    st.markdown("""
    - **Confidence Levels:** High (40%), Medium (45%), Low (15%)
    - **Data Gaps:** Limited quarterly data, no regional disaggregation
    - **Sources:** Global Findex, GSMA, NBE, ITU
    - **Last Updated:** 2024 Findex data
    """)
    
    # Download section
    st.markdown("### 📥 Download Reports")
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("📊 Download Forecast Summary"):
            forecast_table = data.get('forecast_table', pd.DataFrame())
            if not forecast_table.empty:
                csv = forecast_table.to_csv(index=False)
                st.download_button(
                    label="Click to Download",
                    data=csv,
                    file_name="forecast_summary.csv",
                    mime="text/csv"
                )
    
    with col2:
        if st.button("📈 Download Impact Analysis"):
            impact_summary = data.get('impact_summary', pd.DataFrame())
            if not impact_summary.empty:
                csv = impact_summary.to_csv(index=False)
                st.download_button(
                    label="Click to Download",
                    data=csv,
                    file_name="impact_summary.csv",
                    mime="text/csv"
                )

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: gray; font-size: 0.8rem;">
    Ethiopia Financial Inclusion Forecasting System | Built with Streamlit | Data: Global Findex, GSMA, NBE
</div>
""", unsafe_allow_html=True)