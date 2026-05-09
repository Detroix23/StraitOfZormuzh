"""
# Le détroit de Zormuzh.
src/game/inputs.py
"""
import pyxel

from maths.vectors import Vector2D
from game.constants import BUILD_TILES_GROUND
from game.states import GameState
from game.drone_tower import TowerDrone


class Mouse:
    """
    Gère la souris, clicks et affichage.
    """
    MOUSE_COLOR: int = pyxel.COLOR_GREEN
    RADAR_SPIN_SPEED: float = 3.0
    SOUND_PLACE_CHANNEL: int = 2
    SOUND_PLACE_ID: int = 12
    SOUND_RADAR_SPIN_CHANNEL: int = 2
    SOUND_RADAR_SPIN_ID: int = 13

    state: GameState
    click_time: int
    radar_spin: float
    radar_spin_speed: float

    def __init__(self, state: GameState) -> None:
        self.state = state
        self.click_time = 0
        self.radar_spin = 0.0
        self.radar_spin_speed = 10.0

    def update(self) -> None:
        if self.state.is_game_over():
            if mouse_clicked():
                pyxel.quit()

        else:
            # Effects.
            if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT):
                self.click_time = 10
                pyxel.play(
                    self.SOUND_PLACE_CHANNEL, 
                    self.SOUND_PLACE_ID, 
                    sec=0.1,
                    resume=True,
                )

            if self.click_time > 0:
                self.click_time -= 1

            if pyxel.btnp(pyxel.MOUSE_BUTTON_RIGHT):
                self.radar_spin = (self.radar_spin + self.radar_spin_speed) % 90.0
                pyxel.play(
                    self.SOUND_RADAR_SPIN_CHANNEL, 
                    self.SOUND_RADAR_SPIN_ID, 
                    resume=True,
                )
            elif self.radar_spin % 90.0 != 0.0:
                self.radar_spin: float = min(90.0, self.radar_spin + self.radar_spin_speed)
            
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

                if (
                    tile in BUILD_TILES_GROUND
                    and position not in self.state.slots
                    and self.state.money >= 300
                ):  
                    self.state.money -= 300
                    self.state.slots.add(position)
                    TowerDrone(
                        self.state,
                        Vector2D(
                            position[0],
                            position[1],
                        )
                    )
                    pyxel.play(
                        self.SOUND_PLACE_CHANNEL, 
                        self.SOUND_PLACE_ID, 
                        resume=True,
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
            length: int = pyxel.width + pyxel.height
            for rotation in (0.0, 90.0):
                pyxel.line(
                    pyxel.mouse_x - length * pyxel.cos(self.radar_spin + rotation),
                    pyxel.mouse_y - length * pyxel.sin(self.radar_spin + rotation),
                    pyxel.mouse_x + length * pyxel.cos(self.radar_spin + rotation),
                    pyxel.mouse_y + length * pyxel.sin(self.radar_spin + rotation),
                    self.MOUSE_COLOR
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
