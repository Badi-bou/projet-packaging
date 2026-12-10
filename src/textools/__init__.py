"""textools : petits outils d'analyse de texte.

Exemple :

>>> from textools import count_words
>>> count_words("Bonjour le monde")
3
"""

import logging

from .core import (
    clean_text,
    count_chars,
    count_words,
    is_palindrome,
    text_stats,
    word_frequencies,
)

__version__ = "0.1.0"

__all__ = [
    "clean_text",
    "count_chars",
    "count_words",
    "is_palindrome",
    "text_stats",
    "word_frequencies",
    "__version__",
]

# Bonne pratique pour une bibliothèque : ne pas configurer le logging,
# seulement ajouter un NullHandler. C'est l'application (ex. la CLI) qui configure.
logging.getLogger(__name__).addHandler(logging.NullHandler())
