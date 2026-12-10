Utilisation en Python
=====================

Les fonctions présentées ici s'importent directement depuis ``textools``.

Compter des mots et des caractères
----------------------------------

``count_chars`` compte les espaces, sauf avec ``include_spaces=False``.

.. doctest::

   >>> from textools import count_words, count_chars
   >>> count_words("Un deux trois")
   3
   >>> count_chars("a b c", include_spaces=False)
   3

Fréquence des mots
------------------

Les mots sont mis en minuscules avant d'être comptés. ``top`` limite le nombre
de résultats ; avec ``top=0``, la fonction renvoie tous les mots.

.. doctest::

   >>> from textools import word_frequencies
   >>> word_frequencies("le chat et le chien et le rat", top=2)
   [('le', 3), ('et', 2)]

Palindromes
-----------

La comparaison ne tient compte ni des espaces, ni de la ponctuation, ni des
majuscules, ni des accents.

.. doctest::

   >>> from textools import is_palindrome
   >>> is_palindrome("Ésope reste ici et se repose")
   True

Nettoyage
---------

``clean_text`` met le texte en minuscules, remplace la ponctuation par des
espaces (sauf les apostrophes et les traits d'union) et réduit les espaces
multiples. ``remove_accents=True`` retire en
plus les accents.

.. doctest::

   >>> from textools import clean_text
   >>> clean_text("Élève, très doué !", remove_accents=True)
   'eleve tres doue'

Statistiques d'un texte
-----------------------

``text_stats`` renvoie un dictionnaire avec les clés ``characters``,
``characters_no_spaces``, ``words``, ``unique_words``, ``sentences`` et
``avg_word_length``.

.. doctest::

   >>> from textools import text_stats
   >>> stats = text_stats("Le chat dort. Le chien joue !")
   >>> stats["words"], stats["sentences"]
   (6, 2)
