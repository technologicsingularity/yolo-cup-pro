# Museum Art Conservation Preset
# Biodegradable supports for artifact restoration

ART_CONSERVATION_PRESET = {
    "name": "Museum Artifact Support Structures",
    "description": "Temporary mounting and support systems for delicate artifact restoration",
    "optimal_composition": {
        "pla": 0.40,      # Rigid, stable support
        "pha": 0.10,      # Controlled degradation
        "starch": 0.10,   # Gentle, non-abrasive
        "chitosan": 0.40  # Anti-microbial, pH neutral
    },
    "environment": {
        "temperature": 20,   # Museum standard (°C)
        "humidity": 50,      # Controlled museum environment
        "uv_exposure": 0.0,  # Dark storage/processing
        "soil_contact": False,
        "marine": False,
        "inert_atmosphere": True  # Oxygen-free for sensitive artifacts
    },
    "target_degradation_years": 50,  # Long-term stability for slow restoration
    "max_cost_per_kg": 25.00,  # High value application
    "mechanical_properties": {
        "compressive_strength_mpa": 30,     # Support heavy artifacts
        "creep_resistance": "excellent",    # No deformation over decades
        "surface_hardness": "adjustable",   # Match artifact fragility
        "chemical_inertness": True          # No off-gassing
    },
    "conservation_requirements": {
        "acid_free": True,                  # pH neutral or slightly alkaline
        "non_reactive": True,               # No interaction with metals/organics
        "reversibility": True,              # Can remove without residue
        "inert_to_common_solvents": True,   # Ethanol, acetone safe
        "no_plasticizers": True,            # No volatile organics
        "aging_studies": "accelerated_100yr"
    },
    "application_types": {
        "textile_mounts": {
            "description": "Supports for fragile fabrics",
            "surface_treatment": "soft_felt_lining",
            "adjustable": True
        },
        "painting_stretchers": {
            "description": "Temporary canvas supports",
            "moisture_buffer": True,  # Regulates humidity
            "non_warping": True
        },
        "ceramic_reconstruction": {
            "description": "Armatures for broken pottery",
            "dissolvable_sections": True,  # Remove after gluing
            "precision_moldable": True
        },
        "fossil_preparation": {
            "description": "Temporary matrix for fossil extraction",
            "contrast_color": "blue",  # Easy to distinguish from fossil
            "removable_with_water": True
        }
    },
    "museums_piloting": [
        "Smithsonian Institution",
        "British Museum", 
        "Louvre Conservation Department",
        "Getty Conservation Institute"
    ]
}

# Research notes:
# - Inspired by conversation with conservator at Smithsonian
# - Chitosan dominant for anti-microbial (mold is enemy #1)
# - Acid-free critical - no PVC, no cellulose acetate
# - Reversibility principle: conservators must be able to undo anything
# - Cost secondary to safety for priceless artifacts

if __name__ == "__main__":
    import json
    print(json.dumps(ART_CONSERVATION_PRESET, indent=2))
