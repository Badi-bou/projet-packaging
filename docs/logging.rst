Logging
=======

Chaque module a son propre logger (``textools.core``, ``textools.cli``), créé
avec le module standard :mod:`logging`.

Le package ajoute seulement un :class:`logging.NullHandler`. Il ne choisit ni
le niveau ni la destination des logs : c'est le programme qui l'utilise qui
décide. Ainsi, importer ``textools`` ne fait apparaître aucun message tant
que vous n'avez pas configuré le logging vous-même.

Pour voir les logs dans votre code :

.. code-block:: python

   import logging
   import textools

   logging.basicConfig(level=logging.DEBUG)
   textools.count_words("un deux")   # affiche les logs de textools

En ligne de commande, ``-v`` affiche les messages INFO, ``-vv`` les messages
DEBUG, et ``--log-file`` les enregistre en plus dans un fichier.
