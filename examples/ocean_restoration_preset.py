# Ocean Cleanup & Restoration Preset
# Materials that actively help clean oceans as they degrade

OCEAN_RESTORATION_PRESET = {
    "name": "Ocean-Restoring Biodegradable Materials",
    "description": "Materials that absorb pollutants/oil and release beneficial compounds as they degrade",
    "optimal_composition": {
        "chitosan": 0.30,              # Heavy metal absorption
        "modified_starch": 0.25,       # Oil absorption
        "seaweed_extract": 0.20,       # Marine nutrients on release
        "biochar": 0.15,               # Microplastic absorption
        "calcium_carbonate": 0.10      # pH buffering for acidification
    },
    "ocean_environment": {
        "temperature": 10,              # Deep ocean average
        "salinity": 35,                 # PSU (practical salinity units)
        "ph": 8.1,                     # Ocean pH (declining)
        "pressure_bar": 100,            # Deep sea
        "oxygen": 0.02                  # Oxygen minimum zones
    },
    "active_functions": {
        "oil_spill_cleanup": "absorbs_10x_weight_in_oil",
        "heavy_metals": "chelates_lead_mercury_cadmium",
        "ocean_acidification": "slow_release_calcium_carbonate",
        "microplastics": "captures_and_concentrates_for_removal"
    },
    "target_degradation_months": 6,
    "max_cost_per_kg": 6.00,
    "applications": [
        "oil_spill_response_booms",
        "coral_restoration_substrates",
        "fishing_gear_that_restores",
        "marine_research_equipment",
        "coastal_protection_that_grows_oysters"
    ]
}

# Novel concept: Coral reef seeding structures
CORAL_SEEDING_STRUCTURE = {
    "name": "Biodegradable Coral Nursery Structures",
    "description": "Temporary scaffold for coral fragments that provides nutrients as it dissolves",
    "innovation": "releases_calcium_and_alkalinity_as_degrades",
    "composition": {
        "calcium_carbonate": 0.40,
        "aragonite": 0.30,
        "chitosan": 0.20,
        "coral_symbiont_nutrients": 0.10
    },
    "degradation_profile": "6_month_scaffold_then_becomes_substrate"
}
