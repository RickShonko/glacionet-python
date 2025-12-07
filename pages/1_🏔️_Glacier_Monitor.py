import streamlit as st
import pydeck as pdk
import json
from pathlib import Path
import pandas as pd

st.set_page_config(page_title="Glacier Monitor", page_icon="🏔️", layout="wide")

# Custom CSS
st.markdown("""
<style>
    .main {
        background: linear-gradient(135deg, #e3f2fd 0%, #ffffff 100%);
    }
</style>
""", unsafe_allow_html=True)

st.title("🏔️ Glacier Monitoring Station")
st.markdown("Real-time visualization of glacier extent, meltwater lakes, and risk zones")

# Sidebar controls
st.sidebar.header("🎛️ Controls")
year = st.sidebar.select_slider("Year", options=[2020, 2021, 2022, 2023, 2024], value=2024)
season = st.sidebar.radio("Season", ["Spring", "Summer", "Fall", "Winter"], index=1)
show_glacier = st.sidebar.checkbox("Show Glacier", value=True)
show_lake = st.sidebar.checkbox("Show Meltwater Lake", value=True)
show_risk = st.sidebar.checkbox("Show Risk Heatmap", value=True)

st.sidebar.markdown("---")
st.sidebar.info(f"""
**Current Selection:**
- Year: {year}
- Season: {season}
- Temperature: +{2.1 if season == "Summer" else 1.2}°C anomaly
""")

# Load geojson data
glacier_path = Path(__file__).parent.parent / "data" / "glacier.geojson"
lake_path = Path(__file__).parent.parent / "data" / "lake.geojson"

with open(glacier_path, 'r') as f:
    glacier_data = json.load(f)

with open(lake_path, 'r') as f:
    lake_data = json.load(f)

# Create map layers
layers = []

if show_glacier:
    layers.append(
        pdk.Layer(
            "GeoJsonLayer",
            glacier_data,
            opacity=0.6,
            stroked=True,
            filled=True,
            extruded=False,
            wireframe=True,
            get_fill_color=[66, 165, 245, 180],
            get_line_color=[13, 71, 161],
            get_line_width=20,
            pickable=True,
        )
    )

if show_lake:
    layers.append(
        pdk.Layer(
            "GeoJsonLayer",
            lake_data,
            opacity=0.7,
            stroked=True,
            filled=True,
            extruded=False,
            wireframe=True,
            get_fill_color=[0, 188, 212, 200],
            get_line_color=[0, 96, 100],
            get_line_width=15,
            pickable=True,
        )
    )

if show_risk:
    # Risk heatmap points
    risk_points = pd.DataFrame({
        'lat': [36.0, 35.98, 36.02, 35.99, 36.01],
        'lon': [75.5, 75.52, 75.48, 75.51, 75.49],
        'risk': [85, 72, 68, 79, 91]
    })
    
    layers.append(
        pdk.Layer(
            "HeatmapLayer",
            risk_points,
            opacity=0.4,
            get_position=['lon', 'lat'],
            get_weight='risk',
            radiusPixels=60,
            colorRange=[
                [255, 255, 204],
                [255, 237, 160],
                [254, 217, 118],
                [254, 178, 76],
                [253, 141, 60],
                [252, 78, 42],
                [227, 26, 28],
                [177, 0, 38]
            ]
        )
    )

# View state
view_state = pdk.ViewState(
    latitude=36.0,
    longitude=75.5,
    zoom=11,
    pitch=45,
    bearing=0
)

# Create deck
r = pdk.Deck(
    layers=layers,
    initial_view_state=view_state,
    tooltip={
        "html": "<b>Location:</b> {name}<br/><b>Type:</b> {type}<br/><b>Risk:</b> {risk}",
        "style": {"backgroundColor": "steelblue", "color": "white"}
    },
    map_style="mapbox://styles/mapbox/satellite-streets-v11"
)

st.pydeck_chart(r)

# Statistics
st.markdown("---")
st.markdown("### 📊 Current Measurements")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Glacier Area", "48.3 km²", "-1.2 km²")

with col2:
    st.metric("Lake Volume", "2.4 M m³", "+0.3 M m³")

with col3:
    st.metric("Ice Thickness", "127 m", "-4 m")

with col4:
    st.metric("Melt Rate", "3.8 cm/day", "+0.5 cm/day")

# Data table
st.markdown("### 📋 Observation Points")

observations = pd.DataFrame({
    'Point ID': ['GP-01', 'GP-02', 'GP-03', 'GP-04', 'GL-01'],
    'Type': ['Glacier', 'Glacier', 'Glacier', 'Glacier', 'Lake'],
    'Elevation (m)': [4200, 4150, 4300, 4180, 3950],
    'Temperature (°C)': [1.2, 1.8, 0.8, 1.5, 3.2],
    'Risk Score': [72, 85, 68, 79, 91],
    'Status': ['⚠️ Warning', '🔴 Critical', '🟢 Normal', '⚠️ Warning', '🔴 Critical']
})

st.dataframe(observations, use_container_width=True)

# Legend
st.markdown("### 🗺️ Map Legend")
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("🔵 **Glacier Extent** - Current ice coverage")

with col2:
    st.markdown("💧 **Meltwater Lake** - Glacial lake formation")

with col3:
    st.markdown("🔥 **Risk Heatmap** - GLOF probability zones")