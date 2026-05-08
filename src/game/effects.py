"""
# Le détroit de Zormuzh.
src/game/effects.py
"""
import abc

import pyxel

from maths.vectors import Vector2D
from game.constants import TRANSPARENCY

class Effect(abc.ABC):
	"""
	# `Effet` temporaire animé ou statique.
	"""
	@abc.abstractmethod
	def get_id(self) -> int:
		"""
		Get identifier, unique amongst all `Effect`.
		"""

	@abc.abstractmethod
	def set_id(self, id: int) -> None: ...

	@abc.abstractmethod
	def get_position(self) -> Vector2D:
		"""
		Retreive the effect position on the game map.
		"""

	@abc.abstractmethod
	def get_animation_frame(self) -> int:
		"""
		Retreive the effect current animation frame.
		"""

	@abc.abstractmethod
	def get_animation_length(self) -> int:
		"""
		Retreive the effect animation frame duration.
		"""

	@abc.abstractmethod
	def get_life(self) -> int:
		"""
		Retreive remaining game frames to live.
		"""

	@abc.abstractmethod
	def update(self) -> None:
		"""
		Update effect's life, frames.
		"""

	@abc.abstractmethod
	def draw(self) -> None:
		"""
		Draw the effect to the `pyxel` screen.
		"""


class Explosion(Effect):
	"""
	# `Effect` ambiant géneral pour des `Explosion` moyennes. 
	""" 
	SPRITE_IMAGE: int = 0
	SPRITE_POSITION: tuple[int, int] = (0, 48)
	SPRITE_SIZE: tuple[int, int] = (16, 16)
	ANIMATION_LENGTH: int = 6
	SOUND_CHANNEL: int = 3
	SOUND_BIG_ID: int = 10
	SOUND_LIGHT_ID: int = 11

	id: int
	position: Vector2D
	animation_frame: int
	speed: int
	scale: float
	rotation: float
	life: int

	def __init__(
		self,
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
		self.position = position
		self.animation_frame = 0
		self.speed = speed
		self.scale = scale
		self.rotation = rotation
		self.life = life if life is not None else self.ANIMATION_LENGTH * self.speed
		
	def get_id(self) -> int:
		return self.id

	def set_id(self, id: int) -> None:
		self.id = id

	def get_position(self) -> Vector2D:
		return self.position
	
	def get_animation_frame(self) -> int:
		return self.animation_frame
	
	def get_animation_length(self) -> int:
		return self.ANIMATION_LENGTH
	
	def get_life(self) -> int:
		return self.life
	
	def update(self) -> None:
		self.life = max(0, self.life - 1)
		self.animation_frame = (self.animation_frame + 1) % (self.ANIMATION_LENGTH * self.speed)
		pyxel.play(self.SOUND_CHANNEL, (self.SOUND_LIGHT_ID
			if self.scale < 2.0
			else self.SOUND_BIG_ID
		))
		return

	def draw(self) -> None:
		pyxel.blt(
			self.position.x - self.SPRITE_SIZE[0] // 2,
			self.position.y - self.SPRITE_SIZE[1] // 2,
			self.SPRITE_IMAGE,
			self.SPRITE_POSITION[0] + self.animation_frame // self.speed * self.SPRITE_SIZE[0],
			self.SPRITE_POSITION[1],
			self.SPRITE_SIZE[0],
			self.SPRITE_SIZE[1],
			colkey=TRANSPARENCY,
			scale=self.scale,
			rotate=self.rotation,
		)
		return 
