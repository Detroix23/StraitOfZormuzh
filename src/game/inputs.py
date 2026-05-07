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
    Gère la souris.
    """
    MOUSE_COLOR: int = pyxel.COLOR_GREEN

    parent_app: 'App'
    click_time: int

    def __init__(self, parent_app: 'App') -> None:
        self.parent_app = parent_app
        self.click_time = 0

    def update(self) -> None:
        # Décors.
        if pyxel.btn(pyxel.MOUSE_BUTTON_LEFT):
            self.click_time = 10

        if self.click_time > 0:
            self.click_time -= 1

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
                    self.parent_app.entity_add(TowerDrone(
                        self.parent_app,
                        Vector2D(
                            position[0],
                            position[1],
                        )
                    ))

    def draw(self) -> None:
        # Souris.
        pyxel.rect(
            pyxel.mouse_x,
            0.0,
            1.0,
            pyxel.height,
            self.MOUSE_COLOR,
        )
        pyxel.rect(
            0.0,
            pyxel.mouse_y,
            pyxel.width,
            1.0,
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
