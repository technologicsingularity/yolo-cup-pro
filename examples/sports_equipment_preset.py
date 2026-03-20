# Sports Equipment Application Preset
# Biodegradable golf tees, temporary marking paint, ball markers

SPORTS_EQUIPMENT_PRESET = {
    "name": "Biodegradable Sports Equipment",
    "description": "Eco-friendly sports accessories that leave no trace on courses and fields",
    "optimal_composition": {
        "PLA": 0.35,       # Strength for impact resistance
        "PHA": 0.25,       # Flexibility and biodegradability
        "starch": 0.25,    # Cost reduction and fast breakdown
        "chitosan": 0.10,  # UV resistance for outdoor use
        "lignin": 0.05     # Natural color, UV protection
    },
    "environment": {
        "temperature": 22,      # Average outdoor temp
        "humidity": 60,         # Variable
        "ph": 6.8,             # Soil pH on courses/fields
        "uv_intensity": 180,    # High outdoor UV
        "microbial_density": 3e6,  # Soil microbes
        "oxygen": 0.18          
    },
    "target_degradation_months": 3,  # Seasonal sports cycle
    "max_cost_per_kg": 3.50,
    "mechanical_requirements": {
        "impact_resistance": "high",  # For golf tees, ball strikes
        "compression_strength": "medium",
        "uv_stability_during_use": "3_months_minimum"
    },
    "applications": [
        "golf_tees",
        "ball_markers",
        "temporary_course_markers", 
        "field_line_markers",
        "training_cones",
        "disposable_scorecard_pencils",
        "fishing_bobber_floats",
        "hiking_trail_markers"
    ],
    "sustainability_benefits": [
        "Golf tees break instead of damaging mower blades",
        "Lost tees biodegrade before next season",
        "No plastic litter on pristine courses",
        "Trail markers degrade after event completion"
    ]
}
