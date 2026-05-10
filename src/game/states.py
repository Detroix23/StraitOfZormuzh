"""
# Le détroit de Zormuzh.
states.py
"""
import enum
from typing import TYPE_CHECKING


if TYPE_CHECKING:
    from game.entity import Entity
    from game.base_effects import Effect
from game.constants import STARTING_MONEY
from game.debug import debugger
from game.ids import IdAssigner


class GameplayState(enum.Enum):
    """
	# État de la boucle `GameplayState`.
    Décrit l'état du cycle de jeu, entre pauses et vagues.
    """
    PAUSE = 0
    WAVE = 1
    GAME_OVER = 2
    DIALOG = 3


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
    _game_state: GameState | None = None

    gameplay_state: GameplayState
    entities: IdAssigner['Entity']
    effects: IdAssigner['Effect']

    life: int
    money: int
    """ 'Dinars' en jeu. """
    slots: set[tuple[int, int]]
    """ Positions occupées par les tours placées. """
    wave: int
    pause_time: int
    wave_spawns: int
    wave_out: bool

    def __new__(cls) -> 'GameState':
        """
        Crée, ou récupère, l'objet singleton `GameState`.
        """
        global game_state
        
        if cls._game_state is None:
            debugger.print("game.states.GameState.__new__() First time creation.")
            cls._game_state = super(GameState, cls).__new__(cls)
            cls._game_state.reset()
            game_state = cls._game_state
            return cls._game_state
        else:
            debugger.print("game.states.GameState.__new__() Already created: passing singleton.")
            return cls._game_state
    
    def __init__(self) -> None:
        """
        Instancie `GameState` sans toucher aux valeurs.
        """
        
    def reset(self) -> None:
        """
        Initialise les attributs aux valeurs par défaut.
        """
        self.gameplay_state = GameplayState.PAUSE
        self.entities = IdAssigner['Entity']("Entities")
        self.effects = IdAssigner['Effect']("Effects")

        self.life = 5
        self.money = STARTING_MONEY
        self.slots = set()
        self.wave = 0
        self.pause_time = 0
        self.wave_spawns = 0
        self.wave_out = False

    def list_entities(self) -> list['Entity']:
        return self.entities.get_registered()
    
    def list_effects(self) -> list['Effect']:
        return self.effects.get_registered()
    
    def is_game_over(self) -> bool:
        return self.gameplay_state == GameplayState.GAME_OVER

    def is_wave(self) -> bool:
        return self.gameplay_state == GameplayState.WAVE
    
    def is_pause(self) -> bool:
        return self.gameplay_state == GameplayState.PAUSE


game_state: GameState
""" Héberge le singleton `GameState`. """