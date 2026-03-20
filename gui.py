#!/usr/bin/env python3
"""
YOLO Cup Pro - Professional Polymer Degradation Simulator
GUI Application with Real-time Visualization
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json
import os
import sys
from pathlib import Path
from datetime import datetime
import threading

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from yolo_cup_pro import MolecularDynamicsEngine, SimulationParameters, calculate_blend_cost

try:
    import matplotlib
    matplotlib.use('TkAgg')
    from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
    from matplotlib.figure import Figure
    MATPLOTLIB_AVAILABLE = True
except ImportError:
    MATPLOTLIB_AVAILABLE = False


class YoloCupProGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("YOLO Cup Pro - Polymer Degradation Simulator")
        self.root.geometry("1200x800")
        self.root.minsize(1000, 700)
        self.current_results = None
        self.create_main_layout()
        self.load_presets()
        
    def create_main_layout(self):
        main_container = ttk.PanedWindow(self.root, orient=tk.HORIZONTAL)
        main_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        left_frame = ttk.LabelFrame(main_container, text="Simulation Controls", padding=10)
        main_container.add(left_frame, weight=1)
        self.create_control_panel(left_frame)
        
        right_frame = ttk.LabelFrame(main_container, text="Results", padding=10)
        main_container.add(right_frame, weight=2)
        self.create_results_panel(right_frame)
        
    def create_control_panel(self, parent):
        # Composition
        comp_frame = ttk.LabelFrame(parent, text="Polymer Composition (%)", padding=10)
        comp_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.composition_vars = {}
        polymers = [('PLA', 40), ('PHA', 30), ('starch', 20), ('chitosan', 10), ('lignin', 0)]
        
        for key, default in polymers:
            row = ttk.Frame(comp_frame)
            row.pack(fill=tk.X, pady=2)
            ttk.Label(row, text=f"{key}:", width=10).pack(side=tk.LEFT)
            var = tk.DoubleVar(value=default)
            self.composition_vars[key] = var
            ttk.Scale(row, from_=0, to=100, variable=var, orient=tk.HORIZONTAL).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
            ttk.Entry(row, textvariable=var, width=6).pack(side=tk.LEFT)
            
        # Environment
        env_frame = ttk.LabelFrame(parent, text="Environment", padding=10)
        env_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.env_vars = {}
        env_params = [('Temperature (C)', 25), ('Humidity (%)', 60), ('pH', 7.0), ('Years', 50)]
        for label, default in env_params:
            row = ttk.Frame(env_frame)
            row.pack(fill=tk.X, pady=2)
            ttk.Label(row, text=label + ":", width=15).pack(side=tk.LEFT)
            var = tk.DoubleVar(value=default)
            self.env_vars[label] = var
            ttk.Entry(row, textvariable=var, width=10).pack(side=tk.LEFT)
        
        # Buttons
        btn_frame = ttk.Frame(parent)
        btn_frame.pack(fill=tk.X, pady=10)
        ttk.Button(btn_frame, text="Run Simulation", command=self.run_simulation).pack(fill=tk.X, pady=2)
        
        self.progress_var = tk.DoubleVar(value=0)
        self.progress_bar = ttk.Progressbar(btn_frame, variable=self.progress_var, maximum=100)
        self.progress_bar.pack(fill=tk.X, pady=5)
        
    def create_results_panel(self, parent):
        if MATPLOTLIB_AVAILABLE:
            self.fig = Figure(figsize=(8, 5), dpi=100)
            self.ax = self.fig.add_subplot(111)
            self.ax.set_xlabel('Time (years)')
            self.ax.set_ylabel('Degradation (%)')
            self.canvas = FigureCanvasTkAgg(self.fig, parent)
            self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        else:
            ttk.Label(parent, text="Install matplotlib: pip install matplotlib").pack()
            
        self.stats_text = tk.Text(parent, height=8)
        self.stats_text.pack(fill=tk.BOTH, expand=True, pady=10)
        
    def load_presets(self):
        pass
        
    def run_simulation(self):
        composition = {k: v.get()/100 for k, v in self.composition_vars.items()}
        years = self.env_vars['Years'].get()
        
        from yolo_cup_pro import run_simulation
        results, stats = run_simulation(composition, years=years)
        
        if MATPLOTLIB_AVAILABLE and results:
            self.ax.clear()
            times = [r['time_years'] for r in results]
            degradation = [r['degradation_pct'] for r in results]
            self.ax.plot(times, degradation, 'b-', linewidth=2)
            self.ax.set_xlabel('Time (years)')
            self.ax.set_ylabel('Degradation (%)')
            self.ax.grid(True, alpha=0.3)
            self.canvas.draw()
            
        self.stats_text.delete(1.0, tk.END)
        self.stats_text.insert(tk.END, f"Final degradation: {stats['final_degradation_pct']:.1f}%\n")
        self.stats_text.insert(tk.END, f"Time to 50%: {stats.get('time_to_50pct', 'N/A')}\n")
        self.stats_text.insert(tk.END, f"Cost: ${calculate_blend_cost(composition):.2f}/kg")


def main():
    root = tk.Tk()
    app = YoloCupProGUI(root)
    root.mainloop()


if __name__ == '__main__':
    main()
