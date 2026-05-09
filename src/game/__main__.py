"""
# Le détroit de Zormuzh.
Tower defense.

> (!) Toute ressemblance à quelque évènement, personnes, organisations, serait purement fortuite.

src/game/main.py
"""

import sys

from game import constants, app, debug

def main() -> None:
    """
    Point d'entrée principal du jeu.
    """
    print("# Détroit de Zormuzh.")

    arguments: list[str] = sys.argv
    
    wave_pause: int = constants.DEFAULT_WAVE_PAUSE
    enable_music: bool = True
    debug_level: int = -1

    if "--no-pause" in arguments:
        print("(?) game.main() Argument: `--no-pause` enabled.")
        wave_pause = 1
    if "--no-music" in arguments:
        print("(?) game.main() Argument: `--no-music` enabled.")
        enable_music = False
    if "--debug" in arguments:
        print("(?) game.main() Argument: `--debug` enabled.")
        debug_level = 2
    
    debug.Debugger(debug_level)

    _app = app.App(
        wave_pause,
        enable_music,
    )

main()
