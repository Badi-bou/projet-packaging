Interface en ligne de commande
==============================

Après installation, la commande ``textools`` est disponible
(ou ``python -m textools``).

Le texte peut être passé en argument, lu depuis un fichier avec ``-f``,
ou lu depuis l'entrée standard.

Commandes
---------

``stats``
   Affiche les statistiques générales du texte.

   .. code-block:: bash

      textools stats "Le chat dort. Le chien joue !"

``freq``
   Affiche les mots les plus fréquents (``-n`` / ``--top``, 10 par défaut).

   .. code-block:: bash

      textools freq --top 5 -f mon_texte.txt

``palindrome``
   Teste si le texte est un palindrome. Code de sortie ``0`` si oui, ``2`` sinon.

   .. code-block:: bash

      textools palindrome "Kayak"

``clean``
   Nettoie le texte (``--no-accents`` pour retirer les accents).

   .. code-block:: bash

      textools clean --no-accents "Élève, très doué !"

Options globales
----------------

.. list-table::
   :header-rows: 1

   * - Option
     - Effet
   * - ``-v`` / ``-vv``
     - Affiche les logs INFO / DEBUG sur la sortie d'erreur
   * - ``--log-file FICHIER``
     - Écrit aussi les logs dans un fichier
   * - ``--version``
     - Affiche la version
