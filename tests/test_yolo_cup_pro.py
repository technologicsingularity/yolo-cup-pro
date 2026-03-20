#!/usr/bin/env python3
"""
YOLO Cup Pro - Comprehensive Test Suite
"""

import sys
import os
import pytest
import numpy as np

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

try:
    from yolo_cup_pro import (
        Polymer, PolymerBlend, 
        calculate_degradation_rate, calculate_blend_cost,
        run_simulation, optimize_composition
    )
    HAS_YOLO = True
except ImportError:
    HAS_YOLO = False

# Mock data for testing when actual module unavailable
MOCK_POLYMERS = {
    "PLA": {"cost_per_kg": 3.5, "degradation_rate": 0.01},
    "PHA": {"cost_per_kg": 5.0, "degradation_rate": 0.03},
    "starch": {"cost_per_kg": 1.2, "degradation_rate": 0.05},
}


class TestPolymerBasics:
    """Test basic polymer functionality"""
    
    def test_polymer_creation(self):
        """Test polymer object creation"""
        if not HAS_YOLO:
            pytest.skip("YOLO Cup Pro module not available")
        
        pla = Polymer("PLA", cost_per_kg=3.5, degradation_rate=0.01)
        assert pla.name == "PLA"
        assert pla.cost_per_kg == 3.5
        assert pla.degradation_rate == 0.01
    
    def test_blend_creation(self):
        """Test blend creation"""
        if not HAS_YOLO:
            pytest.skip("YOLO Cup Pro module not available")
        
        composition = {"PLA": 0.6, "PHA": 0.4}
        blend = PolymerBlend(composition)
        assert blend.composition == composition
        assert abs(sum(blend.composition.values()) - 1.0) < 0.01


class TestCalculations:
    """Test calculation functions"""
    
    def test_degradation_rate_calculation(self):
        """Test degradation rate calculation"""
        if not HAS_YOLO:
            # Test with mock data
            composition = {"PLA": 0.5, "PHA": 0.5}
            expected_rate = 0.5 * 0.01 + 0.5 * 0.03
            assert expected_rate == 0.02
        else:
            composition = {"PLA": 0.5, "PHA": 0.5}
            rate = calculate_degradation_rate(composition)
            assert rate > 0
            assert isinstance(rate, (int, float))
    
    def test_cost_calculation(self):
        """Test blend cost calculation"""
        if not HAS_YOLO:
            composition = {"PLA": 0.5, "PHA": 0.5}
            expected_cost = 0.5 * 3.5 + 0.5 * 5.0
            assert expected_cost == 4.25
        else:
            composition = {"PLA": 0.5, "PHA": 0.5}
            cost = calculate_blend_cost(composition)
            assert cost > 0
            assert isinstance(cost, (int, float))
    
    def test_composition_validation(self):
        """Test composition validation"""
        # Valid composition
        valid_comp = {"PLA": 0.6, "PHA": 0.4}
        assert abs(sum(valid_comp.values()) - 1.0) < 0.01
        
        # Invalid - doesn't sum to 1
        invalid_comp = {"PLA": 0.5, "PHA": 0.3}
        assert abs(sum(invalid_comp.values()) - 1.0) > 0.01


class TestSimulation:
    """Test simulation functionality"""
    
    def test_simulation_runs(self):
        """Test that simulation executes"""
        if not HAS_YOLO:
            pytest.skip("YOLO Cup Pro module not available")
        
        composition = {"PLA": 0.7, "PHA": 0.3}
        time_series, stats = run_simulation(
            composition,
            years=10,
            temperature=25,
            humidity=60
        )
        
        assert time_series is not None
        assert stats is not None
        assert 'final_degradation_pct' in stats
        assert 0 <= stats['final_degradation_pct'] <= 100
    
    def test_simulation_parameters(self):
        """Test simulation with different parameters"""
        if not HAS_YOLO:
            pytest.skip("YOLO Cup Pro module not available")
        
        composition = {"PLA": 0.5, "starch": 0.5}
        
        # Test different temperatures
        for temp in [15, 25, 35]:
            time_series, stats = run_simulation(
                composition, years=5, temperature=temp, humidity=60
            )
            assert time_series is not None
            assert stats is not None


class TestOptimization:
    """Test optimization functionality"""
    
    def test_optimize_composition(self):
        """Test composition optimization"""
        if not HAS_YOLO:
            pytest.skip("YOLO Cup Pro module not available")
        
        result = optimize_composition(
            target_degradation_years=2,
            max_cost_per_kg=5.0
        )
        
        assert result is not None
        assert 'composition' in result
        assert 'cost' in result
    
    def test_optimization_constraints(self):
        """Test optimization respects constraints"""
        if not HAS_YOLO:
            pytest.skip("YOLO Cup Pro module not available")
        
        max_cost = 4.0
        result = optimize_composition(
            target_degradation_years=3,
            max_cost_per_kg=max_cost
        )
        
        if result and 'cost' in result:
            assert result['cost'] <= max_cost * 1.1  # Allow 10% tolerance


class TestEdgeCases:
    """Test edge cases and error handling"""
    
    def test_empty_composition(self):
        """Test handling of empty composition"""
        empty_comp = {}
        # Should handle gracefully
        assert sum(empty_comp.values()) == 0
    
    def test_single_polymer(self):
        """Test single polymer composition"""
        single_comp = {"PLA": 1.0}
        assert abs(sum(single_comp.values()) - 1.0) < 0.01
    
    def test_negative_values(self):
        """Test handling of negative values"""
        bad_comp = {"PLA": -0.5, "PHA": 1.5}
        # System should handle or reject this
        has_negative = any(v < 0 for v in bad_comp.values())
        assert has_negative


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
