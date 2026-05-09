"""
# Le détroit de Zormuzh.
src/game/entity.py
"""
import enum
import abc

from maths.vectors import Vector2D
from game.scene import SceneObject


class EntityType(enum.Enum):
    """
    # Distingue les `EntityType`.
    Permet de distinguer les fils de `Entity`.
    """
    EFFECT = 0
    TOWER = 1
    ENEMY = 2 
    SHOT = 3 


class Entity(SceneObject, abc.ABC):
    """
    # Classe de base `Entity`.
    
    Doit être le père de toute entité: tour, ennemi, tir:
    ```python
    class TowerDrone(Entity): ...
    ```

    Ne doit pas être initialisée:
    ```python
    super().__init__()
    ```  
    """
    def __str__(self) -> str:
        return f"{self.__class__.__name__}: id={self.get_id()}, \
pos={self.get_position().x:.1f};{self.get_position().y:.1f}, life={self.get_life()}"

    @abc.abstractmethod
    def get_id(self) -> int: ...

    @abc.abstractmethod
    def set_id(self, id: int) -> None: ...

    @abc.abstractmethod
    def get_type(self) -> EntityType: ...

    @abc.abstractmethod
    def get_life(self) -> int: ...

    @abc.abstractmethod
    def increment_life(self, increment: int) -> None: ...

    @abc.abstractmethod 
    def get_position(self) -> 'Vector2D': ...

    def is_effect(self) -> bool:
        return self.get_type() == EntityType.EFFECT

    def is_tower(self) -> bool:
        return self.get_type() == EntityType.TOWER

    def is_shot(self) -> bool:
        return self.get_type() == EntityType.SHOT
    
    def is_enemy(self) -> bool:
        return self.get_type() == EntityType.ENEMY
