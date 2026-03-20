#!/usr/bin/env python3
"""
YOLO Cup Pro - Extended Unit Tests
New test coverage for robustness and edge cases
"""

import unittest
import sys
import os
from pathlib import Path

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from yolo_cup_pro import (
    run_simulation, 
    calculate_blend_cost,
    PolymerDatabase
)

class TestExtendedValidation(unittest.TestCase):
    """Extended validation tests"""
    
    def test_all_known_polymers_have_properties(self):
        """Ensure all polymers in database have required fields"""
        db = PolymerDatabase()
        required_attrs = ['cost_per_kg', 'name', 'molecular_weight']
        
        for polymer_name, polymer_props in db.polymers.items():
            for attr in required_attrs:
                self.assertTrue(hasattr(polymer_props, attr), 
                               f"{polymer_name} missing {attr}")
                val = getattr(polymer_props, attr)
                self.assertIsInstance(val, (int, float, str), 
                                     f"{polymer_name}.{attr} has wrong type")
    
    def test_composition_sum_tolerance(self):
        """Test that compositions within tolerance are handled"""
        # Test calculation with slightly off compositions
        comp_low = {'PLA': 0.99}
        total = sum(comp_low.values())
        # Should still calculate (implementation may normalize)
        cost = calculate_blend_cost(comp_low)
        self.assertIsInstance(cost, (int, float))
    
    def test_zero_fraction_polymer(self):
        """Test that polymers with 0 fraction don't affect results"""
        # Just verify calculation works with zero fractions
        comp_with_zero = {'PLA': 1.0, 'PHA': 0.0}
        cost = calculate_blend_cost(comp_with_zero)
        self.assertGreater(cost, 0)


class TestSimulationRobustness(unittest.TestCase):
    """Test simulation robustness"""
    
    def test_varied_temperatures(self):
        """Test simulation with different temperatures"""
        comp = {'PLA': 0.5, 'PHA': 0.5}
        
        # Cold environment
        results_cold, stats_cold = run_simulation(comp, years=10, temperature=-10)
        self.assertIsNotNone(results_cold)
        self.assertIn('final_degradation_pct', stats_cold)
        
        # Hot environment
        results_hot, stats_hot = run_simulation(comp, years=10, temperature=50)
        self.assertIsNotNone(results_hot)
        self.assertIn('final_degradation_pct', stats_hot)
    
    def test_varied_humidity(self):
        """Test simulation with different humidity values"""
        comp = {'starch': 0.5, 'chitosan': 0.5}
        
        # Dry environment
        results_dry, _ = run_simulation(comp, years=10, humidity=15)
        self.assertIsNotNone(results_dry)
        
        # Wet environment
        results_wet, _ = run_simulation(comp, years=10, humidity=90)
        self.assertIsNotNone(results_wet)
    
    def test_simulation_periods(self):
        """Test simulation for different periods"""
        comp = {'PLA': 0.6, 'starch': 0.4}
        
        # Short simulation
        results_short, stats_short = run_simulation(comp, years=5)
        self.assertIsNotNone(results_short)
        self.assertIn('final_degradation_pct', stats_short)
        
        # Long simulation
        results_long, stats_long = run_simulation(comp, years=100)
        self.assertIsNotNone(results_long)
        # Check simulation ran for expected time (in days)
        final_time = results_long[-1]['time_days']
        self.assertGreaterEqual(final_time, 365 * 99)  # At least 99 years of simulation


class TestCostCalculations(unittest.TestCase):
    """Test cost calculation scenarios"""
    
    def test_high_cost_polymers(self):
        """Test with expensive polymers"""
        expensive_comp = {'PHA': 1.0}
        cost = calculate_blend_cost(expensive_comp)
        self.assertGreater(cost, 3.0)  # PHA is expensive
    
    def test_low_cost_polymers(self):
        """Test with cheap polymers"""
        cheap_comp = {'starch': 1.0}
        cost = calculate_blend_cost(cheap_comp)
        self.assertLess(cost, 1.0)  # Starch is cheap
    
    def test_mixed_cost_blend(self):
        """Test cost calculation for mixed blend"""
        comp = {'starch': 0.5, 'PHA': 0.5}
        cost = calculate_blend_cost(comp)
        # Should be between cheap and expensive
        self.assertGreater(cost, 1.0)
        self.assertLess(cost, 4.0)


class TestPresetValidation(unittest.TestCase):
    """Validate all preset files"""
    
    def test_all_presets_loadable(self):
        """Ensure all preset Python files can be parsed"""
        examples_dir = Path(__file__).parent.parent / 'examples'
        preset_files = list(examples_dir.glob('*_preset.py'))
        
        self.assertGreater(len(preset_files), 5, "Should have preset files")
        
        failed = []
        for preset_file in preset_files:
            try:
                with open(preset_file) as f:
                    compile(f.read(), preset_file.name, 'exec')
            except SyntaxError as e:
                failed.append(f"{preset_file.name}: {e}")
        
        if failed:
            self.fail(f"Syntax errors in presets: {', '.join(failed)}")


class TestEdgeCases(unittest.TestCase):
    """Test edge cases and error conditions"""
    
    def test_empty_composition_handling(self):
        """Test empty composition"""
        with self.assertRaises((ValueError, ZeroDivisionError)):
            calculate_blend_cost({})
    
    def test_single_polymer(self):
        """Test single polymer composition"""
        comp = {'PLA': 1.0}
        cost = calculate_blend_cost(comp)
        self.assertAlmostEqual(cost, 2.50, delta=0.01)
        
        results, stats = run_simulation(comp, years=50)
        self.assertIsNotNone(results)


class TestPerformance(unittest.TestCase):
    """Performance benchmarks"""
    
    def test_simulation_speed(self):
        """Test that simulation completes in reasonable time"""
        import time
        
        comp = {'PLA': 0.5, 'PHA': 0.3, 'starch': 0.2}
        
        start = time.time()
        results, stats = run_simulation(comp, years=100)
        elapsed = time.time() - start
        
        # Should complete in under 10 seconds
        self.assertLess(elapsed, 10.0, f"Simulation took {elapsed:.2f}s")


if __name__ == '__main__':
    unittest.main()
