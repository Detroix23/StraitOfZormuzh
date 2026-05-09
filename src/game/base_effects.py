"""
# Le détroit de Zormuzh.
src/game/effects.py
"""
from typing import Final

import pyxel

from maths.vectors import Vector2D
from game.constants import TRANSPARENCY
from game.states import GameState
from game.entity import EntityType, Entity


class Effect(Entity):
    """
    # `Effet` temporaire animé ou statique.
    """
    TYPE: Final[EntityType] = EntityType.EFFECT
    SPRITE_IMAGE: int
    SPRITE_POSITION: tuple[int, int]
    SPRITE_SIZE: tuple[int, int]
    ANIMATION_LENGTH: int

    id: int
    state: GameState
    position: Vector2D
    animation_frame: int
    speed: int
    scale: float
    rotation: float
    base_life: int
    life: int

    def __init__(
        self,
        state: GameState,
        position: Vector2D,
        speed: int = 1,
        scale: float = 1.0,
        rotation: float = 0.0,
        life: int | None = None,
    ) -> None:
        self.state = state
        self.id = self.state.effects.get_id_for(self)
        self.position = position
        self.animation_frame = 0
        self.speed = speed
        self.scale = scale
        self.rotation = rotation
        self.base_life = (life 
            if life is not None 
            else self.ANIMATION_LENGTH * self.speed
        )
        self.life = self.base_life 

    def get_type(self) -> EntityType:
        return self.TYPE

    def get_id(self) -> int:
        """
        Get identifier, unique amongst all `Effect`.
        """
        return self.id

    def set_id(self, id: int) -> None:
        self.id = id
        return

    def get_position(self) -> Vector2D:
        """
        Retrieve the effect position on the game map.
        """
        return self.position

    def get_animation_frame(self) -> int:
        """
        Retrieve the effect current animation frame.
        """
        return self.animation_frame

    def get_animation_length(self) -> int:
        """
        Retrieve the effect animation frame duration.
        """
        return self.ANIMATION_LENGTH

    def get_life(self) -> int:
        """
        Retrieve remaining game frames to live.
        """
        return self.life

    def increment_life(self, increment: int) -> None:
        self.life += increment
        return

    def draw(self) -> None:
        pyxel.blt(
            self.position.x - self.SPRITE_SIZE[0] // 2,
            self.position.y - self.SPRITE_SIZE[1] // 2,
            self.SPRITE_IMAGE,
            self.SPRITE_POSITION[0] + self.animation_frame // self.speed * self.SPRITE_SIZE[0],
            self.SPRITE_POSITION[1],
            self.SPRITE_SIZE[0],
            self.SPRITE_SIZE[1],
            colkey=TRANSPARENCY,
            scale=self.scale,
            rotate=self.rotation,
        )
        return 