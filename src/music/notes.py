"""
# Le détroit de Zormuzh.
src/music/notes.py
"""
import enum


class Degree(enum.Enum):
    """
    # Définit les `Degrees` disponibles pour une note.
    Les notes sont: C, D, E, F, G, A, B
    """
    C = 0
    """ C, Do. """
    D = 1
    """ D, Re. """
    E = 2
    """ D, Mi. """
    F = 3
    """ F, Fa. """
    G = 4
    """ G, Sol. """
    A = 5
    """ A, La. """
    B = 6
    """ B, Si. """


class Modulation(enum.Enum):
    """
    # Définit les `Modulations` d'un `Degree`.
    Ce sont l'armure, l'armature ou une altération.

    Ainsi il y a: `NONE` (♮), `SHARP` (♯), `FLAT` (♭)
    """
    NONE = 0
    """ ♮ """
    FLAT = 1
    """ ♭ """
    SHARP = 2
    """ ♯ """


class Note:
    """
    # `Note` de musique.
    Classe théorique qui à ses fonctions pratiques.
    """
    note: int
    octave: int
    length: int
    volume: int
    channel: int

    def __init__(
        self,
        note: int,
        octave: int,
        length: int,
        volume: int,
        channel: int,
    ) -> None:
        """
        Instancie une `Note`.

        **Arguments**:
        `octave`: `int`, octave centrale = 4.
        `channel`: `int`, [0, 3]. 
        """
        self.note = note
        self.octave = octave
        self.length = length
        self.volume = volume
        self.channel = channel

        return

    def mml(self) -> str:
        """
        Renvoie la chaîne de code MML.
        """
        code = ""
        code += f"O{self.octave}"
        code += f"L{self.length}"
        ...
        
