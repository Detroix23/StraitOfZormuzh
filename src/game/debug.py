"""
# Le détroit de Zormuzh.
src/game/debug.py
"""
import sys
import datetime

LEVELS: dict[int, str] = {
    0: ">",
    1: "(?)",
    2: "(!)",
}


class Debugger:
    """
    # Système de `Debugger` configurable.
    """
    history: list[tuple[str, int, str]]
    level: int

    def __new__(cls, level: int | None, reset_history: bool = False) -> 'Debugger':
        """
        Renvoie le singleton `Debugger`.
        """
        global debugger

        if "debugger" not in locals():
            debugger = super(Debugger, cls).__new__(cls)
            return debugger
        else:
            return debugger

    def __init__(self, level: int | None, reset_history: bool = False) -> None:
        """
        Instancie les valeurs du `Debugger`. 
        Garder les paramètres à `None` laisse inchangé les attributs.
        """
        if level is not None:
            self.level = level
        if reset_history:
            self.history = []
        
    def print(self, message: str, level: int = 1, *, end: str = "\n", flush: bool = True) -> None:
        """
        Affichage de débogage. Activé si `DEBUG` est `True`.
        """
        if self.level <= level:
            date: str = datetime.datetime.today().strftime("%Hh%Mm%S")
            level_string: str
            try:
                level_string = LEVELS[level]
            except KeyError:
                level_string = LEVELS[1]

            sys.stdout.write(f"[{date}]{level_string} {message}{end}")
            if flush:
                sys.stdout.flush()

            self.history.append((
                date,
                level,
                message,
            ))

debugger: Debugger
""" Héberge le singleton `Debugger` """