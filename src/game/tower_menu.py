import pyxel

from game.drone_tower import TowerDrone
from game.states import GameState, GameplayState
from game.constants import SOUND_PLACE_CHANNEL, SOUND_PLACE_ID, WINDOW_HEIGHT, WINDOW_WIDTH
from maths.vectors import Vector2D
from game.interfaces import Button




class TowerPopUp ():
    def __init__ (self, title: str, x: int, y: int, width: int, height: int) -> None:
        self.title: str = title
        self.x: int = x
        self.y: int = y
        self.width: int = width
        self.height: int = height
        self.visible: bool = False
        self.focused: bool = False
        self.close_btn = Button (
            self.x,
            self.y,
            28,
            10,
            "Close"
        )

    def draw (self) -> None:
        START_X: int = WINDOW_WIDTH // 2 - self.width // 2
        START_Y: int = WINDOW_HEIGHT // 2 - self.height // 2 - 10

        self.close_btn.x = START_X + 5
        self.close_btn.y = START_Y + self.height - self.close_btn.height -5


        # Main popup window
        pyxel.rect(
            x=START_X,
            y=START_Y,
            w=self.width,
            h=self.height,
            col=pyxel.COLOR_BLACK
        )
        pyxel.rectb(
            x=START_X,
            y=START_Y,
            w=self.width,
            h=self.height,
            col=pyxel.COLOR_GREEN
        )
        pyxel.rectb(
            x=START_X+2,
            y=START_Y+2,
            w=self.width-4.0,
            h=self.height-4.0,
            col=pyxel.COLOR_GREEN
        )

        pyxel.text(
            START_X+5,
            START_Y+5,
            self.title,
            pyxel.COLOR_GREEN
        )

        self.close_btn.draw()

    def update (self, state: GameState)-> None:
        if state.show_tower_menu is not None:
            self.visible = True

        if self.close_btn.is_clicked() or state.gameplay_state == GameplayState.WAVE:
            state.show_tower_menu = None
            self.visible = False

"""def hook (state: GameState, position: Vector2D) -> None: # to be renamed 
    state.money -= 300
    pyxel.play(
        SOUND_PLACE_CHANNEL, 
        SOUND_PLACE_ID, 
        resume=True,
    ) 
    state.slots.add((int(position.x), int(position.y)))
    TowerDrone(
        state,
        Vector2D(
            position.x,
            position.y,
        )
    )"""
