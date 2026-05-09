"""
# Le détroit de Zormuzh.
src/game/towers.py
"""
import enum
from typing import Final

import pyxel

from maths.vectors import Vector2D
from game.constants import TRANSPARENCY
from game.entity import Entity, EntityType
from game.states import GameState


class TowerType(enum.Enum):
    """
    # Choix parmi les `Tower`s disponibles.
    """
    DRONE = 0


class BaseTower(Entity):
    """
    # Classe de base, générique `BaseTower`.
    """
    TYPE: Final[EntityType] = EntityType.TOWER
    TOWER: TowerType
    RELOAD: int 
    TEXTURE_ID: tuple[int, int]

    id: int
    state: GameState
    life: int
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
        raise NotImplementedError(f"(X) towers.BaseTower.spawn_projectile() Base method not implemented.")

    def __init__(
        self, 
        state: GameState,
        position: Vector2D
    ) -> None:
        """
        Instancie une tour.

        **Automatiquement assigné un ID et enregistré dans le registre d'entité.**
        """
        self.id = state.entities.get_id_for(self)
        self.life = 1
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
        return self.life

    def increment_life(self, increment: int) -> None:
        self.life += increment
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
            if target.is_enemy():
                distance: float = (
                    target.get_position() 
                    - self.position
                ).length2()

                if distance < self.range * self.range: 
                    self.shoot(target)
                    break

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
