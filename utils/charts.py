import plotly.graph_objects as go
import plotly.express as px
import pandas as pd

def create_meltwater_chart(forecast_data, days=30):
    """
    Create meltwater discharge forecast chart
    
    Args:
        forecast_data: List of discharge values
        days: Number of days to display
    
    Returns:
        plotly Figure object
    """
    
    df = pd.DataFrame({
        'Day': list(range(1, days + 1)),
        'Discharge (m³/s)': forecast_data[:days]
    })
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=df['Day'],
        y=df['Discharge (m³/s)'],
        mode='lines',
        name='Predicted Discharge',
        line=dict(color='#1976d2', width=3),
        fill='tozeroy',
        fillcolor='rgba(25, 118, 210, 0.2)'
    ))
    
    # Add critical threshold
    fig.add_hline(
        y=35,
        line_dash="dash",
        line_color="red",
        annotation_text="Critical Threshold",
        annotation_position="right"
    )
    
    fig.update_layout(
        height=400,
        xaxis_title="Days from Now",
        yaxis_title="Discharge (m³/s)",
        hovermode='x unified',
        margin=dict(l=20, r=20, t=20, b=20)
    )
    
    return fig

def create_area_trend_chart(area_history, months):
    """
    Create glacier area trend chart
    
    Args:
        area_history: List of area values
        months: List of month names
    
    Returns:
        plotly Figure object
    """
    
    df = pd.DataFrame({
        'Month': months,
        'Area (km²)': area_history
    })
    
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        x=df['Month'],
        y=df['Area (km²)'],
        marker_color='#42a5f5',
        marker_line_color='#1976d2',
        marker_line_width=1.5,
        name='Glacier Area'
    ))
    
    fig.update_layout(
        height=400,
        xaxis_title="Month (2024)",
        yaxis_title="Area (km²)",
        showlegend=False,
        margin=dict(l=20, r=20, t=20, b=20)
    )
    
    return fig

def create_risk_gauge(risk_score):
    """
    Create risk score gauge
    
    Args:
        risk_score: Risk value between 0 and 1
    
    Returns:
        plotly Figure object
    """
    
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=risk_score * 100,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': "GLOF Risk Score", 'font': {'size': 24}},
        gauge={
            'axis': {'range': [None, 100], 'tickwidth': 1},
            'bar': {'color': "darkred" if risk_score > 0.7 else "orange"},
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
    
    fig.update_layout(
        height=300,
        margin=dict(l=20, r=20, t=50, b=20)
    )
    
    return fig

def create_temperature_anomaly_chart(years, anomalies):
    """
    Create temperature anomaly trend chart
    
    Args:
        years: List of years
        anomalies: List of temperature anomaly values
    
    Returns:
        plotly Figure object
    """
    
    df = pd.DataFrame({
        'Year': years,
        'Anomaly (°C)': anomalies
    })
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=df['Year'],
        y=df['Anomaly (°C)'],
        mode='lines',
        line=dict(color='#d32f2f', width=2),
        fill='tozeroy',
        fillcolor='rgba(211, 47, 47, 0.2)',
        name='Temperature Anomaly'
    ))
    
    fig.add_hline(
        y=0,
        line_dash="solid",
        line_color="gray",
        annotation_text="Baseline"
    )
    
    fig.update_layout(
        height=400,
        xaxis_title="Year",
        yaxis_title="Temperature Anomaly (°C)",
        hovermode='x unified',
        margin=dict(l=20, r=20, t=20, b=20)
    )
    
    return fig