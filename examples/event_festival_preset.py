# Event & Festival Supplies Application Preset
# Biodegradable wristbands, cups, temporary signage

EVENT_FESTIVAL_PRESET = {
    "name": "Biodegradable Event & Festival Supplies",
    "description": "Single-use event materials that leave no trace after the party ends",
    "optimal_composition": {
        "PLA": 0.30,       # Printability for wristbands/tickets
        "PHA": 0.35,       # Flexibility for wristbands
        "starch": 0.25,    # Cost control for bulk orders
        "chitosan": 0.10   # Antimicrobial for shared items
    },
    "environment": {
        "temperature": 25,      # Outdoor festival temps
        "humidity": 70,         # Crowd humidity
        "ph": 6.5,             # Ground/soil
        "uv_intensity": 200,    # High outdoor exposure
        "microbial_density": 5e6,  # Trampled ground
        "oxygen": 0.18          
    },
    "target_degradation_weeks": 4,  # Degrades within a month after event
    "max_cost_per_kg": 3.00,  # Bulk event pricing
    "printability": {
        "supports_thermal_printing": True,
        "supports_inkjet": True,
        "supports_screen_print": True,
        "waterproof_during_event": "48_hours"
    },
    "applications": [
        "festival_wristbands",
        "temporary_event_badges",
        "outdoor_signage",
        "directional_arrows",
        "stage_markers",
        "vip_passes",
        "meal_vouchers",
        "temporary_cups",
        "food_serviceware",
        "confetti_alternative",
        "balloon_alternatives"
    ],
    "event_logistics": [
        "No cleanup crew needed for wristbands",
        "Signage degrades naturally after event",
        "No microplastic confetti pollution",
        "Compostable on-site if venue has facilities"
    ]
}
