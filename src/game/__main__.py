"""
# Le détroit de Zormuzh.
Tower defense.

> (!) Toute ressemblance à quelque évènement, personnes, organisations, serait purement fortuite.

src/game/main.py
"""

import sys

from helpers import debug
from game import constants, app

def main() -> None:
    """
    Point d'entrée principal du jeu.
    """
    print("# Détroit de Zormuzh.")

    arguments: list[str] = sys.argv
    
    wave_pause: int = constants.DEFAULT_WAVE_PAUSE
    enable_music: bool = True
    enable_menu = True
    debug.Debugger(level=-1)

    if "--debug" in arguments:
        debug.Debugger(level=2)
        debug.debugger.print("game.main() Argument: `--debug` enabled.")

    if "--no-pause" in arguments:
        debug.debugger.print("game.main() Argument: `--no-pause` enabled.")
        wave_pause = 1
    if "--no-music" in arguments:
        debug.debugger.print("game.main() Argument: `--no-music` enabled.")
        enable_music = False
    if "--no-menu" in arguments:
        debug.debugger.print("game.main() Argument: `--no-menu` enabled.")
        enable_menu = False

    application = app.App(
        wave_pause,
        enable_music,
        enable_menu,
    )

    application.run()

main()
