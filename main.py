"""
# Le détroit d'Zormuzh.
Tower defense.

/main.py
"""

import random
import abc
import enum
from typing import Final
import pyxel


class Tower(enum.Enum):
    DRONE = 0

class GameState(enum.Enum):
    PAUSE = 0
    WAVE = 1
    GAME_OVER = 2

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


class Vector2D:
    """
    # `Vector2D` 2 floats (x; y).
    """
    x: float
    y: float

    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y
    
    def __str__(self) -> str:
        return f"({self.x}; {self.y})"

    def clone(self) -> 'Vector2D':
        return Vector2D(
            self.x,
            self.y,
        )

    def __add__(self, other: 'Vector2D') -> 'Vector2D':
        return Vector2D(
            self.x + other.x,
            self.y + other.y,
        )

    def __sub__(self, other: 'Vector2D') -> 'Vector2D':
        return Vector2D(
            self.x - other.x,
            self.y - other.y,
        )

    def __mul__(self, other: float) -> 'Vector2D':
        return Vector2D(
            self.x * other,
            self.y * other,
        )
    
    def __truediv__(self, other: float) -> 'Vector2D':
        return Vector2D(
            self.x / other,
            self.y / other,
        )

    def length(self) -> float:
        return pyxel.sqrt(self.x * self.x + self.y * self.y)

    def length2(self) -> float:
        """
        Longeur au carré (sans racine carrée).
        """
        return self.x * self.x + self.y * self.y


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

TRANSPARENCY: Final[int] = 8
START_POSITION: Final[Vector2D] = Vector2D(0.0, 20.0)
PYXRES: Final[str] = "theme.pyxres"
PATH: Final[list[Vector2D]] = [
    Vector2D (0, 20),
    Vector2D (115, 20),
    Vector2D (115, 35),
    Vector2D (92, 35),
    Vector2D (92, 45),
    Vector2D (75, 45),
    Vector2D (75, 35),
    Vector2D (45, 35),
    Vector2D (45, 45),
    Vector2D (20, 45),
    Vector2D (10, 55),
    Vector2D (12, 90),
    Vector2D (30, 105),
    Vector2D (45, 105),
    Vector2D (60, 75),
    Vector2D (100, 75),
    Vector2D (107, 88),
    Vector2D (107, 128),
]
BUILD_TILES_WATER: set[tuple[int, int]] = {
    (4, 9)
}
BUILD_TILES_GROUND: set[tuple[int, int]] = {
    (4, 8),
    (5, 9),
}

class Explosion(Entity):
    """
    Effet d'`Explosion`.
    """
    SPRITE_POSITION: Final[tuple[int, int]] = ()

    life: int
    position: Vector2D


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


class TowerDrone(Entity):
    """
    Tour 1. Tourelle lance-drone.
    """
    TYPE: EntityType = EntityType.TOWER
    RELOAD: int = 20

    id: int
    parent_app: 'App'
    range: float
    position: Vector2D
    reload_time: int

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
            self.parent_app.entity_add(ShotDrone(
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
            56,
            64,
            8,
            8,
            colkey=TRANSPARENCY,
        )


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



class Mouse:
    """
    Gère la souris.
    """
    MOUSE_COLOR: int = pyxel.COLOR_GREEN

    parent_app: 'App'
    click_time: int

    def __init__(self, parent_app: 'App') -> None:
        self.parent_app = parent_app
        self.click_time = 0

    def update(self) -> None:
        # Décors.
        if pyxel.btn(pyxel.MOUSE_BUTTON_LEFT):
            self.click_time = 10

        if self.click_time > 0:
            self.click_time -= 1

        # Construction.
        if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT):
            position: tuple[int, int] = (
                pyxel.mouse_x // 8 * 8 + 4,
                pyxel.mouse_y // 8 * 8 + 4,
            )
            tile: tuple[int, int] = pyxel.tilemaps[0].pget(
                position[0] // 8, 
                position[1] // 8
            ) 

            if tile in BUILD_TILES_GROUND:
                if position not in self.parent_app.slots:       
                    self.parent_app.slots.add(position)
                    self.parent_app.entity_add(TowerDrone(
                        self.parent_app,
                        Vector2D(
                            position[0],
                            position[1],
                        )
                    ))

    def draw(self) -> None:
        # Souris.
        pyxel.rect(
            pyxel.mouse_x,
            0.0,
            1.0,
            pyxel.height,
            self.MOUSE_COLOR,
        )
        pyxel.rect(
            0.0,
            pyxel.mouse_y,
            pyxel.width,
            1.0,
            self.MOUSE_COLOR,
        )
        if self.click_time > 0:
            pyxel.rectb(
                pyxel.mouse_x - self.click_time,
                pyxel.mouse_y - self.click_time,
                2 * self.click_time,
                2 * self.click_time,
                self.MOUSE_COLOR,
            )


class App:
    """
    # `App` principale du jeu.
    """
    WAVE_PAUSE: int = 300
    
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
            width=128,
            height=128,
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
            print("Wave out !")
            self.wave_out = True
            self.wave_spawns = 0

    def start_pause(self) -> None:
        print("Pause !")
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
            # print("Pause...")
            self.state = GameState.PAUSE
            self.pause_time -= 1
            if self.pause_time == 0:
                self.state = GameState.WAVE

        elif self.wave_out:
            # print("Cleaning...")
            remains_enemies: bool = False
            for entity in self.entities:
                if entity.get_type() == EntityType.ENEMY:
                    remains_enemies = True
            
            if not remains_enemies:
                self.start_pause()

        else:
            # print("Spawning...")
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
                128,
                128,
            )
            self.mouse.draw()
            
            for entity in self.entities:
                entity.draw()

            texts: list[str] = [
                f"lifes:{self.life}",
                f"waves:{self.wave}",
            ]
            if self.pause_time > 0:
                texts.append(f"pause:{self.pause_time}")

            for line, text in enumerate(texts):
                pyxel.text(
                    1,
                    1 + line * 8,
                    text,
                    pyxel.COLOR_BLACK,
                )

def tilemap_pixels() -> None:
    for y in range(16):
        for x in range(16):
            print(f"{x},{y}: {pyxel.tilemaps[0].pget(x, y)}")

def eq(x: float, y: float, precision: float) -> bool:
    return abs(x - y) <= precision

def main() -> None:
    """
    Point d'entrée principal du jeu.
    """
    print("# Détroit de Zormuzh.")
    _app = App()
    
if __name__ == "__main__":
    main()
