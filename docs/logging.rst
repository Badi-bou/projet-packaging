Logging
=======

Le package utilise le module standard :mod:`logging`, avec un logger par
module (``textools.core``, ``textools.cli``).

Comme le recommandent les bonnes pratiques pour une bibliothèque,
``textools`` ne configure pas le logging : il ajoute seulement un
:class:`logging.NullHandler`. C'est l'application qui choisit le niveau et
la destination des logs.

Dans votre propre code :

.. code-block:: python

   import logging
   import textools

   logging.basicConfig(level=logging.DEBUG)
   textools.count_words("un deux")   # affiche les logs de textools

Depuis la ligne de commande, utilisez ``-v`` (INFO), ``-vv`` (DEBUG) et
``--log-file`` pour enregistrer les logs dans un fichier.
