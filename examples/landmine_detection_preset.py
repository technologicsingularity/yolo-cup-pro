# Landmine Detection Sensor
# Biodegradable sensor that detects explosive vapors then degrades

LANDMINE_DETECTION_SENSOR = {
    "name": "Biodegradable Landmine Detector",
    "description": "Aerial-dropped sensors that detect explosives and biodegrade after use",
    "optimal_composition": {
        "starch": 0.35,
        "PHA": 0.30,
        "sensor_compound": 0.25,
        "electronics": 0.10
    },
    "detection_capabilities": {
        "tnt_vapor": "parts_per_trillion",
        "rdx": True,
        "petn": True,
        "range": "10_meters",
        "false_positive_rate": "<1%"
    },
    "deployment": {
        "method": "drone_dispersed",
        "density_per_km2": 1000,
        "activation_time": "48_hours",
        "signal_transmission": "lora_mesh_network"
    },
    "lifecycle": {
        "active_monitoring": "90_days",
        "degradation_trigger": "post_clearance_certification",
        "full_degradation": "6_months",
        "no_trace_left": True
    },
    "applications": ["post_conflict_zones", "mine_clearance", "border_security", "archaeological_sites"],
    "humanitarian_impact": "Safe clearance without permanent sensor pollution"
}
