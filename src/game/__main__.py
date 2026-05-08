"""
# Le détroit de Zormuzh.
Tower defense.

> (!) Toute ressemblance à quelque évenement, personnes, organisations, serait purement fortuite.

src/game/main.py
"""

import sys

from game import constants, app

def main() -> None:
    """
    Point d'entrée principal du jeu.
    """
    arguments: list[str] = sys.argv
    
    wave_pause: int = constants.DEFAULT_WAVE_PAUSE

    if "--no-pause" in arguments:
        wave_pause = 1

    print("# Détroit de Zormuzh.")
    _app = app.App(
        wave_pause,
    )

main()
