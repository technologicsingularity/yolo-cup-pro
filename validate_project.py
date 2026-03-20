#!/usr/bin/env python3
"""
YOLO Cup Pro - Project Validator
Checks project health, runs all tests, and validates all presets
"""

import os
import sys
import subprocess
from pathlib import Path

WORKSPACE = "/data/.openclaw/workspace/yolo-cup-pro"

def check_structure():
    """Validate project structure"""
    print("📁 Checking project structure...")
    required_dirs = ['src', 'tests', 'examples', 'research']
    for d in required_dirs:
        path = os.path.join(WORKSPACE, d)
        exists = os.path.exists(path)
        print(f"  {'✅' if exists else '❌'} {d}/")
    return True

def run_tests():
    """Run test suite"""
    print("\n🧪 Running tests...")
    try:
        result = subprocess.run(
            ["/data/.local/bin/pytest", "tests/", "-v", "--tb=short"],
            cwd=WORKSPACE,
            capture_output=True,
            text=True,
            timeout=60
        )
        if result.returncode == 0:
            print("  ✅ All tests passed")
            return True
        else:
            print(f"  ❌ Tests failed")
            print(result.stdout[-500:] if len(result.stdout) > 500 else result.stdout)
            return False
    except Exception as e:
        print(f"  ⚠️ Test error: {e}")
        return False

def count_presets():
    """Count available presets"""
    print("\n📋 Checking presets...")
    examples_dir = os.path.join(WORKSPACE, 'examples')
    presets = [f for f in os.listdir(examples_dir) if f.endswith('_preset.py')]
    print(f"  Found {len(presets)} application presets:")
    for p in sorted(presets):
        print(f"    • {p.replace('_preset.py', '').replace('_', ' ').title()}")
    return len(presets)

def count_research_files():
    """Count research/exploration files"""
    print("\n🔬 Checking research files...")
    research_dir = os.path.join(WORKSPACE, 'research')
    files = [f for f in os.listdir(research_dir) if f.endswith('.py')]
    print(f"  Found {len(files)} research modules:")
    for f in sorted(files):
        print(f"    • {f}")
    return len(files)

def check_dev_state():
    """Check development state"""
    print("\n📊 Development state:")
    state_file = os.path.join(WORKSPACE, '.dev_state.json')
    if os.path.exists(state_file):
        import json
        with open(state_file) as f:
            state = json.load(f)
        print(f"  Iterations completed: {state.get('iterations', 0)}")
        print(f"  Tasks completed: {len(state.get('completed_tasks', []))}")
    else:
        print("  No state file found")

def main():
    print("=" * 60)
    print("YOLO Cup Pro - Project Validator")
    print("=" * 60)
    
    check_structure()
    tests_passed = run_tests()
    preset_count = count_presets()
    research_count = count_research_files()
    check_dev_state()
    
    print("\n" + "=" * 60)
    print("Summary:")
    print(f"  ✅ Tests: {'PASSED' if tests_passed else 'FAILED'}")
    print(f"  ✅ Presets: {preset_count} application areas covered")
    print(f"  ✅ Research modules: {research_count} exploration topics")
    print("=" * 60)
    
    return 0 if tests_passed else 1

if __name__ == "__main__":
    sys.exit(main())
