# Construction Site Erosion Control Preset
# Temporary erosion barriers that naturally degrade after vegetation establishes

EROSION_CONTROL_PRESET = {
    "name": "Biodegradable Silt Fence & Erosion Control",
    "description": "Construction site sediment barriers that degrade after 12-18 months",
    "optimal_composition": {
        "lignin": 0.40,       # High strength, slow degradation
        "hemp_fiber": 0.25,   # Reinforcement, natural fiber
        "PHA": 0.20,          # Structural polymer
        "starch": 0.15        # Porosity control
    },
    "environment": {
        "temperature": 15,       # Outdoor variable
        "humidity": 70,          # Variable weather
        "ph": 7.0,
        "uv_intensity": 400,     # Extreme UV exposure
        "microbial_density": 5e6,  # Lower than soil
        "oxygen": 0.21           # Atmospheric
    },
    "target_degradation_months": 15,
    "max_cost_per_kg": 2.00,   # Must compete with cheap polypropylene
    "mechanical_requirements": {
        "tensile_strength_mpa": 80,     # High strength for staking
        "water_permeability": "controlled",  # Filter sediment, pass water
        "uv_stability_months": 12,
        "burst_strength": "high"        # Withstand stormwater
    },
    "applications": ["silt_fences", "inlet_protection", "sediment_bags", "turbidity_curtain"]
}

# Novel concept: Hydro-seeding binder
# Biodegradable glue for hydro-seeding that holds seed to slopes
HYDROSEED_BINDER = {
    "name": "Biodegradable Hydro-Seeding Binder",
    "description": "Temporary adhesive for slope stabilization that washes away after germination",
    "composition": {
        "chitosan": 0.50,     # Natural adhesive, antimicrobial
        "starch": 0.35,       # Viscosity, degradable
        "glycerol": 0.15      # Plasticizer for flexibility
    },
    "function": "binds_seed_to_slope_4_6_weeks",
    "innovation": "eliminates_synthetic_polyacrylamide"
}
