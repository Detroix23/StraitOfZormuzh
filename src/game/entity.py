"""
# Le détroit de Zormuzh.
src/game/entity.py
"""
import enum
import abc

from maths.vectors import Vector2D


class EntityType(enum.Enum):
    """
    # Distingue les `EntityType`.
    Permet de distinguer les fils de `Entity`.
    """
    TOWER = 0
    ENEMY = 1
    SHOT = 2


class Entity(abc.ABC):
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

    @abc.abstractmethod
    def update(self) -> None: ...

    @abc.abstractmethod
    def draw(self) -> None: ...
