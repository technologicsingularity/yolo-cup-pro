# Personal Care & Cosmetics Application Preset
# Biodegradable applicators, cotton swab alternatives, temporary tattoos

PERSONAL_CARE_PRESET = {
    "name": "Biodegradable Personal Care Products",
    "description": "Single-use personal care items that eliminate microplastic pollution from bathrooms",
    "optimal_composition": {
        "PHA": 0.40,       # Marine biodegradable for wash-off products
        "starch": 0.30,    # Fast breakdown
        "chitosan": 0.20,  # Antimicrobial, skin-compatible
        "lignin": 0.10     # Natural color, cost control
    },
    "environment": {
        "temperature": 20,      # Ambient/bathroom
        "humidity": 70,         # Bathroom humidity
        "ph": 6.5,             # Near neutral
        "uv_intensity": 10,     # Indoor
        "microbial_density": 1e5,  # Bathroom environment
        "oxygen": 0.15          
    },
    "target_degradation_months": 6,
    "max_cost_per_kg": 6.00,
    "skin_safety": {
        "hypoallergenic": True,
        "dermatologically_tested": True,
        "no_microplastics": True,
        "compostable_after_use": True
    },
    "applications": [
        "cotton_swab_alternatives",
        "makeup_applicators",
        "temporary_tattoo_backing",
        "face_mask_substrates",
        "exfoliating_beads_alternative",
        "toothbrush_handles",
        "floss_picks",
        "razor_handle_coatings",
        "shampoo_bar_dishes",
        "soap_lift_pads"
    ],
    "environmental_impact": [
        "Eliminates plastic cotton swab stems found in oceans",
        "Replaces microplastic glitter and beads",
        "Reduces bathroom plastic waste stream",
        "Marine biodegradable for products washed down drain"
    ]
}
