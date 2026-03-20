# Space Agriculture Growing Medium
# Biodegradable plant support for space stations and Mars missions

SPACE_AGRICULTURE = {
    "name": "Space Agriculture Growing Medium",
    "description": "Biodegradable plant support that provides nutrients then breaks down",
    "optimal_composition": {
        "starch": 0.35,
        "lignin": 0.25,
        "PHA": 0.20,
        "chitosan": 0.15,
        "PLA": 0.05
    },
    "space_environment": {
        "microgravity_adapted": True,
        "radiation_resistant": True,
        "closed_loop": True
    },
    "mars_specific": {
        "regolith_compatibility": True,
        "low_pressure_stable": True
    },
    "applications": ["ISS_gardens", "Mars_habitats", "lunar_bases", "deep_space"]
}
