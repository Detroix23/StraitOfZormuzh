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

    **Descendance**:
    - `Entity`;
    - `App`;
    - `InformationPad`.
    """
    
    @abc.abstractmethod
    def update(self) -> None:
        """
        Mets-à-jour la logique de l'objet et joue les sons.
        
        **Doit être implémenté.**
        """
        raise NotImplementedError(f"(X) scene.SceneObject.update() Base method not implemented.")

    @abc.abstractmethod
    def draw(self) -> None:
        """
        Affiche sur la fenêtre `pyxel`.

        **Doit être implémenté.**
        """
        raise NotImplementedError(f"(X) scene.SceneObject.draw() Base method not implemented.")
        