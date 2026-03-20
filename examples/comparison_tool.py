#!/usr/bin/env python3
"""
YOLO Cup Pro - Composition Comparison Tool
Compare multiple polymer compositions side-by-side
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from yolo_cup_pro import run_simulation, calculate_blend_cost
import matplotlib.pyplot as plt
import json
from typing import List, Dict

class CompositionComparator:
    """Compare multiple polymer compositions"""
    
    def __init__(self):
        self.results = []
    
    def add_composition(self, name: str, composition: Dict[str, float], 
                       years: int = 50, temperature: float = 25, humidity: float = 60):
        """Add a composition to compare"""
        print(f"\nSimulating: {name}")
        time_series, stats = run_simulation(composition, years, temperature, humidity)
        cost = calculate_blend_cost(composition)
        
        self.results.append({
            'name': name,
            'composition': composition,
            'stats': stats,
            'cost': cost,
            'time_series': time_series
        })
        
        print(f"  Final degradation: {stats['final_degradation_pct']:.1f}%")
        print(f"  Cost: ${cost:.2f}/kg")
    
    def compare(self, metric='final_degradation_pct'):
        """Compare all loaded compositions"""
        print("\n" + "="*60)
        print("COMPARISON RESULTS")
        print("="*60)
        
        # Sort by metric
        sorted_results = sorted(self.results, 
                               key=lambda x: x['stats'].get(metric, 0), 
                               reverse=True)
        
        print(f"\nRanking by {metric}:")
        for i, r in enumerate(sorted_results, 1):
            print(f"{i}. {r['name']}")
            print(f"   Degradation: {r['stats']['final_degradation_pct']:.1f}%")
            print(f"   Cost: ${r['cost']:.2f}/kg")
            print(f"   Time to 50%: {r['stats'].get('time_to_50pct', 'N/A')}")
        
        return sorted_results
    
    def plot_comparison(self, save_path='comparison_chart.png'):
        """Generate comparison charts"""
        fig, axes = plt.subplots(2, 2, figsize=(12, 10))
        
        names = [r['name'][:20] for r in self.results]
        degradations = [r['stats']['final_degradation_pct'] for r in self.results]
        costs = [r['cost'] for r in self.results]
        
        # Chart 1: Final degradation
        axes[0, 0].barh(names, degradations, color='green', alpha=0.7)
        axes[0, 0].set_xlabel('Final Degradation (%)')
        axes[0, 0].set_title('Degradation Comparison')
        
        # Chart 2: Cost comparison
        axes[0, 1].barh(names, costs, color='blue', alpha=0.7)
        axes[0, 1].set_xlabel('Cost ($/kg)')
        axes[0, 1].set_title('Cost Comparison')
        
        # Chart 3: Cost vs Degradation scatter
        axes[1, 0].scatter(costs, degradations, s=100, alpha=0.6)
        for i, name in enumerate(names):
            axes[1, 0].annotate(name[:10], (costs[i], degradations[i]), 
                               fontsize=8, alpha=0.7)
        axes[1, 0].set_xlabel('Cost ($/kg)')
        axes[1, 0].set_ylabel('Final Degradation (%)')
        axes[1, 0].set_title('Cost vs Degradation Trade-off')
        axes[1, 0].axhline(y=50, color='r', linestyle='--', alpha=0.5, label='50% threshold')
        axes[1, 0].legend()
        
        # Chart 4: Degradation curves
        for r in self.results:
            ts = r['time_series']
            axes[1, 1].plot(ts['years'], ts['degradation_pct'], 
                           label=r['name'][:15], linewidth=2)
        axes[1, 1].set_xlabel('Years')
        axes[1, 1].set_ylabel('Degradation (%)')
        axes[1, 1].set_title('Degradation Over Time')
        axes[1, 1].legend(fontsize=8)
        axes[1, 1].grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig(save_path, dpi=150, bbox_inches='tight')
        print(f"\nComparison chart saved to: {save_path}")
        return fig
    
    def export_json(self, path='comparison_results.json'):
        """Export results to JSON"""
        export_data = []
        for r in self.results:
            export_data.append({
                'name': r['name'],
                'composition': r['composition'],
                'final_degradation': r['stats']['final_degradation_pct'],
                'cost_per_kg': r['cost'],
                'viable': r['stats']['final_degradation_pct'] > 50 and r['cost'] < 5.0
            })
        
        with open(path, 'w') as f:
            json.dump(export_data, f, indent=2)
        print(f"Results exported to: {path}")


def main():
    """Example usage"""
    comp = CompositionComparator()
    
    # Add test compositions
    comp.add_composition("Pure PLA", {"PLA": 1.0})
    comp.add_composition("PLA/PHA 70/30", {"PLA": 0.7, "PHA": 0.3})
    comp.add_composition("Optimized", {"PLA": 0.4, "PHA": 0.3, "starch": 0.2, "chitosan": 0.1})
    comp.add_composition("Low Cost", {"starch": 0.7, "lignin": 0.3})
    
    # Run comparison
    results = comp.compare()
    
    # Generate charts
    comp.plot_comparison()
    
    # Export results
    comp.export_json()


if __name__ == "__main__":
    main()
