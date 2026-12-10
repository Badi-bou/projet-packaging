"""Fonctions principales d'analyse de texte.

Chaque fonction contient des exemples dans sa docstring, exécutés
automatiquement comme tests de documentation (doctests) par pytest.
"""

import logging
import re
import unicodedata
from collections import Counter
from typing import Dict, List, Tuple

logger = logging.getLogger(__name__)

_WORD_RE = re.compile(r"[^\W\d_]+(?:['’-][^\W\d_]+)*", re.UNICODE)


def _check_str(text) -> None:
    if not isinstance(text, str):
        logger.error("Entrée invalide de type %s", type(text).__name__)
        raise TypeError(f"Le texte doit être une chaîne, pas {type(text).__name__}")


def _strip_accents(text: str) -> str:
    decomposed = unicodedata.normalize("NFD", text)
    return "".join(c for c in decomposed if unicodedata.category(c) != "Mn")


def clean_text(text: str, remove_accents: bool = False) -> str:
    """Nettoie un texte : minuscules, ponctuation retirée, espaces normalisés.

    >>> clean_text("  Bonjour,   le MONDE !  ")
    'bonjour le monde'
    >>> clean_text("Élève très doué", remove_accents=True)
    'eleve tres doue'
    """
    _check_str(text)
    logger.debug("Nettoyage d'un texte de %d caractères", len(text))
    result = text.lower()
    if remove_accents:
        result = _strip_accents(result)
    result = re.sub(r"[^\w\s'’-]", " ", result)
    return " ".join(result.split())


def tokenize(text: str) -> List[str]:
    """Découpe un texte en mots (en minuscules).

    >>> tokenize("L'été, c'est super !")
    ["l'été", "c'est", 'super']
    """
    _check_str(text)
    return [m.group(0).lower() for m in _WORD_RE.finditer(text)]


def count_words(text: str) -> int:
    """Compte le nombre de mots d'un texte.

    >>> count_words("Un deux trois")
    3
    >>> count_words("")
    0
    """
    n = len(tokenize(text))
    logger.info("%d mot(s) compté(s)", n)
    return n


def count_chars(text: str, include_spaces: bool = True) -> int:
    """Compte les caractères d'un texte.

    >>> count_chars("a b c")
    5
    >>> count_chars("a b c", include_spaces=False)
    3
    """
    _check_str(text)
    if include_spaces:
        return len(text)
    return sum(1 for c in text if not c.isspace())


def word_frequencies(text: str, top: int = 0) -> List[Tuple[str, int]]:
    """Renvoie les mots les plus fréquents, triés par fréquence décroissante.

    ``top=0`` renvoie tous les mots.

    >>> word_frequencies("le chat et le chien et le rat", top=2)
    [('le', 3), ('et', 2)]
    """
    if top < 0:
        raise ValueError("top doit être positif ou nul")
    counter = Counter(tokenize(text))
    logger.debug("%d mot(s) distinct(s)", len(counter))
    return counter.most_common(top or None)


def is_palindrome(text: str) -> bool:
    """Indique si un texte est un palindrome (sans tenir compte des
    espaces, de la ponctuation, de la casse et des accents).

    >>> is_palindrome("Ésope reste ici et se repose")
    True
    >>> is_palindrome("Python")
    False
    """
    _check_str(text)
    letters = [c for c in _strip_accents(text.lower()) if c.isalnum()]
    result = bool(letters) and letters == letters[::-1]
    logger.debug("Palindrome ? %s", result)
    return result


def text_stats(text: str) -> Dict[str, float]:
    """Calcule un résumé statistique d'un texte.

    >>> stats = text_stats("Le chat dort. Le chien joue !")
    >>> stats["words"], stats["sentences"], stats["unique_words"]
    (6, 2, 5)
    """
    words = tokenize(text)
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    avg = sum(len(w) for w in words) / len(words) if words else 0.0
    stats = {
        "characters": count_chars(text),
        "characters_no_spaces": count_chars(text, include_spaces=False),
        "words": len(words),
        "unique_words": len(set(words)),
        "sentences": len(sentences),
        "avg_word_length": round(avg, 2),
    }
    logger.info("Statistiques calculées : %s", stats)
    return stats
