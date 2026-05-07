"""
# Le détroit de Zormuzh.
src/game/entity.py
"""


import enum
import abc

from maths.vectors import Vector2D


class EntityType(enum.Enum):
    TOWER = 0
    ENEMY = 1
    SHOT = 2

class Entity(abc.ABC):
    @abc.abstractmethod
    def get_id(self) -> int: ...

    @abc.abstractmethod
    def get_type(self) -> EntityType: ...

    @abc.abstractmethod
    def get_life(self) -> int: ...

    @abc.abstractmethod
    def increment_life(self, increment: int) -> None: ...

    @abc.abstractmethod 
    def get_position(self) -> 'Vector2D': ...

    @abc.abstractmethod
    def update(self) -> None: ...

    @abc.abstractmethod
    def draw(self) -> None: ...



class IdAssigner:
    ids: dict[int, Entity] = dict()

    @classmethod
    def get_for(cls, receiver: Entity) -> int:
        current: int = 0
        while current in cls.ids.keys():
            current += 1
        assert current not in cls.ids.keys()
        cls.ids[current] = receiver
        return current

    @classmethod
    def delete(cls, entity: Entity) -> Entity:
        return cls.ids.pop(entity.get_id())
