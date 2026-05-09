"""
# Le détroit de Zormuzh.
src/game/explosions.py
"""

import pyxel

from maths.vectors import Vector2D
from game.states import GameState
from game.base_effects import Effect


class Explosion(Effect):
    """
    # `Effect` ambiant général pour des `Explosion` moyennes. 
    """ 
    SPRITE_IMAGE: int = 0
    SPRITE_POSITION: tuple[int, int] = (0, 48)
    SPRITE_SIZE: tuple[int, int] = (16, 16)
    ANIMATION_LENGTH: int = 6
    SOUND_CHANNEL: int = 3
    SOUND_BIG_ID: int = 10
    SOUND_LIGHT_ID: int = 11

    def __init__(
        self,
        state: GameState,
        position: Vector2D,
        speed: int = 1,
        scale: float = 1.0,
        rotation: float = 0.0,
        life: int | None = None,
    ) -> None:
        """
        Crée l'`Effect` `Explosion`. 

        **Doit être enregistrée dans le registre d'IDs d'effets.**
        """
        super().__init__(
            state,
            position,
            speed,
            scale,
            rotation,
            life,
        )

    def update(self) -> None:
        self.animation_frame = (self.animation_frame + 1) % (self.ANIMATION_LENGTH * self.speed)
        if self.life == self.base_life:
            pyxel.play(self.SOUND_CHANNEL, (self.SOUND_LIGHT_ID
                if self.scale < 2.0
                else self.SOUND_BIG_ID
            ))
        self.life = max(0, self.life - 1)
        
        return


class Sink(Effect):
	"""
	# `Effect` du coulage `Sink` d'un bateau. 
	""" 
	SPRITE_IMAGE: int = 0
	SPRITE_POSITION: tuple[int, int] = (0, 112)
	SPRITE_SIZE: tuple[int, int] = (16, 16)
	ANIMATION_LENGTH: int = 5
	
	def __init__(
		self,
        state: GameState,
		position: Vector2D,
		speed: int = 1,
		scale: float = 1.0,
		rotation: float = 0.0,
		life: int | None = None,
	) -> None:
		"""
		Crée l'`Effect` `Explosion`. 
	
		**Doit être enregistrée dans le registre d'IDs d'effets.**
		"""
		super().__init__(
            state,
			position,
			speed,
			scale,
			rotation,
			life,
        )
	
	def update(self) -> None:
		self.life = max(0, self.life - 1)
		self.animation_frame = (self.animation_frame + 1) % (self.ANIMATION_LENGTH * self.speed)
		return
