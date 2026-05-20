# type: ignore
"""
# Le détroit de Zormuzh.
src/helpers/__init__.py

Code d'aide non directement lié au jeu. Cela peut être `pyxel` ou du débogage.
"""

from . import debug

if not hasattr(debug, "debugger"):
    debug.Debugger(-1)

from . import export_sprites
