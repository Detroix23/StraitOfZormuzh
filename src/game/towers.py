"""
# Le détroit de Zormuzh.
src/game/towers.py
"""
from typing import TYPE_CHECKING

import pyxel

if TYPE_CHECKING:
    from game.app import App
from maths.vectors import Vector2D
from maths.floats import eq
from game.constants import TRANSPARENCY
from game.entity import Entity, EntityType
from game.effects import Explosion

class BaseTower(Entity):
    """
    # Classe de base, generique `BaseTower`.
    """
    TYPE: EntityType = EntityType.TOWER
    RELOAD: int 
    TEXTURE_ID: tuple[int, int]

    id: int
    parent_app: 'App'
    range: float
    position: Vector2D
    reload_time: int

    @staticmethod
    def spawn_projectile(
        parent_app: 'App', 
        position: Vector2D, 
        target: Entity
    ) -> Entity:
        """
        Methode statique usitée pour faire naitre le tir de la tour.
        """
        ...

    def __init__(
        self, 
        parent_app: 'App',
        position: Vector2D
    ) -> None:
        """
        Instancie une tour.

        **Automatiquement assigné un ID et enregistré dans le registre d'entité.**
        """
        self.id = parent_app.set_id(self)
        self.parent_app = parent_app
        self.position = position
        self.range = 60.0
        self.reload_time = 0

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
                self.parent_app,
                self.position.clone(),
                target,
            )
            self.reload_time = self.RELOAD
    
    def update(self) -> None:
        # Rechargement.
        self.reload_time = max(0, self.reload_time - 1)

        # Determiner cible.
        for target in self.parent_app.entities.get_registered():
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


class ShotDrone(Entity):
    """
    Tir 1. Tir de la tourelle lance-drone.
    """
    TYPE: EntityType = EntityType.SHOT
    DAMAGE: int = 15
    
    parent_app: 'App'
    id: int
    life: int
    speed: float
    target: Entity
    position: Vector2D
    rotation: float

    def __init__(
        self, 
        parent_app: 'App',
        position: Vector2D,
        target: Entity
    ) -> None:
        """
        Instancie le tir d'une tourelle lance-drone.
        
        **Automatiquement assigné un ID et enregistré dans le registre d'entité.**
        """
        self.parent_app = parent_app
        self.id = parent_app.set_id(self)
        self.life = 1
        self.speed = 3.0
        self.position = position
        self.target = target
        self.rotation = 0.0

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

    def update(self) -> None:
        # Boom.
        if (
            eq(self.position.x, self.target.get_position().x, 4.0)
            or eq(self.position.y, self.target.get_position().y, 4.0)
        ):
            self.life = 0
            self.target.increment_life(-self.DAMAGE)
            self.parent_app.set_id(Explosion(
                self.position.clone(),
                speed=2,
            ))
        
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
        
        self.position += inertia

    def draw(self) -> None:
        pyxel.blt(
            self.position.x - 4,
            self.position.y - 4,
            0,
            48,
            64,
            8,
            8,
            colkey=TRANSPARENCY,
            rotate=-self.rotation - 90.0,
        )


class TowerDrone(BaseTower):
    """
    # Tour 1. Tourelle lance-drone.
    """
    RELOAD: int = 20
    TEXTURE_ID: tuple[int, int] = (56, 64)

    @staticmethod
    def spawn_projectile(
        parent_app: 'App', 
        position: Vector2D, 
        target: Entity
    ) -> ShotDrone:
        return ShotDrone(parent_app, position, target)

    def __init__(
        self, 
        parent_app: 'App', 
        position: Vector2D
    ) -> None:
        super().__init__(parent_app, position)
