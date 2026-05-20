"""
# Le détroit de Zormuzh.
src/game/interfaces.py
"""
import random

import pyxel

from game.constants import TRANSPARENCY
from game.scene import SceneObject
from game.states import GameState, GameplayState


class Text:
    """
    # `Text` à effet.
    """
    string: str
    color: int
    speed: int
    animation_frame: int
    glitch_position: int
    glitch_character: str

    def __init__(
        self, 
        string: str, 
        color: int,
        speed: int
    ) -> None:
        self.string = string
        self.color = color
        self.speed = speed
        self.animation_frame = 0
        self.glitch_position = 0
        self.glitch_character = ""
    
    def update_with(self, string: str) -> None:
        """
        Change `string` et execute `update`.
        """
        self.string = string
        self.update()

    def update(self) -> None:
        self.animation_frame = (pyxel.frame_count // self.speed) % max(1, len(self.string))
        if pyxel.frame_count % self.speed == 0 and len(self.string) > 0:
            rand: int = random.randint(0, len(self.string) + self.animation_frame)
            self.glitch_position = (rand 
                if rand < len(self.string)
                else -1
            )
            self.glitch_character = hack_character()
        
        return

    def draw_with(self, x: float, y: float) -> None:
        string: str = self.string
        if len(self.string) > 0 and self.glitch_position != -1:
            string = f"{self.string[:self.glitch_position]}\
{self.glitch_character}{self.string[self.glitch_position + 1:]}"
        
        pyxel.text(
            x,
            y,
            string,
            self.color,
        )

        return

class InformationPad(SceneObject):
    """
    # Rectangle de text `InformationPad`.
    Situé en bas de l'écran.
    """
    SPRITE_SWEEP_POSITION: tuple[int, int] = (48, 96)
    SPRITE_SWEEP_SIZE: tuple[int, int] = (8, 8)
    SPRITE_SWEEP_IMAGE: int = 0
    SWEEP_SPEED: int = 4

    state: GameState
    texts_game_over: list[str]
    texts_columns: list[list[Text]]
    swoop_x: float

    def __init__(self, state: GameState) -> None:
        self.state = state
        self.texts_game_over = [
            "Game over...",
            "Ils ont pu s'échapper!",
            "Vous serez execute...",
        ]
        self.texts_columns = [
            [
                Text("Lifes:0", pyxel.COLOR_GREEN, 1),
                Text("Wave:0", pyxel.COLOR_GREEN, 1),
                Text("Pause:0", pyxel.COLOR_GREEN, 1),
            ], [
                Text("Dinars:0", pyxel.COLOR_GREEN, 1),
            ]]
        

    def update(self) -> None:
        """
        Mets-à-jour le texte et les animations.
        """
        if not self.state.is_game_over():
            self.texts_columns[0][0].update_with(f"Lifes:{self.state.life}")
            self.texts_columns[0][1].update_with(f"Wave:{self.state.wave}")
            self.texts_columns[1][0].update_with(f"Dinars:{self.state.money}")


            if self.state.gameplay_state == GameplayState.PAUSE:
                self.texts_columns[0][2].update_with(f"Pause:{self.state.pause_time}")
            else:
                self.texts_columns[0][2].update_with("")

            self.swoop_x = (pyxel.frame_count * self.SWEEP_SPEED) % pyxel.width

    def draw(self) -> None:
        """
        Affiche le text et le *tac-pad*, en fonction de l'état de jeu.
        """
        if self.state.gameplay_state == GameplayState.GAME_OVER:
            for line, text in enumerate(self.texts_game_over):
                pyxel.text(
                    25,
                    1 + line * 8,
                    text,
                    pyxel.COLOR_GRAY,
                )
                pyxel.text(
                    26,
                    1 + line * 8,
                    text,
                    pyxel.COLOR_WHITE,
                )
        else:
            for y in range(4):
                pyxel.blt(
                    self.swoop_x,
                    128 + self.SPRITE_SWEEP_SIZE[1] * y + (pyxel.frame_count // 4) % 2,
                    self.SPRITE_SWEEP_IMAGE,
                    self.SPRITE_SWEEP_POSITION[0],
                    self.SPRITE_SWEEP_POSITION[1],
                    self.SPRITE_SWEEP_SIZE[0],
                    self.SPRITE_SWEEP_SIZE[1],
                    colkey=TRANSPARENCY
                )

            for column, texts in enumerate(self.texts_columns):
                for line, text in enumerate(texts):
                    text.draw_with(
                        4 + column * 40,
                        133 + line * 8,
                    )
        
            

def hack_character() -> str:
    """
    Renvoie un caractère aléatoire dans un plage fixée.
    """
    return chr(random.randint(35, 127))    


class Button:
    def __init__(self, x: int, y: int, width: int, height: int, label: str, enabled: bool) -> None:
        self.x: int = x
        self.y: int = y 
        self.width: int = width
        self.height: int = height
        self.label: str = label
        self.enabled: bool = enabled
    
    def is_hovered(self) -> bool:
        return (
            self.x <= pyxel.mouse_x <= self.x + self.width
            and self.y <= pyxel.mouse_y <= self.y + self.height
        )
    
    def is_clicked(self) -> bool:
        if self.enabled:
            return self.is_hovered() and pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT)
        else:
            return False
    
    def draw(self) -> None:
        
        col = pyxel.COLOR_GREEN
        if self.is_hovered() and self.enabled:
            col = pyxel.COLOR_LIGHT_BLUE
        elif not self.enabled:
            col = pyxel.COLOR_ORANGE
         

        pyxel.rectb(self.x, self.y, self.width, self.height, col)
        pyxel.text(self.x + 4, self.y + 2, self.label, col)



