"""
# Le détroit de Zormuzh.
src/game/shots.py
"""
import pyxel

from maths.vectors import Vector2D
from maths.floats import eq
from game.constants import TRANSPARENCY
from game.entity import Entity, EntityType
from game.states import GameState
from game.explosions import Explosion



class ShotDrone(Entity):
    """
    Tir 1. Tir de la tourelle lance-drone.
    """
    TYPE: EntityType = EntityType.SHOT
    DAMAGE: int = 15
    
    state: GameState
    id: int
    life: int
    speed: float
    target: Entity
    position: Vector2D
    rotation: float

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
        self.state = state
        self.id = state.set_id(self)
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
            self.state.set_id(Explosion(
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