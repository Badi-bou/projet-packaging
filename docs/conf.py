"""Configuration Sphinx pour la documentation de textools."""

import os
import sys

# Permet à autodoc d'importer le package sans l'installer.
sys.path.insert(0, os.path.abspath("../src"))

import textools  # noqa: E402

project = "textools"
author = "Franck"
copyright = "2026, Franck"
release = textools.__version__
version = release

language = "fr"

extensions = [
    "sphinx.ext.autodoc",      # documentation tirée des docstrings
    "sphinx.ext.napoleon",     # docstrings style Google / NumPy
    "sphinx.ext.viewcode",     # liens vers le code source
    "sphinx.ext.doctest",      # `make doctest` exécute les exemples
    "sphinx.ext.autosummary",
]

autodoc_default_options = {
    "members": True,
    "undoc-members": False,
    "show-inheritance": True,
}
autodoc_typehints = "description"
autosummary_generate = True

# Les exemples des docstrings (affichés dans api.rst) sont testés par
# `sphinx-build -b doctest` : on y rend les fonctions disponibles.
doctest_global_setup = "from textools.core import *"

templates_path = ["_templates"]
exclude_patterns = ["_build"]

html_theme = "sphinx_rtd_theme"
html_static_path = []
html_title = f"textools {release}"
