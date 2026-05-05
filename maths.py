import pyxel
from typing import Final


def eq(x: float, y: float, precision: float) -> bool:
    return abs(x - y) <= precision

class Vector2D:
    """
    # `Vector2D` 2 floats (x; y).
    """
    x: float
    y: float

    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y
    
    def __str__(self) -> str:
        return f"({self.x}; {self.y})"

    def clone(self) -> 'Vector2D':
        return Vector2D(
            self.x,
            self.y,
        )

    def __add__(self, other: 'Vector2D') -> 'Vector2D':
        return Vector2D(
            self.x + other.x,
            self.y + other.y,
        )

    def __sub__(self, other: 'Vector2D') -> 'Vector2D':
        return Vector2D(
            self.x - other.x,
            self.y - other.y,
        )

    def __mul__(self, other: float) -> 'Vector2D':
        return Vector2D(
            self.x * other,
            self.y * other,
        )
    
    def __truediv__(self, other: float) -> 'Vector2D':
        return Vector2D(
            self.x / other,
            self.y / other,
        )

    def length(self) -> float:
        return pyxel.sqrt(self.x * self.x + self.y * self.y)

    def length2(self) -> float:
        """
        Longeur au carré (sans racine carrée).
        """
        return self.x * self.x + self.y * self.y
