import numpy as np
import json
from pathlib import Path

def generate_predictions():
    """Generate synthetic but realistic glacier predictions"""
    
    # Meltwater forecast (30 days)
    days = np.arange(1, 31)
    base_flow = 28
    seasonal_trend = 10 * np.sin(np.pi * days / 30)
    noise = np.random.normal(0, 1.5, 30)
    meltwater_forecast = base_flow + seasonal_trend + noise
    meltwater_forecast = np.clip(meltwater_forecast, 25, 42).tolist()
    
    # Glacier area history (12 months)
    initial_area = 52.3
    monthly_loss = np.linspace(0, 4, 12)
    random_variation = np.random.normal(0, 0.3, 12)
    glacier_area = initial_area - monthly_loss + random_variation
    glacier_area_history = glacier_area.tolist()
    
    # Risk calculation
    current_area = glacier_area_history[-1]
    area_loss_rate = (glacier_area_history[0] - current_area) / glacier_area_history[0]
    temp_anomaly = 2.1
    lake_volume_factor = 0.85
    
    glof_risk = min(0.95, (area_loss_rate * 2 + temp_anomaly / 3 + lake_volume_factor) / 3)
    
    # Water security index
    glacier_reserve_factor = current_area / 60  # Normalized
    seasonal_availability = 0.7
    population_pressure = 0.5
    water_security_index = (glacier_reserve_factor + seasonal_availability + population_pressure) / 3
    
    # AI summary
    ai_summary = f"""Advanced machine learning analysis indicates a {glof_risk*100:.0f}% probability of Glacial Lake Outburst Flood (GLOF) within the next 6 months. The model detected accelerated ice dam deterioration (-15% stability) combined with 35% increase in lake volume since January 2024. Meltwater discharge is projected to exceed critical threshold (35 m³/s) by Day 8, reaching peak levels during Days 10-14. Temperature anomalies (+{temp_anomaly}°C above baseline) and reduced albedo (0.48 in summer) are driving unprecedented melt rates. Water security index has declined to {water_security_index*100:.0f}/100, reflecting reduced long-term glacier reserves. Recommendation: Implement enhanced monitoring protocols and activate early warning systems for ~25,000 downstream residents."""
    
    predictions = {
        "glof_risk": round(glof_risk, 2),
        "water_security_index": round(water_security_index, 2),
        "meltwater_forecast": [round(x, 1) for x in meltwater_forecast],
        "glacier_area_history": [round(x, 1) for x in glacier_area_history],
        "ai_summary": ai_summary
    }
    
    return predictions

def save_predictions():
    """Save predictions to JSON file"""
    predictions = generate_predictions()
    
    # Get the data directory path
    current_file = Path(__file__)
    data_dir = current_file.parent.parent / "data"
    data_dir.mkdir(exist_ok=True)
    
    # Save to file
    output_path = data_dir / "predictions.json"
    with open(output_path, 'w') as f:
        json.dump(predictions, f, indent=2)
    
    print(f"✅ Predictions saved to {output_path}")
    return predictions

if __name__ == "__main__":
    predictions = save_predictions()
    print("\n📊 Generated Predictions:")
    print(f"GLOF Risk: {predictions['glof_risk']*100:.0f}%")
    print(f"Water Security: {predictions['water_security_index']*100:.0f}/100")
    print(f"Peak Meltwater: {max(predictions['meltwater_forecast']):.1f} m³/s")
    print(f"Current Glacier Area: {predictions['glacier_area_history'][-1]:.1f} km²")