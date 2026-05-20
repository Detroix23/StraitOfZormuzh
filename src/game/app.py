"""
# Le détroit de Zormuzh.
app.py
"""
# Built-in imports.
import sys
import random
from typing import final

# External imports.
import pyxel

# Internal imports.
from helpers.debug import debugger
from helpers import export_sprites
from game.constants import (
    PYXRES_PATH, DISCLAIMER_MESSAGE_FR, QUIT_KEY,
    WINDOW_TITLE, WINDOW_HEIGHT, WINDOW_WIDTH, WINDOW_FPS
)
from game.scene import SceneObject
from game.states import GameplayState, GameState
from game.entity import EntityType, Entity
from game.menu import Introduction
from game.ships import CargoShip, WarShip, OilShip
from game.interfaces import InformationPad
from game.inputs import Mouse, mouse_clicked
from game.tower_menu import TowerPopUp


@final
class App(SceneObject):
    """
    # `App` principale du jeu.
    """
    music_enabled: bool
    state: GameState

    introduction: Introduction
    information_pad: InformationPad
    mouse: Mouse

    monitor: bool
    entities_monitor: str
    effects_monitor: str

    def __init__(
        self,
        wave_pause: int,
        music_enabled: bool,
        enable_menu: bool,
    ) -> None:
        """
        Crée l'instance d'`App`. *Ne lance pas le jeu*.
        """

        debugger.print("game.app.App() Pyxel initialization...")
        pyxel.init(
            width=WINDOW_WIDTH,
            height=WINDOW_HEIGHT,
            title=WINDOW_TITLE,
            fps=WINDOW_FPS,
            quit_key=pyxel.KEY_NONE,
        )
        self.music_enabled = music_enabled
        self.menu_enabled = enable_menu

        self.state = GameState(
            wave_pause,
        )

        self.introduction = Introduction(self.state)
        self.information_pad = InformationPad(self.state)
        self.mouse = Mouse(self.state)

        self.monitor = False
        self.entities_monitor = ""
        self.effects_monitor = ""
        self.tower_popup = TowerPopUp(
            "Select Tower",
            0,
            0,
            100,
            125,
        )
        if not enable_menu:
            self.state.start_pause()

        try:
            pyxel.load(str(PYXRES_PATH))
        
        except BaseException as exception:
            print(f"(X) game.app.App() Error while loading ressource file at `{PYXRES_PATH}`.")
            print(f"Full: \n```\n{exception}\n```")
            exit(1)
        
        else:
            debugger.print(f"game.app.App() `pyxres` resource file loaded ({PYXRES_PATH}).")

        # Set 'retro' mode.
        pyxel.screen_mode(2)

        export_sprites.image(0, (32, 0), (8, 8))

        return

    def run(self) -> None:
        """
        Lance le jeu et son interface.
        """
        debugger.print("game.app.App.run() Launching app...")
        if self.music_enabled:
            pyxel.playm(msc=0, loop=True)

        debugger.print("game.app.App.run() Pyxel running...")

        print(DISCLAIMER_MESSAGE_FR)
        pyxel.run(self.update, self.draw)

        return

    def fin(self) -> None:
        """
        Ferme le jeu.
        """
        debugger.print("game.app.App.fin() Quitting and writing log...", 2)
        debugger.save_logs()
        pyxel.quit()

    def set_id(self, new: Entity) -> int:
        """
        Renvoie un ID unique pour toute `Entity`.
        grâce aux `IdAssigner` qui sauvegardent `new` dans leur registre.
        """
        if new.is_effect():
            return self.state.effects.get_id_for(new)   # type: ignore[arg-type]
        else:
            return self.state.entities.get_id_for(new)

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
        """
        *Porte la méthode `start_pause` de `GameState` au même niveau.*
        """
        self.state.start_pause()
        return

    def update(self) -> None:
        """
        Mise à jour de l'application.
        """
        if pyxel.btn(QUIT_KEY):
            self.fin()
        
        self.introduction.update()

        if self.state.gameplay_state == GameplayState.INTRODUCTION:
            pass

        elif self.state.gameplay_state == GameplayState.GAME_OVER:
            if mouse_clicked():
                self.fin()
            self.state.entities.clear()
            self.state.effects.clear()

        elif self.state.gameplay_state == GameplayState.PAUSE or self.state.pause_time > 0:
            self.state.gameplay_state = GameplayState.PAUSE
            self.state.pause_time = max(0, self.state.pause_time - 1)
            if self.state.pause_time <= 0:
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
            print(f"(!) game.app.App.update() Unknown state ({self.state.gameplay_state}).")
            self.start_pause()


        # Attributes checks.
        if self.state.life <= 0:
            self.state.gameplay_state = GameplayState.GAME_OVER

        # Entity and effect updater and garbage collector.
        for entity in self.state.entities.get_registered():
            entity.update()
            if entity.get_life() <= 0:
                debugger.print(f"game.app.App.update() Killed entity: {entity}")
                self.state.entities.delete_id(entity.get_id())
        
        for effect in self.state.effects.get_registered():
            effect.update()
            if effect.get_life() <= 0:
                debugger.print(f"game.app.App.update() Killed effect: {effect}")
                self.state.effects.delete_id(effect.get_id())

        self.tower_popup.update(self.state)

        self.information_pad.update()
        self.mouse.update()

        # Debug informations.
        if self.monitor:
            entities_lines: int = len(self.entities_monitor.splitlines())
            self.entities_monitor = str(self.state.entities)
            effects_lines: int = len(self.effects_monitor.splitlines())
            self.effects_monitor = str(self.state.effects)

            sys.stdout.write(f"\x1b[{entities_lines+effects_lines}A")
            sys.stdout.write(f"\x1b[J")
            sys.stdout.write(f"{self.entities_monitor}\n")
            sys.stdout.write(f"{self.effects_monitor}\n")
            sys.stdout.flush()


    def draw(self) -> None:
        """
        Dessine l'application.
        """
        pyxel.cls(pyxel.COLOR_BLACK)

        if self.state.gameplay_state == GameplayState.INTRODUCTION:
            pass

        elif self.state.gameplay_state == GameplayState.GAME_OVER:
            pyxel.cls(pyxel.COLOR_BLACK)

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

            # Interfaces.
            self.information_pad.draw()
        if self.menu_enabled:
            self.introduction.draw()

        if self.tower_popup.visible:
            self.tower_popup.draw()
        self.mouse.draw()
