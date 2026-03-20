# Coral Nursery Substrate
# Biodegradable scaffolding for coral reef restoration

CORAL_NURSERY_SUBSTRATE = {
    "name": "Coral Nursery Substrate",
    "description": "Biodegradable scaffolding that supports coral growth then dissolves as reef establishes",
    "optimal_composition": {
        "starch": 0.30,
        "chitosan": 0.35,        # Biocompatible, mimics natural substrate
        "calcium_carbonate": 0.25, # Provides minerals for coral
        "porogen": 0.10          # Creates porous structure
    },
    "environment": {
        "temperature": 25,       # Tropical waters
        "salinity": "3.5%",      # Seawater
        "ph": 8.1,              # Ocean pH
        "uv_intensity": 250,     # Surface waters
        "wave_action": "moderate",
        "calcium_saturation": "high"
    },
    "substrate_properties": {
        "surface_texture": "micro_porous",
        "ph_neutral": True,
        "coral_polyp_attachment": "excellent",
        "structural_integrity_months": 18,
        "full_degradation_years": 3
    },
    "applications": ["reef_restoration", "coral_farms", "marine_reserves"],
    "innovation": "Provides initial structure, enriches water with calcium as it degrades"
}
