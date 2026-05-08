"""
# Le détroit de Zormuzh.
src/game/floats.py

Gestion, comparaison des nombres à part décimale flottante.
"""

def eq(x: float, y: float, precision: float) -> bool:
    """
    Compare l'égalité entre 2 `float`s `x` `y` avec une `precision` donnée.
    """
    return abs(x - y) <= precision
