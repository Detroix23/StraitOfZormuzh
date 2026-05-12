"""
# Le détroit de Zormuzh.
src/game/menu.py
"""
import enum

import pyxel

from game.constants import TRANSPARENCY
from game.scene import SceneObject
from game.states import GameState, GameplayState
from game.inputs import mouse_clicked


class IntroductionState(enum.Enum):
    """
    # États de l'`Introduction`.
    """
    FADE_IN = 0
    WAITING = 1
    FADE_OUT = 2


class Introduction(SceneObject):
    """
    # `Introduction` au démarrage.
    """
    SPRITE_TITLE_IMAGE: int = 1 
    SPRITE_TITLE_POSITION: tuple[int, int] = (48, 0)
    SPRITE_TITLE_SIZE: tuple[int, int] = (96, 48)
    BACKGROUND: int = pyxel.COLOR_NAVY
    TITLE_FADE_IN_LENGTH: int = 67
    TITLE_FADE_OUT_LENGTH: int = 34
    WAITING_LOOP_LENGTH: int = 30

    state: GameState
    animation_state: IntroductionState
    dither: float
    scale: float
    fade_in_frames: int
    wave_frames: int
    fade_out_frames: int


    def __init__(self, state: GameState) -> None:
        """
        Instancie `Introduction` et autorise le démarrage du `FADE_IN`.
        """
        self.state = state
        self.animation_state = IntroductionState.FADE_IN
        self.dither = 1.0
        self.scale = 1.0
        self.fade_in_frames = 0
        self.wave_frames = -1
        self.fade_out_frames = -1
        return

    def wave_increment(self, frames: float) -> float:
        """
        Valeur à virgule flottante pour un effet de vague.
        """
        return (0.005 * abs(
            self.WAITING_LOOP_LENGTH 
            - (frames + self.WAITING_LOOP_LENGTH) % (2 * self.WAITING_LOOP_LENGTH)
        ))

    def menu_end(self) -> GameplayState:
        """
        Actions quand le menu atteint sa fin.
        """
        self.state.start_pause()
        return GameplayState.PAUSE

    def update(self) -> None:
        self.dither = 1.0
        self.scale = 1.0

        if self.animation_state == IntroductionState.FADE_IN:
            self.dither = pyxel.clamp(self.fade_in_frames / self.TITLE_FADE_IN_LENGTH, 0.0, 1.0)
            self.scale = (self.fade_in_frames / self.TITLE_FADE_IN_LENGTH)
            
            if self.fade_in_frames > self.TITLE_FADE_IN_LENGTH:
                self.animation_state = IntroductionState.WAITING
                self.wave_frames = 0


        elif self.animation_state == IntroductionState.WAITING:
            self.scale += self.wave_increment(self.wave_frames)
            
            if mouse_clicked():
                self.animation_state = IntroductionState.FADE_OUT
                self.menu_end()
                self.fade_out_frames = 0

        else:
            self.scale += self.wave_increment(self.wave_frames)
            self.dither = pyxel.clamp(1.0 - self.fade_out_frames / self.TITLE_FADE_OUT_LENGTH, 0.0, 1.0)


        if self.fade_in_frames != -1:
            self.fade_in_frames +=1
        if self.wave_frames != -1:
            self.wave_frames += 1
        if self.fade_out_frames != -1:
            self.fade_out_frames += 1

        return 
    
    def draw(self) -> None:
        pyxel.dither(self.dither)
        
        pyxel.rect(
            0.0,
            0.0,
            pyxel.width,
            pyxel.height,
            self.BACKGROUND,
        )
        pyxel.rectb(
            0.0,
            0.0,
            pyxel.width,
            pyxel.height,
            pyxel.COLOR_YELLOW,
        )

        pyxel.blt(
            pyxel.width / 2 - self.SPRITE_TITLE_SIZE[0] / 2,
            pyxel.height / 2 - self.SPRITE_TITLE_SIZE[1] / 2,
            self.SPRITE_TITLE_IMAGE,
            self.SPRITE_TITLE_POSITION[0],
            self.SPRITE_TITLE_POSITION[1],
            self.SPRITE_TITLE_SIZE[0],
            self.SPRITE_TITLE_SIZE[1],
            colkey=TRANSPARENCY,
            scale=self.scale,
        )

        if self.animation_state == IntroductionState.WAITING:
            start_text = "Press mouse to start."
            pyxel.text(
                pyxel.width / 2 - len(start_text) / 2 * 4,
                128.0,
                start_text,
                pyxel.COLOR_YELLOW,
            )

        pyxel.dither(1.0)
        return
