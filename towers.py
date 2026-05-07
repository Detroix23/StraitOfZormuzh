# Built-in imports
import enum
from typing import TYPE_CHECKING, Callable 

# External imports
import pyxel

# Internal imports
if TYPE_CHECKING:
    from main import App
from entity import Entity, EntityType, IdAssigner
from vector import Vector2D, eq
from constants import TRANSPARENCY

class Tower(enum.Enum):
    DRONE = 0

class ShotDrone(Entity):
    """
    Tir 1. Tir de la tourelle lance-drone.
    """
    TYPE: EntityType = EntityType.SHOT
    DAMAGE: int = 15
    id: int
    life: int
    speed: float
    target: Entity
    position: Vector2D
    rotation: float

    def __init__(
        self, 
        position: Vector2D,
        target: Entity
    ) -> None:
        self.id = IdAssigner.get_for(self)
        self.life = 1
        self.speed = 3.0
        self.position = position
        self.target = target
        self.rotation = 0.0

    def get_id(self) -> int:
        return self.id
    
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

class BaseTower (Entity):

    """
        Generic tower type.
    """
    TYPE: EntityType = EntityType.TOWER
    RELOAD: int 
    TEXTURE_ID: tuple[int, int]
    #PROJECTILE_FACTORY: Callable[[Vector2D, Entity], Entity]

    id: int
    parent_app: 'App'
    range: float
    position: Vector2D
    reload_time: int

    @staticmethod
    def spawn_projectile(position: Vector2D, target: Entity) -> Entity:
        ...

    def __init__(
        self, 
        parent_app: 'App',
        position: Vector2D
    ) -> None:
        self.id = IdAssigner.get_for(self)
        self.parent_app = parent_app
        self.position = position
        self.range = 60.0
        self.reload_time = 0

    def get_id(self) -> int:
        return self.id
    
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
            self.parent_app.entity_add((self.spawn_projectile)(
                self.position.clone(),
                target,
            ))
            self.reload_time = self.RELOAD

    

    def update(self) -> None:
        # Rechargement.
        self.reload_time = max(0, self.reload_time - 1)

        # Determiner cible.
        for target in self.parent_app.entities:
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
    Tour 1. Tourelle lance-drone.
    """
    RELOAD: int = 20
    TEXTURE_ID: tuple[int, int] = (56,64)



    @staticmethod
    def spawn_projectile(position, target):
        return ShotDrone(position, target)

    def __init__(
        self, 
        parent_app: 'App', 
        position: Vector2D
    ) -> None:
        super().__init__(parent_app, position)
