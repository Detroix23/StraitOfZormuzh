from vector import Vector2D
from typing import Final




TRANSPARENCY: Final[int] = 8
START_POSITION: Final[Vector2D] = Vector2D(0.0, 20.0)
PYXRES: Final[str] = "theme.pyxres"
PATH: Final[list[Vector2D]] = [
    Vector2D (0, 20),
    Vector2D (115, 20),
    Vector2D (115, 35),
    Vector2D (92, 35),
    Vector2D (92, 45),
    Vector2D (75, 45),
    Vector2D (75, 35),
    Vector2D (45, 35),
    Vector2D (45, 45),
    Vector2D (20, 45),
    Vector2D (10, 55),
    Vector2D (12, 90),
    Vector2D (30, 105),
    Vector2D (45, 105),
    Vector2D (60, 75),
    Vector2D (100, 75),
    Vector2D (107, 88),
    Vector2D (107, 128),
]
BUILD_TILES_WATER: set[tuple[int, int]] = {
    (4, 9)
}
BUILD_TILES_GROUND: set[tuple[int, int]] = {
    (4, 8),
    (5, 9),
}


WINDOW_HEIGHT: int = 160
WINDOW_WIDTH: int = 128