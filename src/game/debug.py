"""
# Le détroit de Zormuzh.
src/game/debug.py
"""
import sys

from game.constants import DEBUG

LEVELS: dict[int, str] = {
    0: "- ",
    1: "(?)",
    2: "(!)",
}

def dp(message: str, level: int = 1, *, end: str = "\n", flush: bool = True) -> None:
    """
    Affichage de débogage. Activé si `DEBUG` est `True`.
    """
    if DEBUG:
        level_string: str
        try:
            level_string = LEVELS[level]
        except KeyError:
            level_string = LEVELS[1]

        sys.stdout.write(f"({level_string}){message}{end}")
        if flush:
            sys.stdout.flush()
    