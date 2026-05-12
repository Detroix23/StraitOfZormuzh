"""
# Le détroit de Zormuzh.
src/game/ids.py
"""
from typing import TYPE_CHECKING, TypeVar, Generic

if TYPE_CHECKING:
    from game.entity import Entity
from helpers.debug import debugger

_T_ASSIGNER = TypeVar("_T_ASSIGNER", bound='Entity')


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
        Renvoie une liste formaté de tout les éléments enregistrés.
        """
        if len(self.ids) == 0:
            return f"IdAssigner[{self.name}]: ∅"

        items: list[str] = []
        for id, key in self.ids.items():
            try:
                items.append(f"- {id}: {key}")
            except AttributeError:
                items.append(f"- {id}: {key.__class__.__name__}")

        return (
            f"IdAssigner[{self.name}]:\n"
            + "\n".join(items)
        )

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
        debugger.print(f"ids.IdAssigner.get_id_for(receiver={receiver.__class__.__name__}) Getting...")
        debugger.print(f"Before: {self}", 0)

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
        debugger.print(f"After: {self}", 0)

        return current

    def delete_id(self, id: int) -> _T_ASSIGNER | None:
        """
        Supprime du registre l'identifiant `id`. 
        
        Renvoie l'élément supprimé de type `_T_ASSIGNER`, ou `None` s'il n'existe pas.
        """
        deleted: _T_ASSIGNER | None = None
        debugger.print(f"ids.IdAssigner.delete_id(id={id}) Trying to delete...")
        debugger.print(f"Before: {self}", 0)

        try:
            deleted = self.ids.pop(id)
            debugger.print("Success.", 0)
        
        except KeyError: 
            debugger.print(f"ids.IdAssigner.delete_id(id={id}) Id not existant.", 2)  

        debugger.print(f"After: {self}", 0)
        return deleted
