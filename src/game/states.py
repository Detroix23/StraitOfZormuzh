"""
# Le détroit de Zormuzh.
states.py
"""
import enum

from game.constants import STARTING_MONEY
from game.ids import IdAssigner, SupportId
from game.entity import Entity
from game.effects import Effect


game_state: 'GameState | None' = None
""" Héberge le singleton `GameState`. """


class GameplayState(enum.Enum):
    """
	# Etat de la boucle `GameplayState`.
    Décrit l'état du cycle de jeu, entre pauses et vagues.
    """
    PAUSE = 0
    WAVE = 1
    GAME_OVER = 2
    DIALOG = 3


class GameState:
    """
    # Ressources communes du `GameState`.
    Enregsitre toute les variables devant être partagées.

    **Structure**:
    - Singleton.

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
    gameplay_state: GameplayState
    entities: IdAssigner[Entity]
    effects: IdAssigner[Effect]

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
        
        if game_state is None:
            print("(?) game.states.GameState.__new__() First time creation.")
            new_state: GameState = super(GameState, cls).__new__(cls)
            game_state = new_state
            return game_state
        else:
            print("(?) game.states.GameState.__new__() Already created: passing singleton.")
            return game_state

    def __init__(self) -> None:
        """
        Instancie `GameState` et initialise les attributs aux valeurs par défaut.
        """
        self.gameplay_state = GameplayState.PAUSE
        self.entities = IdAssigner[Entity]("Entities")
        self.effects = IdAssigner[Effect]("Effects")

        self.life = 5
        self.money = STARTING_MONEY
        self.slots = set()
        self.wave = 0
        self.pause_time = 0
        self.wave_spawns = 0
        self.wave_out = False

    def set_id(self, new: SupportId) -> int:
        """
        Renvoie un ID unique pour tout type compris dans `SupportId`,
        grâce aux `IdAssigner` qui sauvegardent `new` dans leur registre. 
        """

        # print(f"(?) game.app.App.set_id(new={new}) Setting.")
        if isinstance(new, Effect):
            return self.effects.get_id_for(new)
        elif isinstance(new, Entity):  # pyright: ignore[reportUnnecessaryIsInstance]
            return self.entities.get_id_for(new)
        else:
            print(f"(!) game.app.App.set_id(new={new}) Doesn't support id.")
            return -1
    
    def list_entities(self) -> list[Entity]:
        return self.entities.get_registered()
    
    def list_effects(self) -> list[Effect]:
        return self.effects.get_registered()
    
    def is_game_over(self) -> bool:
        return self.gameplay_state == GameplayState.GAME_OVER

    def is_wave(self) -> bool:
        return self.gameplay_state == GameplayState.WAVE
    
    def is_pause(self) -> bool:
        return self.gameplay_state == GameplayState.PAUSE

