#!/usr/bin/env python3
"""
YOLO Cup Pro - Export and Reporting Module
Generate reports, export data, and create visualizations
"""

import json
import csv
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional
import sys

sys.path.insert(0, str(Path(__file__).parent / "src"))
from yolo_cup_pro import run_simulation, calculate_blend_cost, PolymerDatabase


def export_to_csv(time_series: List[Dict], filepath: str):
    """Export simulation time series to CSV"""
    if not time_series:
        raise ValueError("No time series data to export")
    
    with open(filepath, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=time_series[0].keys())
        writer.writeheader()
        writer.writerows(time_series)
    
    print(f"Exported {len(time_series)} data points to {filepath}")


def export_to_json(results: Dict, filepath: str):
    """Export simulation results to JSON"""
    with open(filepath, 'w') as f:
        json.dump(results, f, indent=2)
    print(f"Exported results to {filepath}")


def generate_markdown_report(results: Dict, composition: Dict[str, float], 
                             output_path: str, title: str = "Simulation Report"):
    """Generate a human-readable markdown report"""
    
    db = PolymerDatabase()
    
    report = f"""# {title}

**Generated:** {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

## Composition

| Polymer | Fraction | Cost/kg |
|---------|----------|---------|
"""
    
    for polymer, fraction in composition.items():
        props = db.get(polymer)
        cost = props.cost_per_kg if props else 0
        report += f"| {polymer} | {fraction*100:.1f}% | ${cost:.2f} |\n"
    
    total_cost = calculate_blend_cost(composition, db)
    report += f"\n**Total Cost:** ${total_cost:.2f}/kg\n"
    
    report += f"""
## Results

- **Final Degradation:** {results.get('final_degradation_pct', 'N/A'):.1f}%
- **Time to 50% Degradation:** {results.get('time_to_50pct', 'N/A') or 'N/A'} years
- **Time to 90% Degradation:** {results.get('time_to_90pct', 'N/A') or 'N/A'} years
- **Simulation Runtime:** {results.get('simulation_runtime_seconds', 'N/A'):.2f} seconds
- **Viable:** {'✅ Yes' if results.get('viable') else '❌ No'}

## Environment Parameters

- Temperature: {results.get('temperature_c', 'N/A')}°C
- Humidity: {results.get('humidity_pct', 'N/A')}%

## Conclusion

"""
    
    if results.get('viable'):
        report += "This composition meets the viability criteria (>50% degradation, <$5/kg).\n"
    else:
        report += "This composition does NOT meet viability criteria.\n"
        if results.get('final_degradation_pct', 0) <= 50:
            report += "- Consider increasing biodegradable polymer content\n"
        if total_cost >= 5.0:
            report += "- Consider cheaper polymers to reduce cost\n"
    
    with open(output_path, 'w') as f:
        f.write(report)
    
    print(f"Generated report: {output_path}")
    return report


def batch_export_all_formats(composition: Dict[str, float], years: int = 50,
                             output_dir: str = "./exports") -> Dict[str, str]:
    """Export simulation results in all available formats"""
    
    Path(output_dir).mkdir(exist_ok=True)
    
    print("Running simulation...")
    time_series, stats = run_simulation(composition, years=years)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    base_name = f"simulation_{timestamp}"
    
    results = {}
    
    # Export CSV
    csv_path = f"{output_dir}/{base_name}.csv"
    export_to_csv(time_series, csv_path)
    results['csv'] = csv_path
    
    # Export JSON
    json_path = f"{output_dir}/{base_name}.json"
    export_to_json(stats, json_path)
    results['json'] = json_path
    
    # Generate Report
    report_path = f"{output_dir}/{base_name}_report.md"
    generate_markdown_report(stats, composition, report_path)
    results['report'] = report_path
    
    print(f"\n✅ All exports complete in {output_dir}/")
    return results


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Export YOLO Cup Pro Results")
    parser.add_argument("--composition", type=str, 
                       default="PLA:0.4,PHA:0.3,starch:0.2,chitosan:0.1",
                       help="Comma-separated composition (polymer:fraction)")
    parser.add_argument("--years", type=int, default=50)
    parser.add_argument("--output-dir", default="./exports")
    
    args = parser.parse_args()
    
    # Parse composition
    composition = {}
    for part in args.composition.split(','):
        name, frac = part.split(':')
        composition[name.strip()] = float(frac.strip())
    
    batch_export_all_formats(composition, args.years, args.output_dir)
