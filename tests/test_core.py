"""Tests unitaires des fonctions de textools.core."""

import logging

import pytest

from textools import core


class TestCleanText:
    def test_lowercase_and_punctuation(self):
        assert core.clean_text("Salut, TOI !") == "salut toi"

    def test_remove_accents(self):
        assert core.clean_text("Où ça ?", remove_accents=True) == "ou ca"

    def test_type_error(self):
        with pytest.raises(TypeError):
            core.clean_text(123)


class TestCounts:
    @pytest.mark.parametrize(
        "text, expected",
        [("", 0), ("un", 1), ("un deux, trois !", 3), ("aujourd'hui il pleut", 3)],
    )
    def test_count_words(self, text, expected):
        assert core.count_words(text) == expected

    def test_count_chars(self):
        assert core.count_chars("ab cd") == 5
        assert core.count_chars("ab cd", include_spaces=False) == 4


class TestFrequencies:
    def test_order(self):
        freqs = core.word_frequencies("b a b c b a")
        assert freqs[0] == ("b", 3)
        assert freqs[1] == ("a", 2)

    def test_case_insensitive(self):
        assert core.word_frequencies("Chat chat CHAT") == [("chat", 3)]

    def test_negative_top(self):
        with pytest.raises(ValueError):
            core.word_frequencies("a", top=-1)


class TestPalindrome:
    @pytest.mark.parametrize("text", ["kayak", "Engage le jeu que je le gagne", "A man, a plan, a canal: Panama"])
    def test_true(self, text):
        assert core.is_palindrome(text)

    @pytest.mark.parametrize("text", ["python", "", "!!!"])
    def test_false(self, text):
        assert not core.is_palindrome(text)


def test_text_stats_empty():
    stats = core.text_stats("")
    assert stats["words"] == 0
    assert stats["avg_word_length"] == 0.0


def test_text_stats_values():
    stats = core.text_stats("Un chat. Deux chats!")
    assert stats["words"] == 4
    assert stats["sentences"] == 2
    assert stats["avg_word_length"] == 3.75


def test_logging_emitted(caplog):
    with caplog.at_level(logging.INFO, logger="textools"):
        core.count_words("un deux")
    assert "2 mot(s)" in caplog.text
