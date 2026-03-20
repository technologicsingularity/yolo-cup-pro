# Electronics Packaging Preset
# Anti-static, biodegradable packaging for sensitive electronics

ELECTRONICS_PACKAGING_PRESET = {
    "name": "Biodegradable Anti-Static Electronics Packaging",
    "description": "ESD-safe foam and films that replace petroleum-based packaging",
    "optimal_composition": {
        "PLA": 0.35,              # Base structure
        "starch": 0.25,           # Foaming agent, cost reduction
        "carbon_black": 0.15,     # Conductivity for ESD protection
        "chitosan": 0.15,         # Antimicrobial, moisture barrier
        "natural_rubber": 0.10    # Cushioning, flexibility
    },
    "environment": {
        "temperature": 22,        # Warehouse/retail
        "humidity": 50,           # Controlled storage
        "ph": 7.0,
        "uv_intensity": 50,       # Indoor only
        "microbial_density": 1e4,  # Low (indoor)
        "oxygen": 0.21
    },
    "target_degradation_months": 24,  # Shelf-stable for 2 years
    "max_cost_per_kg": 4.50,
    "functional_requirements": {
        "surface_resistivity": "10^6_to_10^9_ohms",  # ESD safe
        "cushioning_factor": 3.5,   # Protect from drops
        "moisture_barrier": "moderate",
        "outgassing": "low"        # For aerospace electronics
    },
    "applications": [
        "circuit_board_trays",
        "chip_shipping_foam", 
        "anti_static_bags",
        "hard_drive_packaging",
        "smartphone_in_box"
    ]
}

# Novel concept: Dissolvable circuit board
# Temporary circuits for biodegradable electronics
DISSOLVABLE_CIRCUIT_SUBSTRATE = {
    "name": "Transient Electronics Substrate",
    "description": "Circuit board material that dissolves in water after device end-of-life",
    "innovation": "zero_e_waste_transient_electronics",
    "composition": {
        "nanocellulose": 0.60,    # Structural, dissolvable
        "silk_fibroin": 0.30,     # Flexible substrate
        "magnesium_oxide": 0.10   # Slight conductivity enhancement
    },
    "dissolution_time": "24_hours_in_water",
    "applications": ["environmental_sensors", "medical_implants", "disposable_circuits"]
}
