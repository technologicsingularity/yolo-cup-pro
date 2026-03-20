# Fishing Gear Application Preset
# Optimized for marine degradation (salt water, UV, marine microbes)

FISHING_GEAR_PRESET = {
    "name": "Biodegradable Fishing Gear",
    "description": "Ghost net alternative that degrades in ocean within 5 years",
    "optimal_composition": {
        "PHA": 0.50,      # Marine biodegradable
        "starch": 0.30,   # Fast breakdown
        "chitosan": 0.15, # Strength
        "lignin": 0.05    # Cost control
    },
    "environment": {
        "temperature": 15,      # Ocean temp
        "humidity": 85,         # Salt water
        "ph": 8.0,             # Slightly basic (ocean)
        "uv_intensity": 200,    # High surface UV
        "microbial_density": 1e7,  # Marine microbes
        "oxygen": 0.05          # Low oxygen (subsurface)
    },
    "target_degradation_years": 5,
    "max_cost_per_kg": 5.00,
    "mechanical_requirements": {
        "tensile_strength_mpa": 50,
        "elasticity": "high",
        "knot_strength": "excellent"
    }
}
