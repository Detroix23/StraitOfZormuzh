"""
# Le détroit de Zormuzh.
src/game/constants.py
"""
import pathlib
from typing import Final

import pyxel

from maths.vectors import Vector2D


ARGUMENTS: Final[list[str]] = [
    "--no-pause",
    "--no-music",
    "--debug",
]

DISCLAIMER_MESSAGE_FR: Final[str] = """

╔═╦═══════════════════════════════════════════════════════════════════════════════════════════╗
║!║Toute ressemblance à quelque évènement, personnes, organisations, serait purement fortuite.║
╚═╩═══════════════════════════════════════════════════════════════════════════════════════════╝

"""

PYXRES_PATH: Final[pathlib.Path] = pathlib.Path("../../resources/theme.pyxres")
QUIT_KEY: Final[int] = pyxel.KEY_ESCAPE

WINDOW_TITLE: Final[str] = "Détroit de Zormuzh © par le Samossad."
WINDOW_HEIGHT: Final[int] = 160
WINDOW_WIDTH: Final[int] = 128
WINDOW_FPS: Final[int] = 25
TRANSPARENCY: Final[int] = 8

DEFAULT_WAVE_PAUSE: int = 200
STARTING_MONEY: int = 967

START_POSITION: Final[Vector2D] = Vector2D(-16.0, 20.0)
PATH: Final[list[Vector2D]] = [
    Vector2D(-16.0, 20.0),
    Vector2D(115.0, 20.0),
    Vector2D(115.0, 35.0),
    Vector2D(92.0, 35.0),
    Vector2D(92.0, 45.0),
    Vector2D(75.0, 45.0),
    Vector2D(75.0, 35.0),
    Vector2D(45.0, 35.0),
    Vector2D(45.0, 45.0),
    Vector2D(20.0, 45.0),
    Vector2D(10.0, 55.0),
    Vector2D(12.0, 90.0),
    Vector2D(30.0, 105.0),
    Vector2D(45.0, 105.0),
    Vector2D(60.0, 75.0),
    Vector2D(100.0, 75.0),
    Vector2D(107.0, 88.0),
    Vector2D(107.0, 128.0),
]
""" Le chemin fixé que suivent les bateaux. """

BUILD_TILES_WATER: Final[set[tuple[int, int]]] = {
    (4, 9)
}
BUILD_TILES_GROUND: Final[set[tuple[int, int]]] = {
    (4, 8),
    (5, 8),
}

# Moved from mouse.py to here
MOUSE_COLOR: int = pyxel.COLOR_GREEN
RADAR_SPIN_SPEED: float = 6.0
SOUND_PLACE_CHANNEL: int = 2
SOUND_PLACE_ID: int = 12
SOUND_RADAR_SPIN_CHANNEL: int = 2
SOUND_RADAR_SPIN_ID: int = 13