# textools

textools analyse des textes en français ou en anglais : il compte les mots et
les caractères, classe les mots par fréquence, repère les palindromes et
nettoie la ponctuation. On l'utilise depuis Python ou avec la commande
`textools`.

## Installation

Il faut Python 3.8 ou plus récent. Depuis le dossier du projet :

```bash
pip install .
```

Pour travailler sur le code, installez-le en mode éditable avec pytest :

```bash
pip install -e ".[dev]"
```

Vous pouvez aussi l'installer directement depuis GitHub :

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

`text_stats` renvoie un dictionnaire avec le nombre de caractères (avec et
sans espaces), de mots, de mots distincts et de phrases, ainsi que la longueur
moyenne des mots.

## Ligne de commande

L'installation ajoute la commande `textools`. `python -m textools` fait la
même chose. Le texte se passe en argument, dans un fichier avec `-f`, ou par
l'entrée standard :

```bash
textools stats "Le chat dort. Le chien joue !"
textools freq --top 5 -f mon_texte.txt
textools palindrome "Kayak"
textools clean --no-accents "Élève, très doué !"
echo "texte depuis stdin" | textools stats
```

Sans `--top`, `freq` affiche les 10 mots les plus fréquents. `palindrome`
sort avec le code `0` si le texte est un palindrome et `2` sinon, ce qui
permet de l'utiliser dans un script.

Ces options se placent avant la sous-commande :

| Option | Effet |
|---|---|
| `-v` / `-vv` | Affiche les logs INFO / DEBUG sur la sortie d'erreur |
| `--log-file FICHIER` | Écrit aussi les logs dans un fichier |
| `--version` | Affiche la version |

## Logging

Chaque module a son propre logger (`textools.core`, `textools.cli`), créé
avec le module standard `logging`. Le package lui-même ajoute seulement un
`NullHandler` et ne choisit ni le niveau ni la destination des logs : c'est
le programme qui l'utilise qui décide. La commande `textools` règle le niveau
d'après `-v`.

## Tests

Les tests tournent avec pytest. `tests/test_core.py` et `tests/test_cli.py`
contiennent les tests unitaires. Les exemples `>>>` écrits dans les
docstrings servent aussi de tests, car `pyproject.toml` active l'option
`--doctest-modules`.

```bash
pip install -e ".[dev]"
pytest -v
```

## Documentation Sphinx

La documentation complète se trouve dans `docs/`. Sphinx construit la page de
référence de l'API à partir des docstrings du code.

```bash
pip install -e ".[docs]"
sphinx-build -b html docs docs/_build/html
```

Ouvrez ensuite `docs/_build/html/index.html`. Sous Windows, `docs\make.bat html`
donne le même résultat. Pour vérifier que les exemples de la documentation
donnent toujours le bon résultat :

```bash
sphinx-build -b doctest docs docs/_build/doctest
```

## Organisation des fichiers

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
