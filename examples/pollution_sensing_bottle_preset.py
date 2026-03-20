# Pollution-Sensing Water Bottle
# Water bottle that changes color when it detects contaminants

POLLUTION_SENSING_BOTTLE = {
    "name": "Pollution-Sensing Water Bottle",
    "description": "Biodegradable water bottle that changes color when contaminants are detected",
    "optimal_composition": {
        "starch": 0.45,
        "chitosan": 0.25,
        "indicator_compound": 0.20,
        "bioplasticizer": 0.10
    },
    "sensing_capabilities": {
        "heavy_metals": ["lead", "mercury", "arsenic"],
        "ph_changes": True,
        "bacterial_contamination": True,
        "chemical_indicators": ["nitrates", "phosphates"]
    },
    "indicator_mechanism": {
        "heavy_metals": "color_change_red",
        "bacteria": "turbidity_increase",
        "ph": "graduated_color_scale"
    },
    "degradation_after_use": "6_months_compost",
    "applications": ["hiking", "international_travel", "disaster_relief", "remote_communities"],
    "innovation": "Single-use safety indicator that doesn't create permanent waste"
}
