"""
# Le détroit de Zormuzh.
src/game/inputs.py
"""

from typing import TYPE_CHECKING

import pyxel

if TYPE_CHECKING:
    from game.app import App
from maths.vectors import Vector2D
from game.constants import BUILD_TILES_GROUND
from game.towers import TowerDrone


class Mouse:
    """
    Gère la souris, clicks et affichage.
    """
    MOUSE_COLOR: int = pyxel.COLOR_GREEN
    RADAR_SPIN_SPEED: float = 3.0

    parent_app: 'App'
    click_time: int
    radar_spin_frame: int

    def __init__(self, parent_app: 'App') -> None:
        self.parent_app = parent_app
        self.click_time = 0
        self.radar_spin_frame = 0

    def update(self) -> None:
        # Décors.
        if pyxel.btn(pyxel.MOUSE_BUTTON_LEFT):
            self.click_time = 10

        if self.click_time > 0:
            self.click_time -= 1

        if pyxel.btn(pyxel.MOUSE_BUTTON_RIGHT):
            self.radar_spin_frame += 1

        # Construction.
        if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT):
            position: tuple[int, int] = (
                pyxel.mouse_x // 8 * 8 + 4,
                pyxel.mouse_y // 8 * 8 + 4,
            )
            tile: tuple[int, int] = pyxel.tilemaps[0].pget(
                position[0] // 8, 
                position[1] // 8
            ) 

            if tile in BUILD_TILES_GROUND:
                if position not in self.parent_app.slots:     
                    self.parent_app.slots.add(position)
                    TowerDrone(
                        self.parent_app,
                        Vector2D(
                            position[0],
                            position[1],
                        )
                    )

    def draw(self) -> None:
        # Souris.
        pyxel.line(
            pyxel.mouse_x,
            0.0,
            pyxel.mouse_x,
            pyxel.height,
            self.MOUSE_COLOR,
        )
        pyxel.line(
            0.0,
            pyxel.mouse_y,
            pyxel.width,
            pyxel.mouse_y,
            self.MOUSE_COLOR,
        )
        if self.click_time > 0:
            pyxel.rectb(
                pyxel.mouse_x - self.click_time,
                pyxel.mouse_y - self.click_time,
                2 * self.click_time,
                2 * self.click_time,
                self.MOUSE_COLOR,
            )
