# Temporary Underwater Construction Forms
# Formwork for concrete underwater that dissolves after curing

UNDERWATER_CONSTRUCTION_FORMS = {
    "name": "Temporary Underwater Construction Forms",
    "description": "Bioplastic formwork for underwater concrete placement that dissolves after curing",
    "optimal_composition": {
        "starch": 0.40,
        "chitosan": 0.30,        # Salt water stable temporarily
        "cellulose": 0.20,       # Structural integrity
        "retardant": 0.10        # Controls dissolution rate
    },
    "structural_requirements": {
        "concrete_holding_pressure": "can_withstand_pour",
        "underwater_stability_hours": 72,
        "formwork_removal": "none_needed"
    },
    "marine_environment": {
        "salt_water_compatible": True,
        "tide_resistant": True,
        "wave_action_stable": "moderate"
    },
    "dissolution_profile": {
        "concrete_curing_support": "7_days",
        "initial_breakdown": "14_days",
        "full_dissolution": "60_days",
        "marine_safe_byproducts": True
    },
    "applications": ["bridge_piers", "marine_foundations", "reef_structures", "dolphins"],
    "innovation": "Eliminates formwork removal costs in underwater construction"
}
