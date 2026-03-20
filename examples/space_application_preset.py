# Space Application Preset
# Materials for space missions that degrade safely upon atmospheric re-entry or on Mars

SPACE_PRESET = {
    "name": "Biodegradable Space Materials",
    "description": "Materials for space missions - burn up safely in re-entry or degrade on Mars",
    "optimal_composition": {
        "aerogel": 0.30,          # Lightweight insulation
        "nanocellulose": 0.25,    # Structure, burns clean
        "chitosan": 0.25,         # Self-healing potential
        "basalt_fiber": 0.20      # From Mars regolith
    },
    "mars_environment": {
        "temperature": -60,       # Average Mars surface
        "humidity": 0.03,         # Extremely dry
        "ph": 7.5,               # Martian soil pH
        "uv_intensity": 1000,     # No atmosphere shielding
        "radiation": "high",      # Cosmic rays
        "oxygen": 0.001           # Trace only
    },
    "earth_reentry": {
        "ablative_properties": "clean_burn_no_debris",
        "degradation_temp_c": 1500,  # Complete combustion
        "residue": "none"         # No orbital debris
    },
    "applications": [
        "disposable_satellite_components",
        "mars_habitat_temporary_structures",
        "reentry_shielding",
        "space_debris_mitigation",
        "radiation_shielding_panels"
    ]
}

# Novel concept: In-situ Mars bioplastic production
MARS_ISRU_BIOPLASTIC = {
    "name": "Mars ISRU Bioplastic Production",
    "description": "Bioplastics made from Martian CO2 and water using cyanobacteria",
    "feedstock": ["martian_co2", "subsurface_water_ice", "regolith_nutrients"],
    "production_method": "cyanobacteria_photobioreactors",
    "output_polymers": ["PHB", "cellulose", "chitin"],
    "use_case": "manufacture_structures_on_mars_without_earth_shipments"
}
