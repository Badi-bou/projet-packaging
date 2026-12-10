# textools

Petit package Python d'analyse de texte : statistiques, fréquences de mots,
détection de palindromes et nettoyage de texte. Il s'utilise comme
bibliothèque **et** en ligne de commande.

## Installation

Depuis le dossier du projet :

```bash
pip install .
```

En mode développement (avec les outils de test) :

```bash
pip install -e ".[dev]"
```

Ou directement depuis GitHub :

```bash
pip install git+https://github.com/flahshin/Pakage.git
```

## Utilisation en Python

```python
from textools import count_words, word_frequencies, is_palindrome, text_stats, clean_text

count_words("Bonjour le monde")                    # 3
word_frequencies("le chat et le chien", top=1)     # [('le', 2)]
is_palindrome("Ésope reste ici et se repose")      # True
clean_text("Élève, très doué !", remove_accents=True)  # 'eleve tres doue'
text_stats("Le chat dort. Le chien joue !")
```

## Interface en ligne de commande

Après installation, la commande `textools` est disponible
(ou `python -m textools`) :

```bash
textools stats "Le chat dort. Le chien joue !"
textools freq --top 5 -f mon_texte.txt
textools palindrome "Kayak"
textools clean --no-accents "Élève, très doué !"
echo "texte depuis stdin" | textools stats
```

Options globales :

| Option | Effet |
|---|---|
| `-v` / `-vv` | Affiche les logs INFO / DEBUG sur la sortie d'erreur |
| `--log-file FICHIER` | Écrit aussi les logs dans un fichier |
| `--version` | Affiche la version |

`textools palindrome` renvoie le code de sortie `0` si c'est un palindrome, `2` sinon.

## Logging

Le package utilise le module standard `logging` (un logger par module,
`textools.core`, `textools.cli`). La bibliothèque n'impose aucune
configuration (elle ajoute seulement un `NullHandler`) ; c'est la CLI qui
configure le niveau selon `-v`.

## Tests

Les tests utilisent `pytest` :

- **tests unitaires** : `tests/test_core.py` et `tests/test_cli.py` ;
- **tests de documentation** : les exemples des docstrings (`>>>`) sont
  exécutés automatiquement grâce à `--doctest-modules` (configuré dans
  `pyproject.toml`).

```bash
pip install -e ".[dev]"
pytest -v
```

## Documentation (Sphinx)

La documentation complète est dans `docs/` et se génère avec Sphinx
(la référence de l'API est tirée automatiquement des docstrings) :

```bash
pip install -e ".[docs]"
sphinx-build -b html docs docs/_build/html
```

Puis ouvrir `docs/_build/html/index.html`. Sous Windows on peut aussi
lancer `docs\make.bat html`.

Les exemples de la documentation sont testables avec :

```bash
sphinx-build -b doctest docs docs/_build/doctest
```

## Structure

```
Pakage/
├── pyproject.toml      # configuration du package
├── README.md
├── docs/               # documentation Sphinx (conf.py, pages .rst)
├── src/textools/
│   ├── __init__.py     # API publique
│   ├── __main__.py     # python -m textools
│   ├── core.py         # fonctions d'analyse (avec doctests)
│   └── cli.py          # interface en ligne de commande
└── tests/
    ├── test_core.py
    └── test_cli.py
```

## Licence

MIT
