# Microplastic Filter for Washing Machines
# Biodegradable filter that captures microplastics from laundry wastewater

MICROPLASTIC_FILTER = {
    "name": "Laundry Microplastic Filter",
    "description": "Washing machine filter cartridge that captures synthetic fibers",
    "optimal_composition": {
        "chitosan": 0.40,
        "starch": 0.30,
        "activated_carbon": 0.20,
        "binding_agent": 0.10
    },
    "filtration_performance": {
        "particle_size_captured": ">10_microns",
        "efficiency": "95%",
        "flow_rate": "15_L_per_minute",
        "capacity_loads": 100
    },
    "captured_materials": [
        "polyester_fibers",
        "nylon_particles", 
        "acrylic_fragments",
        "elastane_particles"
    ],
    "end_of_life": {
        "replacement_indicator": "pressure_drop_alert",
        "disposal": "industrial_compost",
        "degradation_time": "3_months",
        "captured_plastics": "separated_for_recycling"
    },
    "compatibility": {
        "universal_fit": True,
        "retrofittable": True,
        "no_tools_required": True
    },
    "impact": "Prevents 90% of microfiber pollution from laundry"
}
