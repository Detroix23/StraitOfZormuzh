"""
# Le détroit de Zormuzh.
src/game/interfaces.py
"""
import random

import pyxel

from game.entity import Entity
from game.states import GameState, GameplayState

class InformationPad:
    """
    # Rectangle de text `InformationPad`.
    Situé en bas de l'écran.
    """
    state: GameState

    def __init__(self, state: GameState) -> None:
        self.state = state

    def draw(self) -> None:
        """
        Affiche le text et le *tac-pad*, en fonction de l'état de jeu.
        """
        if self.state.gameplay_state == GameplayState.GAME_OVER:
            texts: list[str] = [
                "Game over...",
                "Ils ont pu s'echapper!",
                "Vous serez execute...",
            ]

            for line, text in enumerate(texts):
                pyxel.text(
                    25,
                    1 + line * 8,
                    text,
                    pyxel.COLOR_GRAY,
                )
                pyxel.text(
                    26,
                    1 + line * 8,
                    text,
                    pyxel.COLOR_WHITE,
                )
        else:
            # Colonne 1.
            texts: list[str] = [
                f"{chr(random.randint(35, 127))}lifes:{self.state.life}",
                f"{chr(random.randint(35, 127))}waves:{self.state.wave}",
            ]
            if self.state.gameplay_state == GameplayState.PAUSE:
                texts.append(f"{chr(random.randint(35, 127))}pause:{self.state.pause_time}")
            
            for line, text in enumerate(texts):
                pyxel.text(
                    4,
                    133 + line * 8,
                    text,
                    pyxel.COLOR_GREEN,
                )

            # Colonne 2.
            entities: list[Entity] = self.state.entities.get_registered()
            texts = [
                f"{hex(id(entities[len(entities) - i - 1]))[:-1]}{chr(random.randint(35, 127))}" 
                for i in range(min(3, len(entities)))
            ]
            for line, text in enumerate(texts):
                pyxel.text(
                    73,
                    133 + line * 8,
                    text,
                    pyxel.COLOR_GREEN,
                )
