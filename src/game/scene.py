"""
# Le détroit de Zormuzh.
src/game/scene.py
"""
import abc


class SceneObject(abc.ABC):
    """
    # Tout `SceneObject` qui interagit directement avec le jeu.

    **Méthodes**:
    - `update`;
    - `draw`.
    """
    @abc.abstractmethod
    def update(self) -> None:
        """
        Mets-à-jour la logique de l'objet et joue les sons.
        """

    @abc.abstractmethod
    def draw(self) -> None:
        """
        Affiche sur la fenêtre `pyxel`.
        """