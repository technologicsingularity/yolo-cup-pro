# Agricultural Mulch Film Preset
# Biodegradable plastic mulch for farming - replaces petroleum-based PE mulch

AGRICULTURAL_MULCH_PRESET = {
    "name": "Biodegradable Agricultural Mulch Film",
    "description": "Soil-degradable mulch for row crops that breaks down into safe organic matter",
    "optimal_composition": {
        "starch": 0.45,      # Fast soil degradation, low cost
        "PLA": 0.25,         # Structural integrity
        "PBAT": 0.20,        # Flexibility, elongation
        "lignin": 0.10       # UV resistance, cost control
    },
    "environment": {
        "temperature": 20,      # Soil temp varies 15-30°C
        "humidity": 75,         # Soil moisture
        "ph": 6.5,             # Slightly acidic (agricultural soils)
        "uv_intensity": 300,    # High field exposure
        "microbial_density": 1e8,  # Rich soil microbiome
        "oxygen": 0.15          # Moderate soil aeration
    },
    "target_degradation_months": 3,  # Single growing season
    "max_cost_per_kg": 3.50,
    "mechanical_requirements": {
        "tensile_strength_mpa": 20,
        "elongation_at_break": 300,  # Must stretch without tearing
        "puncture_resistance": "medium",
        "uv_stability_weeks": 12   # Must last full season
    },
    "regulatory_requirements": {
        "soil_safety": "no_heavy_metals",
        "degradation_products": "non_phytotoxic",
        "certification": "OK_compost_SOIL"
    },
    "applications": ["strawberry_fields", "vegetable_rows", "organic_farming", "weed_control"]
}

# Novel concept: Seed-embedded mulch
# Mulch that contains seeds and degrades to release them
SEED_EMBEDDED_MULCH = {
    "name": "Living Mulch - Seed Embedded Bioplastic",
    "description": "Mulch film containing cover crop seeds that releases them as it degrades",
    "innovation": "Self-planting cover crop - no tillage needed",
    "composition_variant": {
        "starch": 0.50,
        "chitosan": 0.20,    # Natural seed coating compatibility
        "PLA": 0.20,
        "biochar": 0.10      # Adds nutrients as it degrades
    },
    "degradation_profile": "delayed_burst",  # Stays intact 4-6 weeks, then rapid degradation
    "seed_compatibility": ["clover", "vetch", "rye", "buckwheat"]
}
