# Food Packaging Preset
# Direct food contact packaging - wraps, trays, films

FOOD_PACKAGING_PRESET = {
    "name": "Edible/Biodegradable Food Packaging",
    "description": "Food contact packaging that biodegrades or can even be eaten",
    "optimal_composition": {
        "starch": 0.40,           # Base film former
        "chitosan": 0.25,         # Antimicrobial, barrier
        "beeswax": 0.15,          # Moisture barrier, edible
        "cellulose": 0.15,        # Strength
        "glycerol": 0.05          # Plasticizer
    },
    "food_safety": {
        "fda_status": "GRAS",     # Generally Recognized As Safe
        "migration_limits": "compliant",
        "allergens": "none",
        "edible": True            # Can be eaten with food
    },
    "barrier_properties": {
        "oxygen_transmission": "low",     # Prevents oxidation
        "moisture_vapor": "medium",       # Prevents sogginess
        "oil_grease": "high",             # Fatty foods safe
        "aroma": "good"                   # Prevents flavor loss
    },
    "environment": {
        "temperature": 5,         # Refrigerated/frozen
        "humidity": 85,           # High in fridge
        "ph": 6.0,               # Slightly acidic (food contact)
        "microbial_density": 1e5,  # Controlled food safety
        "oxygen": 0.05            # Modified atmosphere
    },
    "target_degradation_days": 30,  # Home compost
    "max_cost_per_kg": 3.00,
    "applications": [
        "sandwich_wraps",
        "fruit_protection",
        "single_serve_packets", 
        "takeout_containers",
        "coffee_cup_lining"
    ]
}

# Novel concept: Smart spoilage indicator
# Packaging that changes color when food spoils
SPOILAGE_INDICATOR_FILM = {
    "name": "Biodegradable Smart Spoilage Indicator Film",
    "description": "Film containing natural pH indicators that react to food decomposition gases",
    "indicator_system": "anthocyanin_extract_blueberry",
    "triggers": ["ammonia_from_proteins", "hydrogen_sulfide", "volatile_acids"],
    "color_change": "purple_to_yellow_when_spoiling",
    "shelf_life_extension": "reduces_food_waste_20_30_pct",
    "biodegradable_base": "chitosan_starch_matrix"
}
