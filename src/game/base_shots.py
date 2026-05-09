"""
# Le détroit de Zormuzh.
src/game/shots.py
"""
from typing import Final

import pyxel

from maths.vectors import Vector2D
from game.constants import TRANSPARENCY
from game.states import GameState
from game.entity import Entity, EntityType
from game.base_towers import TowerType


class BaseShot(Entity):
    """
    # Classe père `BaseShot`, fils d'`Entity`.
    """
    TYPE: Final[EntityType] = EntityType.SHOT
    TOWER: TowerType
    DAMAGE: int

    SPRITE_IMAGE: int = 0
    SPRITE_POSITION: tuple[int, int]
    SPRITE_SIZE: tuple[int, int]
    SPRITE_ROTATION: float

    state: GameState
    id: int
    life: int
    speed: float
    target: Entity
    proximity: float
    position: Vector2D
    inertia: Vector2D
    drag: float
    rotation: float

    def __init__(
        self, 
        state: GameState,
        position: Vector2D,
        target: Entity,
        proximity: float,
        speed: float,
        drag: float,
    ) -> None:
        """
        Instancie un tir.
        
        **Automatiquement assigné un ID et enregistré dans le registre d'entité.**
        """
        self.state = state
        self.id = state.entities.get_id_for(self)
        self.life = 1
        self.position = position
        self.inertia = Vector2D(0.0, 0.0)
        self.proximity = proximity
        self.target = target
        self.rotation = 0.0
        self.speed = speed
        self.drag = drag
    
    def get_id(self) -> int:
        return self.id
    
    def set_id(self, id: int) -> None:
        self.id = id

    def get_life(self) -> int:
        return self.life

    def increment_life(self, increment: int) -> None:
        self.life += increment

    def get_position(self) -> Vector2D:
        return self.position

    def get_type(self) -> EntityType:
        return self.TYPE

    def has_hit(self) -> bool:
        """
        Renvoie `True` si le tir a fait mouche.
        """
        difference: Vector2D = self.target.get_position() - self.position
        return difference.length2() < self.proximity * self.proximity

    def on_hit(self) -> None:
        """
        Actions réalisées lors de la mise-à-jour quand le tir touche.
        """
        self.life = 0
        self.target.increment_life(-self.DAMAGE)

    def update(self) -> None:
        raise NotImplementedError(f"(X) shots.BaseShot.update() Base method not implemented.")
    
    def draw(self) -> None:
        pyxel.blt(
            self.position.x - 4,
            self.position.y - 4,
            self.SPRITE_IMAGE,
            self.SPRITE_POSITION[0],
            self.SPRITE_POSITION[1],
            self.SPRITE_SIZE[0],
            self.SPRITE_SIZE[1],
            colkey=TRANSPARENCY,
            rotate=-self.rotation + self.SPRITE_ROTATION,
        )