from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="yolo-cup-pro",
    version="1.0.0",
    author="Jordan Desilets",
    author_email="technologicsingularity@gmail.com",
    description="Professional polymer degradation simulator for biodegradable materials",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/technologicsingularity/yolo-cup-pro",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Science/Research",
        "Topic :: Scientific/Engineering :: Chemistry",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=[
        "numpy>=1.21.0",
        "matplotlib>=3.5.0",
    ],
    extras_require={
        "gpu": ["cupy>=11.0.0"],
        "dev": ["pytest>=7.0", "black>=22.0", "flake8>=4.0"],
    },
    entry_points={
        "console_scripts": [
            "yolo-cup=yolo_cup_pro:main",
        ],
        "gui_scripts": [
            "yolo-cup-gui=gui:main",
        ],
    },
)
