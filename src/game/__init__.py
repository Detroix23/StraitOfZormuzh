# type: ignore
"""
# Le détroit de Zormuzh.
Tower defense.

> (!) Toute ressemblance à quelque évènement, personnes, organisations, serait purement fortuite.

src/game/__init__.py

Le sous-module `game` héberge la base du jeu: logique et interface.
"""

from . import debug

if not hasattr(debug, "debugger"):
    debug.Debugger(-1)

from . import (
    constants, scene, ids, states, entity, 
    base_effects, base_towers, base_shots, base_ships, app, inputs,
    drone_tower,
)
