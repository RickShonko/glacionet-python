import pydeck as pdk

def create_glacier_map(glacier_data, lake_data, risk_points=None):
    """
    Create an interactive map with glacier and lake layers
    
    Args:
        glacier_data: GeoJSON data for glacier
        lake_data: GeoJSON data for lake
        risk_points: Optional DataFrame with risk heatmap points
    
    Returns:
        pydeck.Deck object
    """
    
    layers = []
    
    # Glacier layer
    glacier_layer = pdk.Layer(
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
    layers.append(glacier_layer)
    
    # Lake layer
    lake_layer = pdk.Layer(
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
    layers.append(lake_layer)
    
    # Risk heatmap (if provided)
    if risk_points is not None:
        heatmap_layer = pdk.Layer(
            "HeatmapLayer",
            risk_points,
            opacity=0.4,
            get_position=['lon', 'lat'],
            get_weight='risk',
            radiusPixels=60,
        )
        layers.append(heatmap_layer)
    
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
            "html": "<b>Location:</b> {name}<br/><b>Type:</b> {type}<br/><b>Area:</b> {area_km2} km²",
            "style": {"backgroundColor": "steelblue", "color": "white"}
        },
        map_style="mapbox://styles/mapbox/satellite-streets-v11"
    )
    
    return r

def create_simple_glacier_view(center_lat=36.0, center_lon=75.5, zoom=11):
    """Create a simple satellite view of glacier region"""
    
    view_state = pdk.ViewState(
        latitude=center_lat,
        longitude=center_lon,
        zoom=zoom,
        pitch=0,
        bearing=0
    )
    
    return pdk.Deck(
        initial_view_state=view_state,
        map_style="mapbox://styles/mapbox/satellite-v9"
    )