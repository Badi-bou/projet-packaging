Ligne de commande
=================

L'installation ajoute la commande ``textools``. ``python -m textools`` fait la
même chose.

Le texte se passe en argument, dans un fichier avec ``-f``, ou par l'entrée
standard.

Commandes
---------

``stats``
   Affiche le nombre de caractères, de mots, de mots distincts et de phrases,
   ainsi que la longueur moyenne des mots.

   .. code-block:: bash

      textools stats "Le chat dort. Le chien joue !"

``freq``
   Affiche les mots les plus fréquents, 10 par défaut. ``-n`` ou ``--top``
   change ce nombre.

   .. code-block:: bash

      textools freq --top 5 -f mon_texte.txt

``palindrome``
   Dit si le texte est un palindrome. La commande sort avec le code ``0`` si
   c'est le cas et ``2`` sinon, ce qui permet de l'utiliser dans un script.

   .. code-block:: bash

      textools palindrome "Kayak"

``clean``
   Affiche le texte en minuscules, sans ponctuation à part les apostrophes
   et les traits d'union. ``--no-accents``
   retire aussi les accents.

   .. code-block:: bash

      textools clean --no-accents "Élève, très doué !"

Options globales
----------------

Ces options se placent avant la sous-commande.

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
