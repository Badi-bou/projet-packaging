"""Interface en ligne de commande de textools.

Exemples :

    textools stats "Le chat dort."
    textools freq --top 5 -f mon_texte.txt
    textools palindrome "Kayak"
    textools clean --no-accents "Élève, très doué !"
"""

import argparse
import logging
import sys
from typing import List, Optional

from . import __version__
from .core import clean_text, is_palindrome, text_stats, word_frequencies

logger = logging.getLogger(__name__)


def _read_input(args: argparse.Namespace) -> str:
    if args.file:
        logger.info("Lecture du fichier %s", args.file)
        with open(args.file, encoding="utf-8") as fh:
            return fh.read()
    if args.text is not None:
        return args.text
    logger.info("Lecture depuis l'entrée standard")
    return sys.stdin.read()


def _add_input_args(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("text", nargs="?", help="Texte à analyser (sinon stdin)")
    parser.add_argument("-f", "--file", help="Lire le texte depuis un fichier")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="textools", description="Outils d'analyse de texte."
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument(
        "-v", "--verbose", action="count", default=0,
        help="Plus de logs (-v = INFO, -vv = DEBUG)",
    )
    parser.add_argument("--log-file", help="Écrire les logs dans un fichier")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("stats", help="Statistiques générales du texte")
    _add_input_args(p)

    p = sub.add_parser("freq", help="Mots les plus fréquents")
    _add_input_args(p)
    p.add_argument("-n", "--top", type=int, default=10, help="Nombre de mots (défaut 10)")

    p = sub.add_parser("palindrome", help="Teste si le texte est un palindrome")
    _add_input_args(p)

    p = sub.add_parser("clean", help="Nettoie le texte")
    _add_input_args(p)
    p.add_argument("--no-accents", action="store_true", help="Retire les accents")
    return parser


def setup_logging(verbosity: int, log_file: Optional[str] = None) -> None:
    level = {0: logging.WARNING, 1: logging.INFO}.get(verbosity, logging.DEBUG)
    handlers: List[logging.Handler] = [logging.StreamHandler(sys.stderr)]
    if log_file:
        handlers.append(logging.FileHandler(log_file, encoding="utf-8"))
    logging.basicConfig(
        level=level,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        handlers=handlers,
        force=True,
    )


def main(argv: Optional[List[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    setup_logging(args.verbose, args.log_file)
    logger.debug("Arguments : %s", args)

    try:
        text = _read_input(args)
    except OSError as exc:
        logger.error("Impossible de lire l'entrée : %s", exc)
        print(f"Erreur : {exc}", file=sys.stderr)
        return 1

    if args.command == "stats":
        for key, value in text_stats(text).items():
            print(f"{key:22} {value}")
    elif args.command == "freq":
        for word, n in word_frequencies(text, top=args.top):
            print(f"{word:20} {n}")
    elif args.command == "palindrome":
        result = is_palindrome(text)
        print("Oui, c'est un palindrome." if result else "Non, ce n'est pas un palindrome.")
        return 0 if result else 2
    elif args.command == "clean":
        print(clean_text(text, remove_accents=args.no_accents))
    return 0


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
