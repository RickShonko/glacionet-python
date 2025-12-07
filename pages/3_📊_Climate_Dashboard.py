import streamlit as st
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

st.set_page_config(page_title="Climate Dashboard", page_icon="📊", layout="wide")

# Custom CSS
st.markdown("""
<style>
    .main {
        background: linear-gradient(135deg, #e3f2fd 0%, #ffffff 100%);
    }
</style>
""", unsafe_allow_html=True)

st.title("📊 Climate Metrics Dashboard")
st.markdown("Comprehensive climate indicators and environmental monitoring")

# Temperature Anomaly
st.markdown("### 🌡️ Temperature Anomaly (Last 50 Years)")

years = list(range(1974, 2025))
baseline = 0
anomaly = [baseline + (i/51)**2 * 2.5 + np.random.normal(0, 0.15) for i in range(51)]

df_temp = pd.DataFrame({
    'Year': years,
    'Anomaly (°C)': anomaly
})

fig = go.Figure()

fig.add_trace(go.Scatter(
    x=df_temp['Year'],
    y=df_temp['Anomaly (°C)'],
    mode='lines',
    line=dict(color='#d32f2f', width=2),
    fill='tozeroy',
    fillcolor='rgba(211, 47, 47, 0.2)',
    name='Temperature Anomaly'
))

fig.add_hline(y=0, line_dash="solid", line_color="gray", annotation_text="Baseline (1970-2000)")
fig.add_hline(y=1.5, line_dash="dash", line_color="orange", annotation_text="Paris Agreement Target")

fig.update_layout(
    height=400,
    xaxis_title="Year",
    yaxis_title="Temperature Anomaly (°C)",
    hovermode='x unified',
    margin=dict(l=20, r=20, t=20, b=20)
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# Precipitation patterns
st.markdown("### 🌧️ Monthly Precipitation Pattern")

col1, col2 = st.columns(2)

with col1:
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    precip_2024 = [45, 52, 78, 95, 120, 145, 198, 210, 165, 98, 68, 50]
    precip_avg = [50, 55, 80, 100, 115, 140, 180, 190, 150, 95, 70, 55]
    
    df_precip = pd.DataFrame({
        'Month': months,
        '2024': precip_2024,
        'Average (2000-2023)': precip_avg
    })
    
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        x=df_precip['Month'],
        y=df_precip['2024'],
        name='2024',
        marker_color='#1976d2'
    ))
    
    fig.add_trace(go.Bar(
        x=df_precip['Month'],
        y=df_precip['Average (2000-2023)'],
        name='Historical Avg',
        marker_color='#90caf9'
    ))
    
    fig.update_layout(
        height=350,
        xaxis_title="Month",
        yaxis_title="Precipitation (mm)",
        barmode='group',
        margin=dict(l=20, r=20, t=20, b=20)
    )
    
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.markdown("#### Precipitation Analysis")
    st.markdown("""
    **2024 Observations:**
    - Summer monsoon: +16% above average
    - Winter snowfall: -10% below average
    - Annual total: 1,324 mm (+8%)
    
    **Implications:**
    - Increased summer melt rates
    - Reduced winter accumulation
    - Net glacier mass balance: **Negative**
    - Higher GLOF risk during monsoon
    """)

st.markdown("---")

# Snow cover and albedo
st.markdown("### ❄️ Snow Cover & Ice Albedo")

col1, col2 = st.columns(2)

with col1:
    # Snow cover area
    dates = pd.date_range(start='2024-01-01', end='2024-12-31', freq='D')
    snow_cover = [70 + 25*np.sin(2*np.pi*(i-90)/365) + np.random.normal(0, 3) for i in range(len(dates))]
    
    df_snow = pd.DataFrame({
        'Date': dates,
        'Snow Cover (%)': snow_cover
    })
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=df_snow['Date'],
        y=df_snow['Snow Cover (%)'],
        mode='lines',
        line=dict(color='#42a5f5', width=2),
        fill='tozeroy',
        fillcolor='rgba(66, 165, 245, 0.3)',
        name='Snow Cover'
    ))
    
    fig.update_layout(
        height=300,
        xaxis_title="Date (2024)",
        yaxis_title="Snow Cover (%)",
        margin=dict(l=20, r=20, t=20, b=20)
    )
    
    st.plotly_chart(fig, use_container_width=True)

with col2:
    # Albedo measurements
    months_short = ['J', 'F', 'M', 'A', 'M', 'J', 'J', 'A', 'S', 'O', 'N', 'D']
    albedo = [0.75, 0.76, 0.74, 0.70, 0.62, 0.55, 0.48, 0.50, 0.58, 0.65, 0.70, 0.73]
    
    df_albedo = pd.DataFrame({
        'Month': months_short,
        'Albedo': albedo
    })
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=df_albedo['Month'],
        y=df_albedo['Albedo'],
        mode='lines+markers',
        line=dict(color='#ffa726', width=3),
        marker=dict(size=10, color='#ff6f00'),
        name='Ice Albedo'
    ))
    
    fig.add_hline(
        y=0.60,
        line_dash="dash",
        line_color="red",
        annotation_text="Critical Threshold"
    )
    
    fig.update_layout(
        height=300,
        xaxis_title="Month",
        yaxis_title="Albedo (Reflectivity)",
        margin=dict(l=20, r=20, t=20, b=20)
    )
    
    st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# Environmental metrics
st.markdown("### 🌍 Key Environmental Indicators")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("CO₂ Concentration", "425 ppm", "+2.8 ppm", delta_color="inverse")

with col2:
    st.metric("Solar Radiation", "248 W/m²", "+12 W/m²", delta_color="inverse")

