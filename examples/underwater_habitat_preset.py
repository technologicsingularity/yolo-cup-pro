# Underwater Habitat Construction Preset
# Biodegradable materials for temporary underwater structures

UNDERWATER_HABITAT_PRESET = {
    "name": "Biodegradable Underwater Habitat Materials",
    "description": "Temporary underwater construction that dissolves when mission complete",
    "optimal_composition": {
        "PHA": 0.45,       # Marine biodegradable backbone
        "chitosan": 0.30,  # Strength and antimicrobial
        "starch": 0.20,    # Fast initial breakdown
        "lignin": 0.05     # UV protection for surface elements
    },
    "environment": {
        "temperature": 4,        # Deep ocean temp
        "humidity": 100,         # Fully submerged
        "ph": 8.1,              # Ocean pH
        "uv_intensity": 0,       # No UV at depth
        "pressure": 100,         # 100 atmospheres (deep sea)
        "microbial_density": 1e8, # High marine bacterial activity
        "oxygen": 0.02,          # Hypoxic conditions
        "salinity": 35          # PSU (practical salinity units)
    },
    "target_degradation_years": 10,
    "max_cost_per_kg": 8.00,
    "mechanical_requirements": {
        "compressive_strength_mpa": 30,
        "water_absorption_max": 0.05,  # Must resist waterlogging initially
        "biofouling_resistance": "3_years",  # Stay clean during use
        "pressure_rating": "100_bar"
    },
    "applications": [
        "temporary_research_habitats",
        "underwater_construction_formwork",
        "coral_nursery_structures",
        "marine_archaeology_supports",
        "offshore_wind_farm_temporary_platforms"
    ],
    "dissolution_trigger": "ph_change_or_enzyme_release"
}

# Novel concept: Pressure-activated degradation
PRESSURE_TRIGGERED_DEGRADATION = {
    "name": "Pressure-Triggered Biodegradation",
    "description": "Material stable at surface but degrades rapidly when submerged to depth",
    "mechanism": "encapsulated_enzymes_release_at_pressure_threshold",
    "threshold_bar": 10,
    "surface_stable_years": 50,
    "deep_sea_degradation_months": 6,
    "use_case": "surface_transport_then_underwater_deployment"
}
