#!/usr/bin/env python3
"""
YOLO Cup Pro - Composition Optimizer
Use optimization algorithms to find the best polymer blend
"""

import sys
from pathlib import Path
import random
import json
from typing import Dict, Tuple, List
from dataclasses import asdict

sys.path.insert(0, str(Path(__file__).parent / "src"))
from yolo_cup_pro import run_simulation, calculate_blend_cost, PolymerDatabase


class CompositionOptimizer:
    """Optimize polymer composition for target properties"""
    
    def __init__(self, available_polymers: List[str] = None):
        self.db = PolymerDatabase()
        self.polymers = available_polymers or self.db.list_polymers()
        self.history = []
    
    def evaluate_fitness(self, composition: Dict[str, float], 
                        target_degradation_years: float = 5,
                        max_cost: float = 5.0) -> Tuple[float, Dict]:
        """
        Evaluate how good a composition is.
        Returns (fitness_score, simulation_stats)
        """
        try:
            time_series, stats = run_simulation(composition, years=50)
            
            final_deg = stats.get('final_degradation_pct', 0)
            cost = stats.get('total_cost_per_kg', float('inf'))
            time_to_50 = stats.get('time_to_50pct') or 100
            
            # Fitness function: want degradation around target, low cost
            degradation_score = 100 - abs(time_to_50 - target_degradation_years) * 10
            cost_score = max(0, (max_cost - cost) * 20)
            
            # Penalty for not degrading enough
            if final_deg < 50:
                degradation_score -= 100
            
            # Penalty for too expensive
            if cost > max_cost:
                cost_score -= 50
            
            fitness = degradation_score + cost_score
            
            self.history.append({
                'composition': composition,
                'fitness': fitness,
                'degradation_time': time_to_50,
                'cost': cost,
                'final_degradation': final_deg
            })
            
            return fitness, stats
            
        except Exception as e:
            return -1000, {'error': str(e)}
    
    def random_composition(self) -> Dict[str, float]:
        """Generate a random valid composition"""
        # Select 2-4 random polymers
        num_polymers = random.randint(2, min(4, len(self.polymers)))
        selected = random.sample(self.polymers, num_polymers)
        
        # Generate random fractions that sum to 1
        fractions = [random.random() for _ in range(num_polymers)]
        total = sum(fractions)
        fractions = [f/total for f in fractions]
        
        return dict(zip(selected, fractions))
    
    def hill_climb_optimize(self, iterations: int = 50, 
                           target_years: float = 5,
                           max_cost: float = 5.0) -> Dict:
        """Simple hill climbing optimization"""
        
        print(f"Starting optimization for {target_years}-year degradation...")
        print(f"Max cost: ${max_cost}/kg\n")
        
        best_composition = self.random_composition()
        best_fitness, best_stats = self.evaluate_fitness(
            best_composition, target_years, max_cost
        )
        
        for i in range(iterations):
            # Generate neighbor by tweaking composition
            neighbor = self.random_composition()
            fitness, stats = self.evaluate_fitness(neighbor, target_years, max_cost)
            
            if fitness > best_fitness:
                best_fitness = fitness
                best_composition = neighbor
                best_stats = stats
                print(f"  Iteration {i+1}: New best fitness = {fitness:.1f}")
        
        return {
            'best_composition': best_composition,
            'fitness': best_fitness,
            'stats': best_stats,
            'iterations': iterations,
            'history': self.history
        }
    
    def grid_search_optimize(self, step: float = 0.2) -> List[Dict]:
        """Grid search for 2-3 polymer combinations"""
        results = []
        
        # Focus on common 2-polymer blends
        for i, p1 in enumerate(self.polymers):
            for p2 in self.polymers[i+1:]:
                print(f"Testing {p1} + {p2} combinations...")
                
                f1 = 0.0
                while f1 <= 1.0:
                    f2 = 1.0 - f1
                    composition = {p1: f1, p2: f2}
                    
                    fitness, stats = self.evaluate_fitness(composition)
                    results.append({
                        'composition': composition,
                        'fitness': fitness,
                        'stats': stats
                    })
                    
                    f1 += step
        
        # Sort by fitness
        results.sort(key=lambda x: x['fitness'], reverse=True)
        return results


def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="Optimize Polymer Composition")
    parser.add_argument("--target-years", type=float, default=5.0,
                       help="Target degradation time in years")
    parser.add_argument("--max-cost", type=float, default=5.0,
                       help="Maximum cost per kg")
    parser.add_argument("--iterations", type=int, default=50,
                       help="Number of optimization iterations")
    parser.add_argument("--method", choices=["hill_climb", "grid"], default="hill_climb",
                       help="Optimization method")
    parser.add_argument("--output", type=str, default="optimization_results.json",
                       help="Output file for results")
    
    args = parser.parse_args()
    
    optimizer = CompositionOptimizer()
    
    if args.method == "hill_climb":
        results = optimizer.hill_climb_optimize(
            iterations=args.iterations,
            target_years=args.target_years,
            max_cost=args.max_cost
        )
        
        print("\n" + "="*60)
        print("OPTIMIZATION COMPLETE")
        print("="*60)
        print(f"\nBest Composition:")
        for polymer, frac in results['best_composition'].items():
            print(f"  {polymer}: {frac*100:.1f}%")
        
        stats = results['stats']
        print(f"\nResults:")
        print(f"  Degradation time: {stats.get('time_to_50pct', 'N/A')} years")
        print(f"  Final degradation: {stats.get('final_degradation_pct', 0):.1f}%")
        print(f"  Cost: ${stats.get('total_cost_per_kg', 0):.2f}/kg")
        print(f"  Viable: {'✅ Yes' if stats.get('viable') else '❌ No'}")
        
    else:  # grid search
        results_list = optimizer.grid_search_optimize()
        print(f"\nTop 5 compositions:")
        for i, r in enumerate(results_list[:5]):
            comp_str = ", ".join([f"{k}:{v:.2f}" for k, v in r['composition'].items()])
            print(f"  {i+1}. {comp_str} (fitness: {r['fitness']:.1f})")
        
        results = {'top_results': results_list[:10]}
    
    # Save results
    with open(args.output, 'w') as f:
        json.dump(results, f, indent=2)
    print(f"\nResults saved to {args.output}")


if __name__ == "__main__":
    main()
