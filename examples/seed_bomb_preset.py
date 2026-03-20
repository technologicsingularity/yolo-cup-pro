# Biodegradable Seed Bombs
# Restoration capsules for reforestation and wildflower meadows

SEED_BOMB_PRESET = {
    "name": "Biodegradable Seed Bomb",
    "description": "Aerial deployment capsules for large-scale restoration",
    "optimal_composition": {
        "clay": 0.35,            # Protective shell
        "compost": 0.30,         # Initial nutrients
        "starch": 0.20,          # Binding
        "seed_mix": 0.10,        # Native species
        "mycorrhizae": 0.05      # Fungal partners
    },
    "delivery_specs": {
        "drop_height_max": "500_feet",
        "impact_resistance": "survives_ground_contact",
        "aerial_deployable": True,
        "drone_compatible": True
    },
    "germination_support": {
        "moisture_retention_days": 14,
        "nutrient_release_weeks": 4,
        "shell_degradation": "2_months"
    },
    "applications": ["wildfire_restoration", "meadow_creation", "erosion_control", "pollinator_corridors"],
    "scale": "millions_of_units"
}
