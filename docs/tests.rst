Tests
=====

Les tests utilisent ``pytest`` :

* **tests unitaires** : ``tests/test_core.py`` et ``tests/test_cli.py`` ;
* **tests de documentation** : les exemples ``>>>`` des docstrings sont
  exécutés grâce à l'option ``--doctest-modules`` (configurée dans
  ``pyproject.toml``).

.. code-block:: bash

   pip install -e ".[dev]"
   pytest -v

Les exemples de cette documentation sont eux aussi testables avec Sphinx :

.. code-block:: bash

   sphinx-build -b doctest docs docs/_build/doctest
