"""
# Le détroit d'Zormuzh.
Tower defense.

/main.py
"""

import random
import enum
import pyxel

from typing import Final
from ships import CargoShip, WarShip, OilShip 
from entity import Entity, EntityType, IdAssigner
from vector import Vector2D
from constants import PYXRES, WINDOW_HEIGHT, WINDOW_WIDTH
from towers import Tower
from inputs import Mouse

class GameState(enum.Enum):
    PAUSE = 0
    WAVE = 1
    GAME_OVER = 2



class Explosion(Entity):
    """
    Effet d'`Explosion`.
    """
    SPRITE_POSITION: Final[tuple[int, int]] = () # type: ignore

    life: int
    position: Vector2D





class App:
    """
    # `App` principale du jeu.
    """
    WAVE_PAUSE: int = 1
    
    mouse: Mouse
    state: GameState
    pause_time: int
    wave_spawns: int
    wave_out: bool
    entities: list[Entity]
    life: int
    selected_tower: Tower
    slots: set[tuple[int, int]]
    wave: int


    def __init__(self) -> None:
        """
        Crée et lance `App`.
        """
        pyxel.init(
            width=WINDOW_WIDTH,
            height=WINDOW_HEIGHT,
            title="Détroit de Zormuzh.",
            fps=30,
            quit_key=pyxel.KEY_ESCAPE,
        )
        self.mouse = Mouse(parent_app=self)

        self.state = GameState.PAUSE
        self.pause_time = self.WAVE_PAUSE
        self.wave_spawns = 0
        self.wave_out = False
        self.entities = []
        self.life = 5
        self.selected_tower = Tower.DRONE
        self.slots = set()
        self.wave = 1

        pyxel.load(PYXRES)

        pyxel.playm(msc=0, loop=True)

        pyxel.run(self.update, self.draw)

    def entity_add(self, entity: Entity) -> None:
        self.entities.append(entity)

    def spawn(self) -> None:
        if pyxel.frame_count % 16 == 0:
            rand: int = random.randint(1, 100)
            if rand < 40:
                self.entity_add(
                    CargoShip(parent_app=self)
                )
                self.wave_spawns += 1
            elif rand >= 40 and rand < 75:
                self.entity_add(
                    OilShip(parent_app=self)
                )
                self.wave_spawns += 1
            elif rand >= 75 and rand < 90:
                self.entity_add(
                    WarShip(self)
                )
                self.wave_spawns += 1
        
        if self.wave_spawns >= self.wave + 5:
            self.wave_out = True
            self.wave_spawns = 0

    def start_pause(self) -> None:
        self.wave += 1
        self.wave_out = False
        self.pause_time = self.WAVE_PAUSE
        self.state = GameState.PAUSE

    def update(self) -> None:
        """
        Mise à jour de l'application.
        """
        self.mouse.update()

        if self.state == GameState.GAME_OVER:
            pass
        elif self.state == GameState.PAUSE or self.pause_time > 0:
            self.state = GameState.PAUSE
            self.pause_time -= 1
            if self.pause_time == 0:
                self.state = GameState.WAVE

        elif self.wave_out:
            remains_enemies: bool = False
            for entity in self.entities:
                if entity.get_type() == EntityType.ENEMY:
                    remains_enemies = True
            
            if not remains_enemies:
                self.start_pause()

        else:
            self.state = GameState.WAVE
            self.spawn()

        if self.life <= 0:
            self.state = GameState.GAME_OVER

        for entity in self.entities:
            entity.update()
            if entity.get_life() <= 0:
                IdAssigner.delete(entity)
                self.entities.remove(entity)
        
    def draw(self) -> None:
        """
        Dessine l'application.
        """
        pyxel.cls(pyxel.COLOR_BLACK)

        if self.state == GameState.GAME_OVER:
            pyxel.cls(pyxel.COLOR_BLACK)

            texts: list[str] = [
                "Game over...",
                "Ils ont pu s'echapper!",
                "Vous serez execute...",
            ]

            for line, text in enumerate(texts):
                pyxel.text(
                    25,
                    1 + line * 8,
                    text,
                    pyxel.COLOR_GRAY,
                )
                pyxel.text(
                    25,
                    1 + line * 8,
                    text,
                    pyxel.COLOR_WHITE,
                )
                
        else:
            # Tilemap.
            pyxel.bltm(
                0.0,
                0.0,
                0,
                0.0,
                0.0,
                WINDOW_WIDTH,
                WINDOW_HEIGHT,
            )

            
            for entity in self.entities:
                entity.draw()

            texts: list[str] = [
                f"lifes:{self.life}",
                f"waves:{self.wave}",
            ]
            self.mouse.draw()
            if self.pause_time > 0:
                texts.append(f"pause:{self.pause_time}")

            for line, text in enumerate(texts):
                pyxel.text(
                    6,
                    133 + line * 8,
                    text,
                    pyxel.COLOR_GREEN,
                )

def tilemap_pixels() -> None:
    for y in range(16):
        for x in range(16):
            print(f"{x},{y}: {pyxel.tilemaps[0].pget(x, y)}")


def main() -> None:
    """
    Point d'entrée principal du jeu.
    """
    print("# Détroit de Zormuzh.")
    _app = App()
    
if __name__ == "__main__":
    main()
