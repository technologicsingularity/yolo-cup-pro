# Textile Fiber Preset  
# Biodegradable synthetic fibers for clothing and technical textiles

TEXTILE_FIBER_PRESET = {
    "name": "Biodegradable Synthetic Textile Fiber",
    "description": "Performance fibers that look/feel like polyester but biodegrade in compost",
    "optimal_composition": {
        "PLA": 0.50,              # Primary fiber polymer
        "PHA": 0.20,              # Softness, drape
        "chitosan": 0.15,         # Antimicrobial for activewear
        "bamboo_extract": 0.15    # Soft hand feel, adsorption
    },
    "fiber_properties": {
        "denier": 1.5,            # Fine yarn for clothing
        "tenacity_gpd": 4.5,      # Strength per denier
        "elongation_pct": 35,     # Stretch like polyester
        "moisture_regain": 0.5,   # % moisture absorption
        "melting_point_c": 165    # Ironable temperature
    },
    "environment": {
        "temperature": 25,
        "humidity": 65,
        "ph": 7.0,
        "uv_intensity": 100,      # Some sunlight exposure
        "microbial_density": 1e7,  # Compost environment
        "oxygen": 0.20
    },
    "target_degradation_months": 6,  # Industrial compost
    "max_cost_per_kg": 4.00,
    "applications": [
        "athletic_apparel",
        "fast_fashion_alternative", 
        "disposable_medical_gowns",
        "fishing_line",
        "carpet_backing"
    ]
}

# Novel concept: Temperature-responsive fiber
# Fiber that changes properties with body temperature
THERMORESPONSIVE_FIBER = {
    "name": "Smart Temperature-Responsive Biodegradable Fiber",
    "description": "Activewear fiber that opens pores when hot, closes when cold",
    "mechanism": "shape_memory_polymer_chitosan_blend",
    "transition_temperature_c": 32,  # Near skin temperature
    "benefits": ["self_ventilating", "reduces_sweat", "no_electronics_needed"]
}