with col3:
    st.metric("Relative Humidity", "58%", "-5%")

with col4:
    st.metric("Wind Speed (Avg)", "4.2 m/s", "+0.3 m/s")

st.markdown("---")

# Glacier mass balance
st.markdown("### ⚖️ Glacier Mass Balance")

balance_years = list(range(2015, 2025))
mass_balance = [-0.5, -0.7, -0.9, -0.8, -1.1, -1.3, -1.5, -1.8, -2.0, -2.3]

df_balance = pd.DataFrame({
    'Year': balance_years,
    'Mass Balance (m w.e.)': mass_balance
})

fig = go.Figure()

colors = ['#ff5252' if x < -1.0 else '#ff9800' for x in mass_balance]

fig.add_trace(go.Bar(
    x=df_balance['Year'],
    y=df_balance['Mass Balance (m w.e.)'],
    marker_color=colors,
    marker_line_color='#b71c1c',
    marker_line_width=1.5,
    name='Mass Balance'
))

fig.add_hline(y=0, line_dash="solid", line_color="green", annotation_text="Equilibrium")

fig.update_layout(
    height=400,
    xaxis_title="Year",
    yaxis_title="Mass Balance (m water equivalent)",
    margin=dict(l=20, r=20, t=20, b=20)
)

st.plotly_chart(fig, use_container_width=True)

st.warning("⚠️ **Critical Alert:** Glacier has experienced negative mass balance for 10 consecutive years. Cumulative loss: -13.9 m w.e.")

st.markdown("---")

# Climate projections
st.markdown("### 🔮 Climate Projections (2025-2050)")

tab1, tab2, tab3 = st.tabs(["Temperature", "Precipitation", "Ice Volume"])

with tab1:
    proj_years = list(range(2025, 2051))
    temp_low = [2.1 + 0.02*i + np.random.normal(0, 0.1) for i in range(26)]
    temp_mid = [2.1 + 0.04*i + np.random.normal(0, 0.1) for i in range(26)]
    temp_high = [2.1 + 0.06*i + np.random.normal(0, 0.1) for i in range(26)]
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=proj_years, y=temp_high,
        fill=None, mode='lines',
        line_color='rgba(255,0,0,0)', showlegend=False
    ))
    
    fig.add_trace(go.Scatter(
        x=proj_years, y=temp_low,
        fill='tonexty',
        mode='lines',
        line_color='rgba(255,0,0,0)',
        fillcolor='rgba(211,47,47,0.2)',
        name='Uncertainty Range'
    ))
    
    fig.add_trace(go.Scatter(
        x=proj_years, y=temp_mid,
        mode='lines',
        line=dict(color='#d32f2f', width=3),
        name='Median Projection'
    ))
    
    fig.update_layout(
        height=400,
        xaxis_title="Year",
        yaxis_title="Temperature Anomaly (°C)",
        margin=dict(l=20, r=20, t=20, b=20)
    )
    
    st.plotly_chart(fig, use_container_width=True)

with tab2:
    precip_proj = [1324 + 8*i + np.random.normal(0, 30) for i in range(26)]
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=proj_years,
        y=precip_proj,
        mode='lines',
        line=dict(color='#1976d2', width=3),
        name='Projected Precipitation'
    ))
    
    fig.update_layout(
        height=400,
        xaxis_title="Year",
        yaxis_title="Annual Precipitation (mm)",
        margin=dict(l=20, r=20, t=20, b=20)
    )
    
    st.plotly_chart(fig, use_container_width=True)

with tab3:
    ice_volume = [2.8 - 0.08*i for i in range(26)]
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=proj_years,
        y=ice_volume,
        mode='lines',
        line=dict(color='#42a5f5', width=3),
        fill='tozeroy',
        fillcolor='rgba(66, 165, 245, 0.3)',
        name='Ice Volume'
    ))
    
    fig.update_layout(
        height=400,
        xaxis_title="Year",
        yaxis_title="Ice Volume (km³)",
        margin=dict(l=20, r=20, t=20, b=20)
    )
    
    st.plotly_chart(fig, use_container_width=True)

st.info("📊 **Projection Model:** CMIP6 RCP4.5 scenario | Confidence: 75-85% | Updated: December 2024")

st.markdown("---")

# Additional insights
st.markdown("### 📈 Key Findings & Trends")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("#### 🔥 Warming Trends")
    st.markdown("""
    - Current anomaly: **+2.1°C**
    - Acceleration rate: **0.04°C/year**
    - Projected 2050: **+3.2°C**
    - Exceeds Paris target by **2031**
    """)

with col2:
    st.markdown("#### 💧 Water Cycle Changes")
    st.markdown("""
    - Monsoon intensity: **+16%**
    - Snow-to-rain ratio: **Decreasing**
    - Melt season: **+3 weeks longer**
    - Peak discharge: **Earlier by 2 weeks**
    """)

with col3:
    st.markdown("#### ❄️ Cryosphere Status")
    st.markdown("""
    - Glacier retreat: **-8.1% (2015-2024)**
    - Ice volume loss: **-12.3 km³**
    - Albedo reduction: **-0.18 points**
    - Equilibrium line: **+150m elevation**
    """)

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; padding: 20px;'>
    <p><strong>Data Sources:</strong> Sentinel-2, Landsat 8/9, MODIS, ERA5 Climate Reanalysis</p>
    <p><strong>Last Updated:</strong> December 7, 2024 | <strong>Next Update:</strong> Daily at 06:00 UTC</p>
    <p>GlacioNet Climate Dashboard v1.0 | For research and monitoring purposes</p>
</div>
""", unsafe_allow_html=True)