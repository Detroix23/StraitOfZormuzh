"""
# Le détroit de Zormuzh.
Tower defense.

> (!) Toute ressemblance à quelque évènement, personnes, organisations, serait purement fortuite.

src/game/main.py
"""

import sys

from game import constants, app

def main() -> None:
    """
    Point d'entrée principal du jeu.
    """
    print("# Détroit de Zormuzh.")

    arguments: list[str] = sys.argv
    
    wave_pause: int = constants.DEFAULT_WAVE_PAUSE

    if "--no-pause" in arguments:
        print("(?) game.main() Argument: `--no-pause` enabled.")
        wave_pause = 1

    _app = app.App(
        wave_pause,
    )

main()
