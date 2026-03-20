#!/usr/bin/env python3
"""
Batch Processing Example for YOLO Cup Pro
Run multiple compositions overnight and find the best
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from yolo_cup_pro import run_simulation, calculate_blend_cost
import json
from datetime import datetime

# Test compositions for biodegradable cups
COMPOSITIONS = [
    {"name": "Pure PLA", "comp": {"PLA": 1.0}},
    {"name": "PLA/PHA 70/30", "comp": {"PLA": 0.7, "PHA": 0.3}},
    {"name": "Optimized", "comp": {"PLA": 0.4, "PHA": 0.3, "starch": 0.2, "chitosan": 0.1}},
    {"name": "Low Cost", "comp": {"starch": 0.7, "lignin": 0.3}},
    {"name": "Fast Degrade", "comp": {"starch": 0.5, "chitosan": 0.5}},
]

results = []

for test in COMPOSITIONS:
    print(f"\nTesting: {test['name']}")
    print(f"Composition: {test['comp']}")
    
    time_series, stats = run_simulation(
        test['comp'],
        years=50,
        temperature=25,
        humidity=60
    )
    
    cost = calculate_blend_cost(test['comp'])
    
    results.append({
        "name": test['name'],
        "composition": test['comp'],
        "final_degradation": stats['final_degradation_pct'],
        "time_to_50": stats.get('time_to_50pct'),
        "cost_per_kg": cost,
        "viable": stats['final_degradation_pct'] > 50 and cost < 5.0
    })
    
    print(f"  Final degradation: {stats['final_degradation_pct']:.1f}%")
    print(f"  Cost: ${cost:.2f}/kg")
    print(f"  Viable: {stats['final_degradation_pct'] > 50 and cost < 5.0}")

# Save results
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
with open(f"batch_results_{timestamp}.json", "w") as f:
    json.dump(results, f, indent=2)

# Find best composition
viable = [r for r in results if r['viable']]
if viable:
    best = min(viable, key=lambda x: x['cost_per_kg'])
    print(f"\n✅ Best viable composition: {best['name']}")
    print(f"   Cost: ${best['cost_per_kg']:.2f}/kg")
    print(f"   Degradation: {best['final_degradation']:.1f}%")
else:
    print("\n⚠️ No viable compositions found")

print("\nResults saved to batch_results_*.json")
