"""
# Le détroit de Zormuzh.
app.py
"""
# Built-in imports
import sys
import random
import enum

# External imports
import pyxel

# Internal imports
from game.constants import PYXRES_PATH, WINDOW_HEIGHT, WINDOW_WIDTH
from game.ids import IdAssigner, SupportId
from game.entity import Entity, EntityType
from game.ships import CargoShip, WarShip, OilShip
from game.effects import Effect
from game.inputs import Mouse


class GameState(enum.Enum):
    PAUSE = 0
    WAVE = 1
    GAME_OVER = 2


class App:
    """
    # `App` principale du jeu.
    """
    
    mouse: Mouse
    state: GameState
    entities: IdAssigner[Entity]
    effects: IdAssigner[Effect]

    life: int
    slots: set[tuple[int, int]]
    wave_pause: int
    wave: int
    pause_time: int
    wave_spawns: int
    wave_out: bool

    debug: bool
    entities_monitor: str

    def __init__(
        self,
        wave_pause: int,
    ) -> None:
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
        self.entities = IdAssigner[Entity]("Entities")
        self.effects = IdAssigner[Effect]("Effects")

        self.life = 5
        self.slots = set()
        self.wave_pause = wave_pause
        self.wave = 1
        self.pause_time = self.wave_pause
        self.wave_spawns = 0
        self.wave_out = False

        self.debug = True
        self.entities_monitor = ""

        try:
            pyxel.load(str(PYXRES_PATH))
        
        except BaseException as exception:
            print(f"(X) game.app.App() Error while loading ressource file at `{PYXRES_PATH}`.")
            print(f"Full: \n```\n{exception}\n```")
            exit(1)

        pyxel.playm(msc=0, loop=True)

        pyxel.run(self.update, self.draw)

    def set_id(self, new: SupportId) -> int:
        # print(f"(?) game.app.App.set_id(new={new}) Setting.")
        if isinstance(new, Effect):
            return self.effects.get_id_for(new)
        elif isinstance(new, Entity):  # pyright: ignore[reportUnnecessaryIsInstance]
            return self.entities.get_id_for(new)
        else:
            print(f"(!) game.app.App.set_id(new={new}) Doesn't support id.")
            return -1

    def spawn(self) -> None:
        if pyxel.frame_count % 16 == 0:
            rand: int = random.randint(1, 100)
            if rand < 40:
                CargoShip(parent_app=self)
                self.wave_spawns += 1
            elif rand >= 40 and rand < 75:
                OilShip(parent_app=self)
                self.wave_spawns += 1
            elif rand >= 75 and rand < 90:
                WarShip(self)
                self.wave_spawns += 1
        
        if self.wave_spawns >= self.wave + 5:
            self.wave_out = True
            self.wave_spawns = 0

    def start_pause(self) -> None:
        self.wave += 1
        self.wave_out = False
        self.pause_time = self.wave_pause
        self.state = GameState.PAUSE

    def update(self) -> None:
        """
        Mise à jour de l'application.
        """
        self.mouse.update()

        if self.state == GameState.GAME_OVER:
            self.entities.clear()
            self.effects.clear()

        elif self.state == GameState.PAUSE or self.pause_time > 0:
            self.state = GameState.PAUSE
            self.pause_time -= 1
            if self.pause_time == 0:
                self.state = GameState.WAVE

        elif self.state == GameState.WAVE:
            if self.wave_out:
                remains_enemies: bool = False
                for entity in self.entities.get_registered():
                    if entity.get_type() == EntityType.ENEMY:
                        remains_enemies = True
                
                if not remains_enemies:
                    self.start_pause()

            else:
                self.spawn()

        else:
            print(f"(!) game.app.App.update() Unknown state ({self.state}). Going back to pause.")
            self.start_pause()


        # Attributes checks.
        if self.life <= 0:
            self.state = GameState.GAME_OVER

        # Entity and effect updater and garbage collector.
        for entity in self.entities.get_registered():
            entity.update()
            if entity.get_life() <= 0:
                self.entities.delete_id(entity.get_id())
        
        for effect in self.effects.get_registered():
            effect.update()
            if effect.get_life() <= 0:
                self.effects.delete_id(effect.get_id())

        # Debug informations.
        if self.debug:
            entities_lines: int = len(self.entities_monitor.splitlines())
            self.entities_monitor = str(self.entities)
            sys.stdout.write(f"\x1b[{entities_lines}A")
            sys.stdout.write(f"\x1b[J")
            sys.stdout.write(f"{self.entities_monitor}\n")
            sys.stdout.flush()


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
                    26,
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

            for entity in self.entities.get_registered():
                entity.draw()

            for effect in self.effects.get_registered():
                effect.draw()

            # Colonne 1.
            texts: list[str] = [
                f"{chr(random.randint(35, 127))}lifes:{self.life}",
                f"{chr(random.randint(35, 127))}waves:{self.wave}",
            ]
            if self.state == GameState.PAUSE:
                texts.append(f"{chr(random.randint(35, 127))}pause:{self.pause_time}")
            
            for line, text in enumerate(texts):
                pyxel.text(
                    4,
                    133 + line * 8,
                    text,
                    pyxel.COLOR_GREEN,
                )

            # Colonne 2.
            entities: list[Entity] = self.entities.get_registered()
            texts = [hex(id(entities[len(entities) - i - 1])) for i in range(min(3, len(entities)))]
            for line, text in enumerate(texts):
                pyxel.text(
                    73,
                    133 + line * 8,
                    text,
                    pyxel.COLOR_GREEN,
                )

            # Interfaces.
            self.mouse.draw()
