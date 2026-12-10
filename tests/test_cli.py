"""Tests de l'interface en ligne de commande."""

import pytest

from textools.cli import main


def test_stats(capsys):
    assert main(["stats", "Le chat dort."]) == 0
    out = capsys.readouterr().out
    assert "words" in out and "3" in out


def test_freq_top(capsys):
    assert main(["freq", "-n", "1", "a b a"]) == 0
    assert capsys.readouterr().out.split() == ["a", "2"]


def test_palindrome_exit_codes(capsys):
    assert main(["palindrome", "kayak"]) == 0
    assert main(["palindrome", "python"]) == 2


def test_clean(capsys):
    main(["clean", "--no-accents", "Élève, très doué !"])
    assert capsys.readouterr().out.strip() == "eleve tres doue"


def test_file_input(tmp_path, capsys):
    f = tmp_path / "texte.txt"
    f.write_text("bonjour bonjour monde", encoding="utf-8")
    main(["freq", "-f", str(f)])
    assert "bonjour" in capsys.readouterr().out


def test_missing_file(capsys):
    assert main(["stats", "-f", "fichier_inexistant.txt"]) == 1


def test_log_file(tmp_path):
    log = tmp_path / "out.log"
    main(["-vv", "--log-file", str(log), "stats", "abc"])
    assert "DEBUG" in log.read_text(encoding="utf-8")


def test_version(capsys):
    with pytest.raises(SystemExit):
        main(["--version"])
    assert "textools" in capsys.readouterr().out
