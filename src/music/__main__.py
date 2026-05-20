"""
# Le détroit de Zormuzh.
src/music/__main__.py

Point d'entrée pour les tests du sous-module `music`.
"""
import pyxel

class TestAppMusic:
    """
    # `TestAppMusic` du sous-module `music`.
    """
    def __init__(self) -> None:
        """
        Instancie `TestAppMusic`, initialise et lance `pyxel`.
        """
        pyxel.init(
            128,
            128,
            "Détroit de Zormuzh © par le Samossad. MUSIQUE.",
        )

        pyxel.run(self.update, self.draw)

    def update(self) -> None:

        return
    
    def draw(self) -> None:
        return
    
    
def main() -> None:
    TestAppMusic()

main()
