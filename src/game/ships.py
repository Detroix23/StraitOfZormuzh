"""
# Le détroit de Zormuzh.
src/game/ships.py
"""
from typing import final

from game.states import GameState
from game.base_ships import BaseShip
from game.explosions import Explosion


@final
class CargoShip(BaseShip):
    """
    # Ennemi 1. Porte-container.
    """
    BASE_LIFE: int = 100
    SPRITE_POSITION: tuple[int, int] = (32, 16)
    REWARD = 50

    def __init__(self, state: GameState) -> None:
        super().__init__(state, 0.9)


@final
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


@final
class WarShip(BaseShip):
    """
    # Ennemi 3. Bateau de Guerre.
    """
    BASE_LIFE: int = 250
    SPRITE_POSITION: tuple[int, int] = (48,16)
    REWARD = 100

    def __init__(self, state: GameState) -> None:
        super().__init__(state, 1.2)
    