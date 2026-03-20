#!/usr/bin/env python3
"""
YOLO Cup Pro - 3D Molecular Visualization
Experimental 3D visualization of polymer degradation
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

def visualize_polymer_network(composition, degradation_stage=0.0):
    """
    Visualize polymer network structure at given degradation stage
    
    Args:
        composition: Dict of polymer fractions
        degradation_stage: 0.0 (intact) to 1.0 (fully degraded)
    """
    fig = plt.figure(figsize=(12, 5))
    
    # 3D polymer chain visualization
    ax1 = fig.add_subplot(121, projection='3d')
    
    # Generate polymer chain
    n_monomers = 50
    theta = np.linspace(0, 4*np.pi, n_monomers)
    x = np.cos(theta) * (1 + 0.2 * np.sin(3*theta))
    y = np.sin(theta) * (1 + 0.2 * np.sin(3*theta))
    z = np.linspace(0, 10, n_monomers)
    
    # Add degradation noise
    if degradation_stage > 0:
        noise = degradation_stage * 0.5
        x += np.random.normal(0, noise, n_monomers)
        y += np.random.normal(0, noise, n_monomers)
        z += np.random.normal(0, noise, n_monomers)
    
    # Color by composition
    colors = []
    polymers = list(composition.keys())
    cmap = plt.cm.Set3
    
    for i in range(n_monomers):
        poly_idx = i % len(polymers)
        colors.append(cmap(poly_idx / len(polymers)))
    
    ax1.scatter(x, y, z, c=colors, s=50, alpha=1-degradation_stage*0.5)
    ax1.plot(x, y, z, 'k-', alpha=0.3)
    ax1.set_title(f"Polymer Chain Structure\nDegradation: {degradation_stage*100:.0f}%")
    ax1.set_xlabel('X')
    ax1.set_ylabel('Y')
    ax1.set_zlabel('Z')
    
    # Degradation timeline
    ax2 = fig.add_subplot(122)
    years = np.linspace(0, 50, 100)
    degradation = 100 * (1 - np.exp(-years/20)) * (1 - degradation_stage * 0.3)
    
    ax2.fill_between(years, degradation, alpha=0.3)
    ax2.plot(years, degradation, linewidth=2)
    ax2.axvline(x=years[int(degradation_stage*99)], color='r', linestyle='--', 
                label=f'Current Stage ({degradation_stage*100:.0f}%)')
    ax2.set_xlabel('Years')
    ax2.set_ylabel('Degradation (%)')
    ax2.set_title('Degradation Timeline')
    ax2.legend()
    ax2.set_xlim(0, 50)
    ax2.set_ylim(0, 100)
    ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    return fig

def visualize_degradation_movie(composition, output_path="degradation.mp4"):
    """Create degradation animation (requires ffmpeg)"""
    import matplotlib.animation as animation
    
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')
    
    stages = np.linspace(0, 1, 50)
    
    def animate(frame):
        ax.clear()
        stage = stages[frame]
        
        n = 50
        theta = np.linspace(0, 4*np.pi, n)
        r = 1 - stage * 0.5  # Chain contracts as it degrades
        x = r * np.cos(theta) + np.random.normal(0, stage*0.2, n)
        y = r * np.sin(theta) + np.random.normal(0, stage*0.2, n)
        z = np.linspace(0, 10, n) * (1 - stage * 0.3)
        
        ax.scatter(x, y, z, c=z, cmap='viridis', s=30*(1-stage), alpha=1-stage*0.5)
        ax.set_title(f"Degradation Progress: {stage*100:.0f}%")
        ax.set_xlim(-2, 2)
        ax.set_ylim(-2, 2)
        ax.set_zlim(0, 10)
    
    anim = animation.FuncAnimation(fig, animate, frames=50, interval=100, blit=False)
    anim.save(output_path, writer='ffmpeg', fps=10)
    plt.close()
    print(f"Animation saved to {output_path}")

# Example usage
if __name__ == "__main__":
    composition = {"PLA": 0.5, "PHA": 0.3, "starch": 0.2}
    
    # Static visualization at 30% degradation
    fig = visualize_polymer_network(composition, degradation_stage=0.3)
    plt.savefig("polymer_3d.png", dpi=150)
    plt.show()
    
    # Uncomment to create animation (requires ffmpeg):
    # visualize_degradation_movie(composition)
