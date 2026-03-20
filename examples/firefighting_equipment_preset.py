# Firefighting Equipment Preset
# Heat-resistant bioplastic gear that degrades after use

FIREFIGHTING_EQUIPMENT = {
    "name": "Biodegradable Firefighting Equipment",
    "description": "Temporary protective gear that withstands heat during use, biodegrades after disposal",
    "optimal_composition": {
        "chitosan": 0.35,        # Heat resistant
        "starch": 0.25,          # Structure
        "silica_aerogel": 0.25,  # Thermal insulation
        "fire_retardant": 0.15   # Self-extinguishing
    },
    "heat_resistance": {
        "max_temp_c": 200,
        "duration_minutes": 30,
        "self_extinguishing": True
    },
    "degradation_after_use": {
        "trigger": "post_incident_wash",
        "timeline_days": 90
    },
    "applications": ["temporary_shelters", "protective_barriers", "water_containers", "hose_covers"],
    "benefit": "No contaminated gear disposal costs"
}
