# Windows Installation Guide

## Quick Start (Double-Click)

1. **Install Python 3.8+**
   - Download from https://python.org/downloads
   - ⚠️ Check "Add Python to PATH" during installation

2. **Download YOLO Cup Pro**
   - Download ZIP from GitHub
   - Extract to any folder (e.g., `C:\YOLO-Cup-Pro`)

3. **Launch Application**
   - Double-click `Launch_YOLO_Cup_Pro.bat`
   - First launch will install dependencies automatically

## Manual Installation

If the batch file doesn't work:

```cmd
# Open Command Prompt
cd C:\path\to\yolo-cup-pro
pip install -r requirements.txt
python gui.py
```

## Troubleshooting

### "Python is not recognized"
- Reinstall Python and check "Add to PATH"
- Or use full path: `C:\Users\YourName\AppData\Local\Programs\Python\Python311\python.exe gui.py`

### "No module named numpy"
- Run: `pip install numpy matplotlib`

### Application won't start
- Check Windows Defender isn't blocking Python
- Run Command Prompt as Administrator
- Check `.dev_log.txt` for error messages

## GPU Acceleration (Optional)

For NVIDIA GPUs (10x faster):

```cmd
pip install cupy-cuda11x  # Match your CUDA version
```

Check CUDA version: `nvidia-smi`

## Uninstall

Simply delete the folder. No registry entries created.

## Support

📧 technologicsingularity@gmail.com
🐙 GitHub Issues: https://github.com/technologicsingularity/yolo-cup-pro/issues
