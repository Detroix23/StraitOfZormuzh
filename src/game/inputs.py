"""
# Le détroit de Zormuzh.
src/game/inputs.py
"""
import pyxel

from maths.vectors import Vector2D
from game.constants import BUILD_TILES_GROUND
from game.states import GameState
from game.towers import TowerDrone


class Mouse:
    """
    Gère la souris, clicks et affichage.
    """
    MOUSE_COLOR: int = pyxel.COLOR_GREEN
    RADAR_SPIN_SPEED: float = 3.0

    state: GameState
    click_time: int
    radar_spin_frame: int

    def __init__(self, state: GameState) -> None:
        self.state = state
        self.click_time = 0
        self.radar_spin_frame = 0

    def update(self) -> None:
        if self.state.is_game_over():
            if mouse_clicked():
                pyxel.quit()

        else:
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
                    if position not in self.state.slots:     
                        self.state.slots.add(position)
                        TowerDrone(
                            self.state,
                            Vector2D(
                                position[0],
                                position[1],
                            )
                        )
    
    def draw(self) -> None:
        if self.state.is_game_over():
            pyxel.rect(
                pyxel.mouse_x,
                pyxel.mouse_y,
                1.0,
                1.0,
                pyxel.COLOR_GRAY,
            )
        else:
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

def mouse_clicked() -> bool:
    """
    Renvoie `True` si n'importe quel bouton de la souris est pressé.
    """
    return (
        pyxel.btn(pyxel.MOUSE_BUTTON_LEFT)
        or pyxel.btn(pyxel.MOUSE_BUTTON_MIDDLE)
        or pyxel.btn(pyxel.MOUSE_BUTTON_RIGHT)
    )
