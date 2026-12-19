"""
# Le détroit de Zormuzh.
src/game/inputs.py
"""
import pyxel

from game.constants import BUILD_TILES_GROUND, MOUSE_COLOR,RADAR_SPIN_SPEED,SOUND_PLACE_CHANNEL,SOUND_PLACE_ID,SOUND_RADAR_SPIN_CHANNEL,SOUND_RADAR_SPIN_ID
from game.states import GameState, GameplayState


class Mouse:
    """
    Gère la souris, clicks et affichage.
    """


    state: GameState
    click_time: int
    radar_spin: float

    def __init__(self, state: GameState) -> None:
        self.state = state
        self.click_time = 0
        self.radar_spin = 0.0

    def update(self) -> None:
        if self.state.is_game_over():
            pass

        else:
            # Effects.
            if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT):
                self.click_time = 10
                pyxel.play(
                    SOUND_PLACE_CHANNEL, 
                    SOUND_PLACE_ID, 
                    sec=0.1,
                    resume=True,
                )

            if self.click_time > 0:
                self.click_time -= 1

            if pyxel.btnp(pyxel.MOUSE_BUTTON_RIGHT):
                self.radar_spin = (self.radar_spin + RADAR_SPIN_SPEED) % 90.0
                pyxel.play(
                    SOUND_RADAR_SPIN_CHANNEL, 
                    SOUND_RADAR_SPIN_ID, 
                    resume=True,
                )
            elif self.radar_spin % 90.0 != 0.0:
                self.radar_spin: float = min(90.0, self.radar_spin + RADAR_SPIN_SPEED)
            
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
                    and self.state.gameplay_state == GameplayState.PAUSE
                    and self.state.show_tower_menu == None
                ):  
                    self.state.show_tower_menu = position

  
    
    def draw(self) -> None:
        if self.state.is_game_over() or self.state.is_introduction():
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
                    MOUSE_COLOR
                )

            if self.click_time > 0:
                pyxel.rectb(
                    pyxel.mouse_x - self.click_time,
                    pyxel.mouse_y - self.click_time,
                    2 * self.click_time,
                    2 * self.click_time,
                    MOUSE_COLOR,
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
