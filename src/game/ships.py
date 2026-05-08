"""
# Le détroit de Zormuzh.
src/game/ships.py
"""
from typing import Final

import pyxel

from maths.vectors import Vector2D
from maths.floats import eq
from game.constants import PATH, START_POSITION, TRANSPARENCY
from game.entity import Entity, EntityType
from game.states import GameState
from game.explosions import Explosion


class BaseShip(Entity):
    """
    # Generic class for all ships.
    """
    TYPE: Final[EntityType] = EntityType.ENEMY
    """ Distingue les fils d'`Entity`. """

    BASE_LIFE: int
    """ Vie de départ. """
    SPRITE_POSITION: tuple[int, int]
    REWARD: int

    id: int
    state: GameState
    life: int
    has_escaped: bool
    position: Vector2D
    inertia: Vector2D
    rotation: float
    speed: float
    index_node: int

    def __init__(self, state: GameState, speed: float) -> None:
        """
        Instancie la classe-père des bateaux `BaseShip`.

        Contient des implémentations de base, et **doit être instanciée**. 
        """
        self.id = state.set_id(self)
        self.state = state
        self.life = self.BASE_LIFE
        self.has_escaped = False
        self.position = START_POSITION
        self.inertia = Vector2D(0.0, 0.0)
        self.rotation = 0.0
        self.index_node = 0
        self.speed = speed

    def __str__(self) -> str:
        return f"{self.__class__.__name__}: id={self.id}, \
pos={self.position.x:.1f};{self.position.y:.1f}, life={self.life}"

    def get_id(self) -> int:
        return self.id

    def set_id(self, id: int) -> None:
        self.id = id

    def get_type(self) -> EntityType:
        return self.TYPE

    def get_life(self) -> int:
        return self.life

    def increment_life(self, increment: int) -> None:
        self.life += increment

    def get_position(self) -> Vector2D:
        return self.position

    def earn_money(self) -> None:
        """
        Récompense le joueur si les conditions sont respectées.
        """
        if not self.has_escaped:
            self.state.money += self.REWARD

    def on_death(self) -> None:
        """
        Actions réalisées à la mort du `Ship` (`life`=0):
        - gain;
        - effets optionnels.
        """
        self.earn_money()

    def update(self) -> None:
        """
        Mets-à-jour la logique du bateau: position, vie.
        """
        # Chemin.
        if self.index_node >= len(PATH) - 1:
            self.has_escaped = True
            self.life = 0
            self.state.life -= 1

        else:
            self.inertia = PATH[self.index_node + 1] - self.position
            self.inertia /= self.inertia.length() 
            self.rotation = pyxel.atan2(
                self.inertia.x,
                self.inertia.y
            )
            self.inertia *= self.speed

            self.position += self.inertia
            if (
                eq(self.position.x, PATH[self.index_node+1].x, 5.0)
                and eq(self.position.y, PATH[self.index_node+1].y, 5.0)
            ):
                self.index_node += 1

        # Vie.
        if self.life <= 0:
            self.on_death()

    def draw(self) -> None:
        """
        Affiche avec `pyxel` le sprite, la bare de vie.
        """
        pyxel.blt(
            self.position.x - 8.0,
            self.position.y - 8.0,
            0,
            self.SPRITE_POSITION[0],
            self.SPRITE_POSITION[1],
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


class CargoShip(BaseShip):
    """
    # Ennemi 1. Porte-container.
    """
    BASE_LIFE: int = 100
    SPRITE_POSITION: tuple[int, int] = (32, 16)
    REWARD = 50

    def __init__(self, state: GameState) -> None:
        super().__init__(state, 0.9)


class OilShip(BaseShip):
    """
    # Ennemi 2. Pétrolier.
    """
    BASE_LIFE: int = 150
    SPRITE_POSITION: tuple[int, int] = (16,16)
    REWARD = 60

    def __init__(self, state: GameState) -> None:
        super().__init__(state, 1.0)

    def on_death(self) -> None:
        self.state.set_id(Explosion(
            self.position.clone(),
            speed=3,
            scale=2.1,
            rotation=16.0,
        ))
        self.earn_money()
        return 


class WarShip(BaseShip):
    """
    # Ennemi 3. Bateau de Guerre.
    """
    BASE_LIFE: int = 250
    SPRITE_POSITION: tuple[int, int] = (48,16)
    REWARD = 100

    def __init__(self, state: GameState) -> None:
        super().__init__(state, 1.2)
    