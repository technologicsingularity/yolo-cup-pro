# Disaster Relief Temporary Shelter Preset
# Emergency housing that biodegrades after use

DISASTER_RELIEF_PRESET = {
    "name": "Emergency Shelter Panels",
    "description": "Rapid-deployment shelter panels that degrade after 6-12 months",
    "optimal_composition": {
        "pla": 0.25,      # Weather resistance
        "pha": 0.20,      # Degradation control
        "starch": 0.45,   # Low cost, fast production
        "chitosan": 0.10  # Mold resistance
    },
    "environment": {
        "temperature": 30,   # Tropical/subtropical disaster zones (°C)
        "humidity": 85,      # Post-flood/hurricane conditions
        "uv_exposure": 0.9,  # No shade in disaster areas
        "soil_contact": True,
        "marine": False,
        "monsoon_resistant": True
    },
    "target_degradation_years": 0.5,  # 6 months - bridge to permanent housing
    "max_cost_per_kg": 1.50,  # Must be cheaper than tarps
    "mechanical_properties": {
        "tensile_strength_mpa": 25,     # Wind resistance
        "impact_resistance": "high",    # Debris protection
        "thermal_insulation_r": 2.0,    # R-value for climate control
        "waterproof_rating": "IP54"     # Rain protection
    },
    "deployment_specs": {
        "panel_size_m": "1.2 x 2.4",    # Standard plywood size
        "weight_per_panel_kg": 4.5,     # One-person carry
        "assembly_time_minutes": 15,    # Per panel, no tools
        "interlocking": True,           # No fasteners needed
        "foldable": True                # Compact shipping
    },
    "safety_features": {
        "fire_retardant": True,         # Important in refugee camps
        "non_toxic": True,              # Safe for children
        "mold_resistant": True,         # Wet climate survival
        "pest_resistant": True          # Insect repellent additives
    },
    "humanitarian_use_cases": [
        "Earthquake relief",
        "Hurricane/Typhoon shelters", 
        "Refugee camps",
        "Temporary housing during reconstruction",
        "Field hospitals"
    ]
}

# Research notes:
# - Inspired by IKEA Foundation's Better Shelter project
# - Key challenge: balance 6-month durability with biodegradability
# - Cost target: compete with $50 tarps at scale
# - Flat-pack design for air-drop deployment
# - No tool assembly critical for disaster scenarios

if __name__ == "__main__":
    import json
    print(json.dumps(DISASTER_RELIEF_PRESET, indent=2))
