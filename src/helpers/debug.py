"""
# Le détroit de Zormuzh.
src/helpers/debug.py
"""
import sys
import pathlib
import datetime
from typing import Optional

LEVELS: dict[int, str] = {
    0: ">",
    1: "(?)",
    2: "(!)",
    3: "(*)",
    4: "(X)",
}


class Debugger:
    """
    # Système de `Debugger` configurable.
    """
    PATH_LOGS: pathlib.Path = pathlib.Path("../../logs/")

    _debugger: Optional['Debugger'] = None
    history: list[tuple[str, int, str]]
    level: int

    def __new__(cls, level: int | None = None, reset_history: bool = False) -> 'Debugger':
        """
        Renvoie le singleton `Debugger`.
        """
        global debugger

        if cls._debugger is None:
            cls._debugger = super(Debugger, cls).__new__(cls)
            debugger = cls._debugger

        return cls._debugger

    def __init__(self, level: int | None = None, reset_history: bool = False) -> None:
        """
        Instancie les valeurs du `Debugger`. 
        Garder les paramètres à `None` laisse inchangé les attributs.
        """
        if level is not None:
            self.level = level
        if reset_history or not hasattr(self, "history"):
            self.history = []
        
        return

    def print(self, message: str, level: int = 1, *, end: str = "\n", flush: bool = True) -> None:
        """
        Affichage de débogage. Activé si `DEBUG` est `True`.
        """
        if self.level >= level:
            date: str = datetime.datetime.today().strftime("%Hh%Mm%S")
            level_string: str
            try:
                level_string = LEVELS[level]
            except KeyError:
                level_string = LEVELS[0]

            sys.stdout.write(f"[{date}]{level_string} {message}{end}")
            if flush:
                sys.stdout.flush()

            self.history.append((
                date,
                level,
                message,
            ))

        return

    def save_logs(self) -> None:
        """
        Écrit un fichier avec l'entièreté des logs.
        """
        date: str = datetime.datetime.today().strftime("%d-%m-%Y_%Hh%Mm%S")
        file_name: str = f"soz_{date}.log"

        try:
            with open(self.PATH_LOGS / file_name, "w") as file:
                file.writelines([
                    f"[{date}]({level}) {message}\n\n" for date, level, message in self.history
                ])
        except OSError as os_error:
            self.print("Couldn't save logs.", 4)
            self.print(f"Full: ```\n{os_error}\n```", 4)

        return


debugger: Debugger
""" Héberge le singleton `Debugger` """
