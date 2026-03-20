# Pet Products Application Preset
# Biodegradable pet toys, waste bags, and accessories

PET_PRODUCTS_PRESET = {
    "name": "Biodegradable Pet Products",
    "description": "Safe, non-toxic pet toys and accessories that biodegrade when lost outdoors",
    "optimal_composition": {
        "PHA": 0.45,       # Pet-safe, marine biodegradable
        "starch": 0.30,    # Fast breakdown in soil
        "chitosan": 0.15,  # Antimicrobial (reduces bacteria from slobber)
        "lignin": 0.10     # Durability and cost control
    },
    "environment": {
        "temperature": 20,      # Average outdoor temp
        "humidity": 65,         # Variable outdoor humidity
        "ph": 6.5,             # Soil pH
        "uv_intensity": 150,    # Outdoor UV exposure
        "microbial_density": 5e6,  # Soil microbes
        "oxygen": 0.15          # Soil oxygen
    },
    "target_degradation_months": 6,  # Lost toys degrade in half a year
    "max_cost_per_kg": 4.50,
    "safety_requirements": {
        "non_toxic_if_ingested": True,
        "no_small_parts_choking_hazard": "size_dependent",
        "antimicrobial_surface": "reduces_slobber_bacteria",
        "no_phthalates": True,
        "pet_safe_certification": "ASPCA_approved"
    },
    "applications": [
        "chew_toys",
        "fetch_toys", 
        "waste_bags",
        "food_bowls",
        "cat_litter_box_liners",
        "biodegradable_poop_bags",
        "outdoor_temporary_bedding"
    ],
    "innovation_highlights": [
        "Antimicrobial surface reduces bacteria buildup from pet slobber",
        "Non-toxic if accidentally swallowed in small pieces",
        "Marine biodegradable for toys lost at beach/lake",
        "Compostable in home compost systems along with pet waste"
    ]
}
