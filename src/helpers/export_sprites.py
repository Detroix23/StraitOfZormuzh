"""
# Le détroit de Zormuzh.
src/helpers/export_sprites.py
"""
import pyxel

def image(
    id: int, 
    position: tuple[int, int], 
    size: tuple[int, int]
) -> None:
    """
    Export `pyxel` sprite at `position` with `size` in image `id`.
    """
    for y in range(position[1], position[1] + size[1]):
        line: list[str] = []
        for x in range(position[0], position[0] + size[0]):
            color = str(pyxel.images[id].pget(x, y))
            line.append(color + " " * max(0, 2 - len(color)))
        print(" ".join(line))

    return
