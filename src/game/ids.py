"""
# Le détroit de Zormuzh.
src/game/ids.py
"""
from typing import TYPE_CHECKING, TypeVar, Generic

from game.effects import Effect
from game.entity import Entity

if TYPE_CHECKING:
    from game.entity import Entity
    from game.effects import Effect

SupportId = Entity | Effect
_T_ASSIGNER = TypeVar("_T_ASSIGNER", bound=SupportId)


class IdAssigner(Generic[_T_ASSIGNER]):
    """
    # Classe `IdAssigner` garantissant l'unicité des identifiants.
    """
    name: str
    ids: dict[int, _T_ASSIGNER]

    def __init__(self, name: str) -> None:
        self.name = name
        self.ids = dict()

    def __str__(self) -> str:
        """
        Renvoie une liste formatté de tout les élements enregistrés.
        """
        if len(self.ids) == 0:
            return f"IdAssigner[{self.name}]: ∅"

        return (f"IdAssigner[{self.name}]:\n"
            + "\n".join([f"- {id}: {key}" for id, key in self.ids.items()]))

    def clear(self) -> None:
        """
        Réinitialise le registre d'identifiants.
        """
        self.ids = dict()

    def get_registered(self) -> list[_T_ASSIGNER]:
        return list(self.ids.values())

    def get_id_for(self, receiver: _T_ASSIGNER) -> int:
        """
        Renvoie le plus petit identifiant `int` unique disponible.

        Sauvegarde le `receiver` dans le registre d'`ids`.
        """
        try:
            already_assigned: int = receiver.get_id()
            self.ids[already_assigned] = receiver

        except AttributeError: 
            pass
        
        current: int = 0
        while current in self.ids.keys():
            current += 1
        assert current not in self.ids.keys()
        self.ids[current] = receiver
        receiver.set_id(current)
        return current

    def delete_id(self, id: int) -> _T_ASSIGNER | None:
        """
        Supprime du registre l'identifiant `id`. 
        
        Renvoie l'élément supprimé de type `_T_ASSIGNER`, ou `None` s'il n'existe pas.
        """
        try:
            return self.ids.pop(id)

        except KeyError:
            print(f"(?) ids.delete_id(id={id}) Not existant.")
            print(self)
            return None
        