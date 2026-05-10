"""
# Le détroit de Zormuzh.
src/game/ships.py
"""
from typing import final

from game.states import GameState
from game.base_ships import BaseShip
from game.explosions import Explosion, Sink


@final
class CargoShip(BaseShip):
    """
    # Porte-container (`BaseShip`).
    Ennemi 2. 
    """
    BASE_LIFE: int = 100
    SPRITE_POSITION: tuple[int, int] = (32, 16)
    REWARD = 50

    def __init__(self, state: GameState) -> None:
        super().__init__(state, 0.9)

    def death_effects(self) -> None:
        Sink(
            self.state,
            self.position.clone(),
            speed=3,
            scale=1.0,
            rotation=0.0,
        )
        return


@final
class OilShip(BaseShip):
    """
    # Pétrolier (`BaseShip`).
    Ennemi 2. 
    """
    BASE_LIFE: int = 150
    SPRITE_POSITION: tuple[int, int] = (16,16)
    REWARD = 60

    def __init__(self, state: GameState) -> None:
        super().__init__(state, 1.0)

    def death_effects(self) -> None:
        Explosion(
            self.state,
            self.position.clone(),
            speed=3,
            scale=2.1,
            rotation=16.0,
        )
        return 


@final
class WarShip(BaseShip):
    """
    # Bateau de Guerre (`BaseShip`).
    Ennemi 3.
    """
    BASE_LIFE: int = 250
    SPRITE_POSITION: tuple[int, int] = (48,16)
    REWARD = 100

    def __init__(self, state: GameState) -> None:
        super().__init__(state, 1.2)
    
    def death_effects(self) -> None:
        Sink(
            self.state,
            self.position.clone(),
            speed=3,
            scale=1.0,
            rotation=0.0,
        )
        return
