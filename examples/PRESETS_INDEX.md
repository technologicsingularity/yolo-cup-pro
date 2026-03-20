# YOLO Cup Pro - Application Presets Index

## Available Presets

### Traditional Applications
- **Fishing Gear** (`fishing_gear_preset.py`) - Marine-degradable fishing equipment
- **Medical Implants** (`medical_preset.py`) - Bioresorbable medical devices

### Industrial Applications  
- **Agricultural Mulch** (`agricultural_mulch_preset.py`) - Soil-degradable farm films
- **Construction Erosion Control** (`construction_erosion_preset.py`) - Sediment barriers
- **Electronics Packaging** (`electronics_packaging_preset.py`) - ESD-safe biodegradable packaging

### Consumer Applications
- **Textile Fibers** (`textile_fiber_preset.py`) - Biodegradable synthetic fabrics
- **Food Packaging** (`food_packaging_preset.py`) - Edible/food-safe packaging

### Cutting-Edge Applications
- **Space Materials** (`space_application_preset.py`) - Re-entry safe & Mars-compatible
- **Ocean Restoration** (`ocean_restoration_preset.py`) - Pollution-absorbing materials

## Usage

```python
from examples.fishing_gear_preset import FISHING_GEAR_PRESET
from yolo_cup_pro import run_simulation

# Load preset config
config = FISHING_GEAR_PRESET

# Run simulation with preset parameters
time_series, stats = run_simulation(
    config['optimal_composition'],
    years=config['target_degradation_years'],
    temperature=config['environment']['temperature'],
    humidity=config['environment']['humidity']
)
```

## Novel Research Ideas

See `research/novel_research_ideas.py` for experimental concepts including:
- Bioluminescent packaging
- Self-healing concrete
- Programmable degradation
- Shape-memory sutures
- And more...
