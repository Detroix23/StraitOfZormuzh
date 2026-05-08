"""
# Le détroit de Zormuzh.
app.py
"""
# Built-in imports
import sys
import random
from typing import Final

# External imports
import pyxel

# Internal imports
from game.constants import PYXRES_PATH, WINDOW_TITLE, WINDOW_HEIGHT, WINDOW_WIDTH, DISCLAIMER_MESSAGE
from game.ids import SupportId
from game.states import GameplayState, GameState
from game.entity import Entity, EntityType
from game.ships import CargoShip, WarShip, OilShip
from game.inputs import Mouse


class App:
    """
    # `App` principale du jeu.
    """
    wave_pause: Final[int]
    state: GameState
    mouse: Mouse

    debug: bool
    entities_monitor: str

    def __init__(
        self,
        wave_pause: int,
    ) -> None:
        """
        Crée et lance `App`.
        """
        print("(?) game.app.App() Pyxel initialization...")
        pyxel.init(
            width=WINDOW_WIDTH,
            height=WINDOW_HEIGHT,
            title=WINDOW_TITLE,
            fps=30,
            quit_key=pyxel.KEY_ESCAPE,
        )
        self.wave_pause = wave_pause
        self.state = GameState()
        self.mouse = Mouse(self.state)
        self.debug = True
        self.entities_monitor = ""

        try:
            pyxel.load(str(PYXRES_PATH))
        
        except BaseException as exception:
            print(f"(X) game.app.App() Error while loading ressource file at `{PYXRES_PATH}`.")
            print(f"Full: \n```\n{exception}\n```")
            exit(1)
        print(f"(?) game.app.App() `pyxres` resource file loaded ({PYXRES_PATH}).")

        pyxel.playm(msc=0, loop=True)

        self.start_pause()
        print("(?) game.app.App() Pyxel running...")

        print(DISCLAIMER_MESSAGE)
        pyxel.run(self.update, self.draw)

    def set_id(self, new: SupportId) -> int:
        """
        Renvoie un ID unique pour tout type compris dans `SupportId`,
        grâce aux `IdAssigner` qui sauvegardent `new` dans leur registre.

        *Portage au même niveau la méthode `set_id` de `state`.*
        """
        return self.state.set_id(new)

    def spawn(self) -> None:
        if pyxel.frame_count % 16 == 0:
            rand: int = random.randint(1, 100)
            if rand < 40:
                CargoShip(self.state)
                self.state.wave_spawns += 1
            elif rand >= 40 and rand < 75:
                OilShip(self.state)
                self.state.wave_spawns += 1
            elif rand >= 75 and rand < 90:
                WarShip(self.state)
                self.state.wave_spawns += 1
        
        if self.state.wave_spawns >= self.state.wave + 5:
            self.state.wave_out = True
            self.state.wave_spawns = 0

    def start_pause(self) -> None:
        self.state.wave += 1
        self.state.wave_out = False
        self.state.pause_time = self.wave_pause
        self.state.gameplay_state = GameplayState.PAUSE

    def update(self) -> None:
        """
        Mise à jour de l'application.
        """
        self.mouse.update()
        
        if self.state.gameplay_state == GameplayState.GAME_OVER:
            self.state.entities.clear()
            self.state.effects.clear()

        elif self.state.gameplay_state == GameplayState.PAUSE or self.state.pause_time > 0:
            self.state.gameplay_state = GameplayState.PAUSE
            self.state.pause_time -= 1
            if self.state.pause_time == 0:
                self.state.gameplay_state = GameplayState.WAVE

        elif self.state.gameplay_state == GameplayState.WAVE:
            if self.state.wave_out:
                remains_enemies: bool = False
                for entity in self.state.entities.get_registered():
                    if entity.get_type() == EntityType.ENEMY:
                        remains_enemies = True
                
                if not remains_enemies:
                    self.start_pause()

            else:
                self.spawn()

        else:
            print(f"(!) game.app.App.update() Unknown state ({self.state.gameplay_state}). \
Going back to pause.")
            self.start_pause()


        # Attributes checks.
        if self.state.life <= 0:
            self.state.gameplay_state = GameplayState.GAME_OVER

        # Entity and effect updater and garbage collector.
        for entity in self.state.entities.get_registered():
            entity.update()
            if entity.get_life() <= 0:
                self.state.entities.delete_id(entity.get_id())
        
        for effect in self.state.effects.get_registered():
            effect.update()
            if effect.get_life() <= 0:
                self.state.effects.delete_id(effect.get_id())

        # Debug informations.
        if self.debug:
            entities_lines: int = len(self.entities_monitor.splitlines())
            self.entities_monitor = str(self.state.entities)
            sys.stdout.write(f"\x1b[{entities_lines}A")
            sys.stdout.write(f"\x1b[J")
            sys.stdout.write(f"{self.entities_monitor}\n")
            sys.stdout.flush()


    def draw(self) -> None:
        """
        Dessine l'application.
        """
        pyxel.cls(pyxel.COLOR_BLACK)

        if self.state.gameplay_state == GameplayState.GAME_OVER:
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

            # Effets et entités.
            for entity in self.state.entities.get_registered():
                entity.draw()

            for effect in self.state.effects.get_registered():
                effect.draw()

            # Colonne 1.
            texts: list[str] = [
                f"{chr(random.randint(35, 127))}lifes:{self.state.life}",
                f"{chr(random.randint(35, 127))}waves:{self.state.wave}",
            ]
            if self.state.gameplay_state == GameplayState.PAUSE:
                texts.append(f"{chr(random.randint(35, 127))}pause:{self.state.pause_time}")
            
            for line, text in enumerate(texts):
                pyxel.text(
                    4,
                    133 + line * 8,
                    text,
                    pyxel.COLOR_GREEN,
                )

            # Colonne 2.
            entities: list[Entity] = self.state.entities.get_registered()
            texts = [
                f"{hex(id(entities[len(entities) - i - 1]))[:-1]}{chr(random.randint(35, 127))}" 
                for i in range(min(3, len(entities)))
            ]
            for line, text in enumerate(texts):
                pyxel.text(
                    73,
                    133 + line * 8,
                    text,
                    pyxel.COLOR_GREEN,
                )

            # Interfaces.
            self.mouse.draw()
