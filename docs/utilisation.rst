Utilisation en Python
=====================

Toutes les fonctions principales sont importables depuis ``textools``.

Compter des mots et des caractères
----------------------------------

.. doctest::

   >>> from textools import count_words, count_chars
   >>> count_words("Un deux trois")
   3
   >>> count_chars("a b c", include_spaces=False)
   3

Fréquence des mots
------------------

.. doctest::

   >>> from textools import word_frequencies
   >>> word_frequencies("le chat et le chien et le rat", top=2)
   [('le', 3), ('et', 2)]

Palindromes
-----------

La comparaison ignore les espaces, la ponctuation, la casse et les accents.

.. doctest::

   >>> from textools import is_palindrome
   >>> is_palindrome("Ésope reste ici et se repose")
   True

Nettoyage
---------

.. doctest::

   >>> from textools import clean_text
   >>> clean_text("Élève, très doué !", remove_accents=True)
   'eleve tres doue'

Statistiques complètes
----------------------

.. doctest::

   >>> from textools import text_stats
   >>> stats = text_stats("Le chat dort. Le chien joue !")
   >>> stats["words"], stats["sentences"]
   (6, 2)
