from setuptools import setup, find_packages

setup(
    name="battlesnake-viewer",
    version="1.0.0",
    description="Python implementation of Battlesnake Game States viewer",
    author="zasenko",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    python_requires=">=3.10",
    install_requires=[
        "requests>=2.31.0",
        "websocket-client>=1.6.0",
        "click>=8.1.7",
        "colorama>=0.4.6",
    ],
    entry_points={
        "console_scripts": [
            "battlesnake-viewer=battlesnake.console_viewer:main",
        ],
    },
)
