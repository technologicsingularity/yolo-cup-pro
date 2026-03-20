# YOLO Cup Pro

🥤 **Professional Polymer Degradation Simulator**

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A comprehensive molecular dynamics simulation tool for designing biodegradable polymer compositions. Optimize for cups, packaging, fishing gear, medical implants, and more.

![YOLO Cup Pro GUI](docs/images/gui_preview.png)

## Features

- 🧪 **GPU-Accelerated Simulation** - CUDA support via CuPy for 100x speedup
- 📊 **Real-time Visualization** - Live degradation curves and statistics
- 💰 **Cost Optimization** - Built-in cost modeling for commercial viability
- 🎯 **Application Presets** - Optimized for cups, packaging, medical, fishing, textiles
- 🔬 **Multiple Degradation Modes** - Hydrolysis, UV photodegradation, enzymatic breakdown
- 📈 **Batch Processing** - Run parameter sweeps overnight
- 💻 **Cross-Platform** - Windows, macOS, Linux support

## Quick Start

### Windows (Easiest)

1. Download the latest release
2. Double-click `Launch_YOLO_Cup_Pro.bat`
3. Start simulating!

### From Source

```bash
git clone https://github.com/technologicsingularity/yolo-cup-pro.git
cd yolo-cup-pro
pip install -r requirements.txt
python gui.py
```

### Install via pip

```bash
pip install yolo-cup-pro
yolo-cup-gui  # Launch GUI
```

## Applications

| Use Case | Target Degradation | Cost Target |
|----------|-------------------|-------------|
| 🥤 Biodegradable Cups | < 50 years | <$2.00/kg |
| 📦 Food Packaging | < 2 years | <$3.00/kg |
| 🎣 Fishing Gear | < 5 years | <$5.00/kg |
| 🏥 Medical Implants | 6-24 months | <$10.00/kg |
| 🌱 Agricultural Mulch | < 1 year | <$1.00/kg |
| 👕 Textile Fibers | < 10 years | <$2.50/kg |

## Supported Polymers

| Polymer | Cost/kg | Degradation Rate | Best For |
|---------|---------|------------------|----------|
| PLA | $2.50 | Medium | Cups, packaging |
| PHA | $4.00 | Fast | Marine applications |
| Starch | $0.80 | Very Fast | Low-cost disposables |
| Chitosan | $3.00 | Fast | Medical, food contact |
| Lignin | $1.50 | Slow | Cost reduction |

## Usage

### GUI Mode

```bash
python gui.py
```

1. Adjust polymer composition sliders
2. Set environmental conditions
3. Click "Run Simulation"
4. View degradation curves and cost analysis

### Command Line

```bash
# Basic simulation
python -m yolo_cup_pro --composition "PLA:0.4,PHA:0.3,starch:0.2,chitosan:0.1" --years 50

# With specific environment
python -m yolo_cup_pro --composition "PLA:0.7,PHA:0.3" --years 100 --temperature 25 --humidity 60

# Launch GUI
python -m yolo_cup_pro --gui
```

### Python API

```python
from yolo_cup_pro import run_simulation, calculate_blend_cost

# Define composition
composition = {
    'PLA': 0.4,
    'PHA': 0.3,
    'starch': 0.2,
    'chitosan': 0.1
}

# Run simulation
results, stats = run_simulation(
    composition, 
    years=50,
    temperature=25,
    humidity=60
)

# Get cost
cost = calculate_blend_cost(composition)
print(f"Cost: ${cost:.2f}/kg")
print(f"50% degradation at: {stats['time_to_50pct']:.1f} years")
```

## Theory

YOLO Cup Pro uses **stochastic molecular dynamics** to model polymer degradation:

### Degradation Mechanisms

1. **Hydrolysis** - Water attacks ester bonds (Arrhenius kinetics)
2. **UV Photodegradation** - High-energy photons break bonds
3. **Enzymatic Breakdown** - Microbial enzymes cleave polymer chains (Michaelis-Menten kinetics)

### Mathematical Model

```
Rate = A × exp(-Ea/RT) × [Environment Factors]

Where:
- A = Pre-exponential factor
- Ea = Activation energy (polymer-specific)
- R = Gas constant
- T = Temperature
```

## Development

### Running Tests

```bash
pytest tests/
```

### Building Windows Executable

```bash
pyinstaller --onefile --windowed gui.py --name "YOLO Cup Pro"
```

### GPU Acceleration

For 100x speedup with NVIDIA GPUs:

```bash
pip install cupy-cuda11x  # Replace with your CUDA version
```

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## Roadmap

- [ ] Web dashboard for cloud simulation
- [ ] Machine learning optimization
- [ ] 3D visualization of polymer chains
- [ ] Export to COMSOL Multiphysics
- [ ] Mobile app for field testing

## License

MIT License - see [LICENSE](LICENSE) file

## Acknowledgments

- Built by Jordan Desilets & Alita
- Inspired by the need for truly biodegradable alternatives to plastic
- GPU acceleration powered by CuPy

## Contact

📧 technologicsingularity@gmail.com
🐙 GitHub: [@technologicsingularity](https://github.com/technologicsingularity)

---

**Star ⭐ this repo if you find it useful!**
