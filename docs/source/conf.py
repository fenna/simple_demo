# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

import sys
from pathlib import Path

# -- Project information -----------------------------------------------------

project = "simple demo project"
copyright = "2026, Feenstra"
author = "F.Feenstra"
release = "0.1.0"

# -- General configuration ---------------------------------------------------

# Make the modules in src/ importable by autodoc.
# conf.py is in docs/source/, so parents[2] is the project root.
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

# allow sphinx to extract documentation from the project's modules
extensions = [
    "sphinx.ext.autodoc",
]

templates_path = ["_templates"]
exclude_patterns = []

html_theme = "furo"
