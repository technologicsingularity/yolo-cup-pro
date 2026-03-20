#!/usr/bin/env python3
"""
YOLO Cup Pro - New Application Areas Demo
Showcases the 5 new preset categories added in March 2026
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from yolo_cup_pro import run_simulation, calculate_blend_cost

def demo_preset(preset_module, preset_name):
    """Run a simulation demo for a preset"""
    print(f"\n{'='*60}")
    print(f"Demo: {preset_name}")
    print('='*60)
    
    config = preset_module
    print(f"Description: {config['description']}")
    print(f"Target degradation: {config.get('target_degradation_months', 'N/A')} months")
    print(f"Max cost: ${config['max_cost_per_kg']}/kg")
    print(f"\nComposition: {config['optimal_composition']}")
    
    # Run simulation
    years = config.get('target_degradation_months', 12) / 12
    time_series, stats = run_simulation(
        config['optimal_composition'],
        years=years,
        temperature=config['environment']['temperature'],
        humidity=config['environment']['humidity']
    )
    
    cost = calculate_blend_cost(config['optimal_composition'])
    
    print(f"\nResults:")
    print(f"  Final degradation: {stats['final_degradation_pct']:.1f}%")
    print(f"  Actual cost: ${cost:.2f}/kg")
    print(f"  Cost target met: {'✅' if cost <= config['max_cost_per_kg'] else '❌'}")
    
    if 'applications' in config:
        print(f"\n  Sample applications:")
        for app in config['applications'][:3]:
            print(f"    • {app.replace('_', ' ')}")
    
    return stats, cost

def main():
    print("YOLO Cup Pro - New Application Areas Demo")
    print("March 2026 Auto-Development Expansion")
    print("="*60)
    
    # Import all new presets
    try:
        from examples.pet_products_preset import PET_PRODUCTS_PRESET
        demo_preset(PET_PRODUCTS_PRESET, "Pet Products")
    except Exception as e:
        print(f"Pet products demo skipped: {e}")
    
    try:
        from examples.sports_equipment_preset import SPORTS_EQUIPMENT_PRESET
        demo_preset(SPORTS_EQUIPMENT_PRESET, "Sports Equipment")
    except Exception as e:
        print(f"Sports equipment demo skipped: {e}")
    
    try:
        from examples.education_science_preset import EDUCATION_SCIENCE_PRESET
        demo_preset(EDUCATION_SCIENCE_PRESET, "Education & Science")
    except Exception as e:
        print(f"Education demo skipped: {e}")
    
    try:
        from examples.personal_care_preset import PERSONAL_CARE_PRESET
        demo_preset(PERSONAL_CARE_PRESET, "Personal Care & Cosmetics")
    except Exception as e:
        print(f"Personal care demo skipped: {e}")
    
    try:
        from examples.event_festival_preset import EVENT_FESTIVAL_PRESET
        demo_preset(EVENT_FESTIVAL_PRESET, "Event & Festival Supplies")
    except Exception as e:
        print(f"Event supplies demo skipped: {e}")
    
    print(f"\n{'='*60}")
    print("Demo Complete!")
    print("="*60)
    print("\nNew Research Ideas Added:")
    print("  • Dissolvable architecture scaffolding")
    print("  • Bioplastic mycoremediation carrier")
    print("  • Programmable scent release packaging")
    print("  • Temperature indicating cookware")
    print("  • Bioplastic sandbag alternative")
    print("  • Glowing pathway markers")
    print("  • Bioplastic seed tape")
    print("  • Floating wetland modules")
    print("  • Anti-fog bioplastic coating")
    print("  • Edible food wraps")
    print("  • Bioplastic cork alternative")
    print("  • Dissolving dental floss")
    print("  • Bioplastic paint tray liners")
    print("  • Magnetic bioplastic composite")
    print("\nTotal novel concepts: 14 new research ideas")
    print("Total new presets: 5 application categories")

if __name__ == "__main__":
    main()
