"""
# Le détroit de Zormuzh.
states.py
"""
import enum
from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:
    from game.menu import Introduction
    from game.entity import Entity
    from game.base_effects import Effect
from helpers.debug import debugger
from game.constants import STARTING_MONEY
from game.ids import IdAssigner


class GameplayState(enum.Enum):
    """
	# État de la boucle `GameplayState`.
    Décrit l'état du cycle de jeu, entre pauses et vagues.
    """
    PAUSE = 0
    WAVE = 1
    GAME_OVER = 2
    INTRODUCTION = 3


class GameState:
    """
    # Ressources communes du `GameState`.
    Enregistre toute les variables devant être partagées.

    **Singleton** acquis avec:
    - `GameState()` (constructeur unique);
    - `_game_state` (variable privée);

    **Attributs**:
    - `gameplay_state`: `GameplayState`;
    - `entities`: `IdAssigner[Entity]`;
    - `effects`: `IdAssigner[Effect]`;
    - `life`: `int`;
    - `money`: `int`;
    - `slots`: `set[tuple[int, int]]`;
    - `wave`: `int`;
    - `pause_time`: `int`;
    - `wave_spawns`: `int`;
    - `wave_out`: `bool`;
    """
    _game_state: Optional['GameState'] = None

    gameplay_state: GameplayState
    current_menu: Optional['Introduction']
    entities: IdAssigner['Entity']
    effects: IdAssigner['Effect']

    wave_pause: int
    life: int
    money: int
    """ 'Dinars' en jeu. """
    slots: set[tuple[int, int]]
    """ Positions occupées par les tours placées. """
    wave: int
    pause_time: int
    wave_spawns: int
    wave_out: bool
    show_tower_menu: Optional[tuple[int, int]]

    def __new__(cls, wave_pause: int) -> 'GameState':
        """
        Crée, ou récupère, l'objet singleton `GameState`.
        """
        global game_state
        
        if cls._game_state is None:
            debugger.print("game.states.GameState.__new__() First time creation.")
            cls._game_state = super(GameState, cls).__new__(cls)
            game_state = cls._game_state
            return cls._game_state
        else:
            debugger.print("game.states.GameState.__new__() Already created: passing singleton.")
            return cls._game_state
    
    def __init__(self, wave_pause: int) -> None:
        """
        Initialise les attributs aux valeurs par défaut.
        """
        self.gameplay_state = GameplayState.INTRODUCTION
        self.current_menu = None
        self.entities = IdAssigner['Entity']("Entities")
        self.effects = IdAssigner['Effect']("Effects")

        self.wave_pause = wave_pause
        self.life = 5
        self.money = STARTING_MONEY
        self.slots = set()
        self.wave = 0
        self.pause_time = 0
        self.wave_spawns = 0
        self.wave_out = False
        self.show_tower_menu = None
        
    def list_entities(self) -> list['Entity']:
        return self.entities.get_registered()
    
    def list_effects(self) -> list['Effect']:
        return self.effects.get_registered()
    
    def is_introduction(self) -> bool:
        return self.gameplay_state == GameplayState.INTRODUCTION

    def is_game_over(self) -> bool:
        return self.gameplay_state == GameplayState.GAME_OVER

    def is_wave(self) -> bool:
        return self.gameplay_state == GameplayState.WAVE
    
    def is_pause(self) -> bool:
        return self.gameplay_state == GameplayState.PAUSE

    def start_pause(self) -> None:
        self.wave += 1
        self.wave_out = False
        self.pause_time = self.wave_pause
        self.gameplay_state = GameplayState.PAUSE

        return 

game_state: GameState
""" Héberge le singleton `GameState`. """