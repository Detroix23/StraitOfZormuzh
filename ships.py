from entity import Entity
from entity import EntityType
import enum
from maths import Vector2D
from entity import IdAssigner
from constants import *
import pyxel
from maths import eq


class CargoShip(Entity):
    """
    Ennemi 1. Porte-container.
    """
    TYPE: EntityType = EntityType.ENEMY
    BASE_LIFE: int = 100
    id: int
    parent_app: 'App'
    life: int
    position: Vector2D
    rotation: float
    speed: float
    index_node: int

    def __init__(self, parent_app: 'App') -> None:
        self.id = IdAssigner.get_for(self)
        self.parent_app = parent_app
        self.life = self.BASE_LIFE
        self.position = START_POSITION
        self.rotation = 0.0
        self.index_node = 0
        self.speed = 1.0

    def get_id(self) -> int:
        return self.id

    def get_type(self) -> EntityType:
        return self.TYPE

    def get_life(self) -> int:
        return self.life

    def increment_life(self, increment: int) -> None:
        self.life += increment

    def get_position(self) -> Vector2D:
        return self.position

    def update(self) -> None:
        if self.index_node >= len(PATH) - 1:
            self.life = 0
            self.parent_app.life -= 1
        else:
            inertia: Vector2D = PATH[self.index_node + 1] - self.position
            inertia /= inertia.length() 
            self.rotation = pyxel.atan2(
                inertia.x,
                inertia.y
            )
            inertia *= self.speed

            self.position += inertia
            if (
                eq(self.position.x, PATH[self.index_node+1].x, 5.0)
                and eq(self.position.y, PATH[self.index_node+1].y, 5.0)
            ):
                self.index_node += 1
                    


    def draw(self) -> None:
        pyxel.blt(
            self.position.x - 8.0,
            self.position.y - 8.0,
            0,
            32,
            16,
            16,
            16,
            colkey=TRANSPARENCY,
            rotate=-self.rotation - 180.0,
        )
        bar_size = 8
        bar_y_offset = 6
        pyxel.rect(
            self.position.x - bar_size // 2,
            self.position.y + bar_y_offset,
            bar_size,
            1,
            pyxel.COLOR_PINK,
        )
        pyxel.rect(
            self.position.x - 4,
            self.position.y + bar_y_offset,
            self.life / self.BASE_LIFE * bar_size,
            1,
            pyxel.COLOR_LIME,
        )


class OilShip(Entity):
    """
    Ennemi 2. Pétrolier.
    """
    TYPE: EntityType = EntityType.ENEMY
    BASE_LIFE: int = 150
    id: int
    parent_app: 'App'
    life: int
    position: Vector2D
    rotation: float
    speed: float
    index_node: int

    def __init__(self, parent_app: 'App') -> None:
        self.id = IdAssigner.get_for(self)
        self.parent_app = parent_app
        self.life = self.BASE_LIFE
        self.position = START_POSITION
        self.rotation = 0.0
        self.index_node = 0
        self.speed = 1.0

    def get_id(self) -> int:
        return self.id

    def get_type(self) -> EntityType:
        return self.TYPE

    def get_life(self) -> int:
        return self.life

    def increment_life(self, increment: int) -> None:
        self.life += increment

    def get_position(self) -> Vector2D:
        return self.position

    def update(self) -> None:
        if self.index_node >= len(PATH) - 1:
            self.life = 0
            self.parent_app.life -= 1
        else:
            inertia: Vector2D = PATH[self.index_node + 1] - self.position
            inertia /= inertia.length() 
            self.rotation = pyxel.atan2(
                inertia.x,
                inertia.y
            )
            inertia *= self.speed

            self.position += inertia
            if (
                eq(self.position.x, PATH[self.index_node+1].x, 5.0)
                and eq(self.position.y, PATH[self.index_node+1].y, 5.0)
            ):
                self.index_node += 1
                    


    def draw(self) -> None:
        pyxel.blt(
            self.position.x - 8.0,
            self.position.y - 8.0,
            0,
            16,
            16,
            16,
            16,
            colkey=TRANSPARENCY,
            rotate=-self.rotation - 180.0,
        )
        bar_size = 8
        bar_y_offset = 6
        pyxel.rect(
            self.position.x - bar_size // 2,
            self.position.y + bar_y_offset,
            bar_size,
            1,
            pyxel.COLOR_PINK,
        )
        pyxel.rect(
            self.position.x - 4,
            self.position.y + bar_y_offset,
            self.life / self.BASE_LIFE * bar_size,
            1,
            pyxel.COLOR_LIME,
        )

class WarShip(Entity):
    """
    Ennemi 3. Bateau de Guerre.
    """
    TYPE: EntityType = EntityType.ENEMY
    BASE_LIFE: int = 250
    id: int
    parent_app: 'App'
    life: int
    position: Vector2D
    rotation: float
    speed: float
    index_node: int

    def __init__(self, parent_app: 'App') -> None:
        self.id = IdAssigner.get_for(self)
        self.parent_app = parent_app
        self.life = self.BASE_LIFE
        self.position = START_POSITION
        self.rotation = 0.0
        self.index_node = 0
        self.speed = 1.0

    def get_id(self) -> int:
        return self.id

    def get_type(self) -> EntityType:
        return self.TYPE

    def get_life(self) -> int:
        return self.life

    def increment_life(self, increment: int) -> None:
        self.life += increment

    def get_position(self) -> Vector2D:
        return self.position

    def update(self) -> None:
        if self.index_node >= len(PATH) - 1:
            self.life = 0
            self.parent_app.life -= 1
        else:
            inertia: Vector2D = PATH[self.index_node + 1] - self.position
            inertia /= inertia.length() 
            self.rotation = pyxel.atan2(
                inertia.x,
                inertia.y
            )
            inertia *= self.speed

            self.position += inertia
            if (
                eq(self.position.x, PATH[self.index_node+1].x, 5.0)
                and eq(self.position.y, PATH[self.index_node+1].y, 5.0)
            ):
                self.index_node += 1
                    


    def draw(self) -> None:
        pyxel.blt(
            self.position.x - 8.0,
            self.position.y - 8.0,
            0,
            48,
            16,
            16,
            16,
            colkey=TRANSPARENCY,
            rotate=-self.rotation - 180.0,
        )
        bar_size = 8
        bar_y_offset = 6
        pyxel.rect(
            self.position.x - bar_size // 2,
            self.position.y + bar_y_offset,
            bar_size,
            1,
            pyxel.COLOR_PINK,
        )
        pyxel.rect(
            self.position.x - 4,
            self.position.y + bar_y_offset,
            self.life / self.BASE_LIFE * bar_size,
            1,
            pyxel.COLOR_LIME,
        )
