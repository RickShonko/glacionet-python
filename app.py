import streamlit as st
import json
import plotly.graph_objects as go
from pathlib import Path

# Page config
st.set_page_config(
    page_title="GlacioNet - Glacier Monitoring Platform",
    page_icon="❄️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for ice blue theme
st.markdown("""
<style>
    .main {
        background: linear-gradient(135deg, #e3f2fd 0%, #ffffff 100%);
    }
    .stMetric {
        background-color: white;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    }
    .hero-title {
        font-size: 3.5rem;
        font-weight: 800;
        background: linear-gradient(135deg, #1976d2 0%, #0d47a1 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 1rem;
    }
    .hero-subtitle {
        font-size: 1.3rem;
        color: #424242;
        margin-bottom: 2rem;
    }
    .alert-box {
        background-color: #ffecb3;
        border-left: 4px solid #ff6f00;
        padding: 15px;
        border-radius: 5px;
        margin: 20px 0;
        color: #b71c1c;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.image("https://api.dicebear.com/7.x/shapes/svg?seed=glacier&backgroundColor=1976d2", width=100)
    st.title("❄️ GlacioNet")
    st.markdown("---")
    st.markdown("### Navigation")
    st.info("👈 Use the pages above to explore glacier data, AI predictions, and climate metrics.")
    st.markdown("---")
    st.markdown("### About")
    st.markdown("""
    **GlacioNet** uses satellite data and AI to monitor glacier health and predict water security risks.
    
    - 🛰️ Real-time monitoring
    - 🤖 AI-powered forecasts
    - 📊 Climate analytics
    """)

# Main content
st.markdown('<h1 class="hero-title">❄️ GlacioNet</h1>', unsafe_allow_html=True)
st.markdown('<p class="hero-subtitle">AI-Powered Glacier Monitoring for Climate Resilience</p>', unsafe_allow_html=True)

# Load predictions
data_path = Path(__file__).parent / "data" / "predictions.json"
with open(data_path, 'r') as f:
    predictions = json.load(f)

# Alert box
st.markdown(f"""
<div class="alert-box">
    <strong>⚠️ High GLOF Risk Detected:</strong> Current risk level at {predictions['glof_risk']*100:.0f}%. 
    Meltwater lake expansion detected. Immediate monitoring recommended.
</div>
""", unsafe_allow_html=True)

st.markdown("### 🌍 Global Climate Crisis")
st.markdown("""
Glaciers are melting at unprecedented rates, threatening water security for **2 billion people** worldwide. 
GlacioNet provides real-time monitoring and AI-powered predictions to help communities prepare for climate-driven disasters.
""")

# Key metrics
st.markdown("### 📈 Current Status - Hindu Kush Glacier Region")

col1, col2, col3, col4 = st.columns(4)

with col1:
    glacier_area = predictions['glacier_area_history'][-1]
    st.metric(
        label="🏔️ Glacier Area",
        value=f"{glacier_area:.1f} km²",
        delta=f"{glacier_area - predictions['glacier_area_history'][-2]:.1f} km²",
        delta_color="inverse"
    )

with col2:
    melt_rate = (predictions['glacier_area_history'][-2] - glacier_area) / predictions['glacier_area_history'][-2] * 100
    st.metric(
        label="🌡️ Annual Melt Rate",
        value=f"{melt_rate:.2f}%",
        delta="+0.3%",
        delta_color="inverse"
    )

with col3:
    temp_anomaly = 2.1
    st.metric(
        label="🌡️ Temp Anomaly",
        value=f"+{temp_anomaly:.1f}°C",
        delta="+0.4°C",
        delta_color="inverse"
    )

with col4:
    st.metric(
        label="💧 Water Security",
        value=f"{predictions['water_security_index']*100:.0f}/100",
        delta=f"-{(1-predictions['water_security_index'])*10:.0f}%",
        delta_color="inverse"
    )

st.markdown("---")

# Risk Assessment
st.markdown("### ⚠️ Risk Assessment")

col1, col2 = st.columns([1, 1])

with col1:
    # GLOF Risk Gauge
    fig = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=predictions['glof_risk'] * 100,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': "GLOF Risk Score", 'font': {'size': 24}},
        delta={'reference': 60, 'increasing': {'color': "red"}},
        gauge={
            'axis': {'range': [None, 100], 'tickwidth': 1, 'tickcolor': "darkblue"},
            'bar': {'color': "darkblue"},
            'bgcolor': "white",
            'borderwidth': 2,
            'bordercolor': "gray",
            'steps': [
                {'range': [0, 33], 'color': '#c8e6c9'},
                {'range': [33, 66], 'color': '#fff9c4'},
                {'range': [66, 100], 'color': '#ffcdd2'}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 75
            }
        }
    ))
    fig.update_layout(height=300, margin=dict(l=20, r=20, t=50, b=20))
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.markdown("#### Risk Factors")
    st.markdown(f"""
    - **Glacial Lake Volume:** Increased by 35% in 2024
    - **Ice Dam Stability:** Deteriorating (15% reduction)
    - **Meltwater Discharge:** {predictions['meltwater_forecast'][-1]:.1f} m³/s (above average)
    - **Affected Population:** ~25,000 downstream
    
    **Recommendation:** Enhanced monitoring and early warning system activation recommended.
    """)

st.markdown("---")

# Recent Glacier Changes
st.markdown("### 📉 Glacier Area Trend (Last 12 Months)")

import pandas as pd
import altair as alt

months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
df = pd.DataFrame({
    'Month': months,
    'Area (km²)': predictions['glacier_area_history']
})

chart = alt.Chart(df).mark_area(
    line={'color': '#1976d2'},
    color=alt.Gradient(
        gradient='linear',
        stops=[alt.GradientStop(color='#e3f2fd', offset=0),
               alt.GradientStop(color='#1976d2', offset=1)],
        x1=1, x2=1, y1=1, y2=0
    )
).encode(
    x=alt.X('Month:N', title='Month (2024)'),
    y=alt.Y('Area (km²):Q', title='Glacier Area (km²)', scale=alt.Scale(domain=[45, 55]))
).properties(
    height=300
)

st.altair_chart(chart, use_container_width=True)

st.markdown("---")

# How it works
st.markdown("### 🔬 How GlacioNet Works")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("#### 1️⃣ Data Collection")
    st.markdown("""
    - Satellite imagery (Sentinel-2, Landsat)
    - Temperature sensors
    - Lake level monitoring
    - Precipitation data
    """)

with col2:
    st.markdown("#### 2️⃣ AI Analysis")
    st.markdown("""
    - Machine learning models
    - Trend detection
    - Risk calculation
    - Predictive forecasting
    """)

with col3:
    st.markdown("#### 3️⃣ Actionable Insights")
    st.markdown("""
    - Early warning alerts
    - Water resource planning
    - Disaster preparedness
    - Policy recommendations
    """)

st.markdown("---")

# Call to action
st.info("👈 **Explore the platform:** Use the navigation menu to view detailed glacier monitoring, AI predictions, and climate dashboards.")

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666;'>
    <p>GlacioNet v1.0 | Built for SnowFest Hackathon 2025</p>
    <p>Data simulated for demonstration purposes | Real-time integration available</p>
</div>
""", unsafe_allow_html=True)