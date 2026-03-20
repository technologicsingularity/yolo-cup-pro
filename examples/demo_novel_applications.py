#!/usr/bin/env python3
"""
YOLO Cup Pro - Novel Applications Demo
Showcases creative and unexplored bioplastic applications
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from yolo_cup_pro import run_simulation, calculate_blend_cost
from pathlib import Path

def demo_application(preset_module, preset_name):
    """Demo a single application preset"""
    try:
        # Import the preset
        import importlib.util
        spec = importlib.util.spec_from_file_location("preset", preset_module)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        
        # Find the preset dict
        preset = None
        for attr in dir(module):
            val = getattr(module, attr)
            if isinstance(val, dict) and 'name' in val:
                preset = val
                break
        
        if not preset:
            return None
            
        print(f"\n{'='*60}")
        print(f"📦 {preset['name']}")
        print(f"{'='*60}")
        print(f"Description: {preset.get('description', 'N/A')}")
        
        if 'optimal_composition' in preset:
            print(f"\nComposition:")
            for material, fraction in preset['optimal_composition'].items():
                print(f"  - {material}: {fraction*100:.0f}%")
            
            # Calculate cost if possible
            try:
                comp = {k: v for k, v in preset['optimal_composition'].items() 
                       if k in ['PLA', 'PHA', 'starch', 'chitosan', 'lignin']}
                if comp and abs(sum(comp.values()) - 1.0) < 0.1:
                    cost = calculate_blend_cost(comp)
                    print(f"\n💰 Estimated cost: ${cost:.2f}/kg")
            except:
                pass
        
        if 'applications' in preset:
            print(f"\nApplications: {', '.join(preset['applications'])}")
        
        return preset
        
    except Exception as e:
        print(f"Error loading {preset_name}: {e}")
        return None

def main():
    print("\n" + "="*60)
    print("YOLO CUP PRO - Novel Applications Showcase")
    print("="*60)
    print("\nExploring creative bioplastic applications...")
    
    examples_dir = Path(__file__).parent
    
    # Group presets by category
    categories = {
        "🌊 Marine Applications": [
            "coral_nursery_preset.py",
            "ocean_restoration_preset.py",
            "fishing_gear_preset.py",
        ],
        "🏥 Medical Innovations": [
            "medical_wound_healing_preset.py",
            "medical_staples_preset.py",
            "medical_programmable_preset.py",
        ],
        "🌱 Agriculture": [
            "agriculture_seed_coating_preset.py",
            "space_agriculture_preset.py",
            "smart_agriculture_sensor_preset.py",
        ],
        "🏗️ Construction": [
            "construction_underwater_forms_preset.py",
            "construction_self_healing_preset.py",
        ],
        "📦 Logistics": [
            "logistics_drone_packaging_preset.py",
            "food_packaging_preset.py",
        ],
        "🎆 Novel Concepts": [
            "eco_fireworks_preset.py",
            "shark_deterrent_preset.py",
            "oil_spill_cleanup_preset.py",
        ]
    }
    
    loaded_count = 0
    
    for category, presets in categories.items():
        print(f"\n\n{'='*60}")
        print(category)
        print(f"{'='*60}")
        
        for preset_file in presets:
            preset_path = examples_dir / preset_file
            if preset_path.exists():
                demo_application(preset_path, preset_file)
                loaded_count += 1
    
    print(f"\n\n{'='*60}")
    print(f"✅ Loaded {loaded_count} novel application presets")
    print(f"{'='*60}")
    print("\nThese represent cutting-edge and unexplored bioplastic applications.")
    print("Run simulations with these compositions to optimize for your use case!")

if __name__ == "__main__":
    main()
