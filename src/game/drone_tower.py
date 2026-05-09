"""
# Le détroit de Zormuzh.
src/game/drone_tower.py
"""
from typing import final

import pyxel

from maths.vectors import Vector2D
from game.entity import Entity
from game.states import GameState
from game.base_towers import BaseTower
from game.base_shots import BaseShot
from game.explosions import Explosion


@final
class ShotDrone(BaseShot):
    """
    Tir 1. Tir de la tourelle lance-drone.
    """
    DAMAGE: int = 15

    SPRITE_IMAGE: int = 0
    SPRITE_POSITION: tuple[int, int] = (48, 64)
    SPRITE_SIZE: tuple[int, int] = (8, 8)
    SPRITE_ROTATION: float = -90.0

    def __init__(
        self, 
        state: GameState,
        position: Vector2D,
        target: Entity
    ) -> None:
        """
        Instancie le tir d'une tourelle lance-drone.
        
        **Automatiquement assigné un ID et enregistré dans le registre d'entité.**
        """
        super().__init__(
            state,
            position.clone(),
            target,
            proximity=4.0,
            speed=3.0,
            drag=3.0,
        )

    def on_hit(self) -> None:
        self.life = 0
        self.target.increment_life(-self.DAMAGE)
        Explosion(
            self.state,
            self.position.clone(),
            speed=2,
        )
        return 

    def update(self) -> None:
        # Boom.
        if self.has_hit():
            self.on_hit()
        
        # Mouvement.
        inertia: Vector2D = (
            self.target.get_position() 
            - self.position    
        )
        inertia /= inertia.length()
        self.rotation = pyxel.atan2(
            inertia.x,
            inertia.y
        ) 

        inertia *= self.speed
        self.inertia += inertia

        self.position += self.inertia
        self.inertia /= self.drag


@final
class TowerDrone(BaseTower):
    """
    # Tour 1. Tourelle lance-drone.
    """
    RELOAD: int = 20
    TEXTURE_ID: tuple[int, int] = (56, 64)

    @staticmethod
    def spawn_projectile(
        state: GameState, 
        position: Vector2D, 
        target: Entity
    ) -> ShotDrone:
        return ShotDrone(state, position, target)

    def __init__(
        self, 
        state: GameState, 
        position: Vector2D
    ) -> None:
        super().__init__(state, position)
