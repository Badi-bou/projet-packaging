Tests
=====

Les tests tournent avec pytest. Les tests unitaires sont dans
``tests/test_core.py`` et ``tests/test_cli.py``. Les exemples ``>>>`` écrits
dans les docstrings servent aussi de tests, car ``pyproject.toml`` active
l'option ``--doctest-modules``.

.. code-block:: bash

   pip install -e ".[dev]"
   pytest -v

Sphinx peut aussi exécuter les exemples de cette documentation pour vérifier
qu'ils donnent toujours le résultat affiché :

.. code-block:: bash

   sphinx-build -b doctest docs docs/_build/doctest
