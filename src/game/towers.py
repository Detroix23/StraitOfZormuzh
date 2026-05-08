"""
# Le détroit de Zormuzh.
src/game/towers.py
"""
from typing import Final

import pyxel

from maths.vectors import Vector2D
from game.constants import TRANSPARENCY
from game.entity import Entity, EntityType
from game.states import GameState
from game.shots import ShotDrone

class BaseTower(Entity):
    """
    # Classe de base, générique `BaseTower`.
    """
    TYPE: Final[EntityType] = EntityType.TOWER
    RELOAD: int 
    TEXTURE_ID: tuple[int, int]

    id: int
    state: GameState
    range: float
    position: Vector2D
    reload_time: int

    @staticmethod
    def spawn_projectile(
        state: GameState, 
        position: Vector2D, 
        target: Entity
    ) -> Entity:
        """
        Méthode statique usitée pour faire naître le tir de la tour.
        """
        ...

    def __init__(
        self, 
        state: GameState,
        position: Vector2D
    ) -> None:
        """
        Instancie une tour.

        **Automatiquement assigné un ID et enregistré dans le registre d'entité.**
        """
        self.id = state.set_id(self)
        self.state = state
        self.position = position
        self.range = 60.0
        self.reload_time = 0

    def __str__(self) -> str:
        return f"{self.__class__.__name__}: id={self.id}, \
pos={self.position.x:.1f};{self.position.y:.1f}, reload={self.reload_time}"

    def get_id(self) -> int:
        return self.id
    
    def set_id(self, id: int) -> None:
        self.id = id

    def get_position(self) -> Vector2D:
        return self.position

    def get_life(self) -> int:
        return 1

    def increment_life(self, increment: int) -> None:
        return

    def get_type(self) -> EntityType:
        return self.TYPE

    def shoot(self, target: Entity) -> None:        
        if self.reload_time == 0:
            (self.spawn_projectile)(
                self.state,
                self.position.clone(),
                target,
            )
            self.reload_time = self.RELOAD
    
    def update(self) -> None:
        # Rechargement.
        self.reload_time = max(0, self.reload_time - 1)

        # Determiner cible.
        for target in self.state.list_entities():
            if target.get_type() == EntityType.ENEMY:
                distance: float = (
                    target.get_position() 
                    - self.position
                ).length2()

                if distance < self.range * self.range: 
                    self.shoot(target)

    def draw(self) -> None:
        pyxel.blt(
            self.position.x - 4,
            self.position.y - 4,
            0,
            self.TEXTURE_ID[0],
            self.TEXTURE_ID[1],
            8,
            8,
            colkey=TRANSPARENCY,
        )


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
