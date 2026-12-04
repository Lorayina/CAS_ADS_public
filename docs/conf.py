
# Configuration file for the Sphinx documentation builder.

import os
import sys

# Add the repository root to Python's import path
sys.path.insert(0, os.path.abspath(".."))

# Project information
project = "CAS Applied Data Science"
author = "CAS Applied Data Science"
release = "1.0"

# Sphinx extensions
extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",
    "sphinx.ext.viewcode",
]

# General configuration
templates_path = ["_templates"]
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]

# HTML output
html_theme = "sphinx_rtd_theme"
