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
	# 'Effect' ambiant géneral pour des `Explosion` moyennes. 
	""" 
	SPRITE_IMAGE: int = 0
	SPRITE_POSITION: tuple[int, int] = (0, 48)
	SPRITE_SIZE: tuple[int, int] = (16, 16)

	id: int
	position: Vector2D
	animation_length: int
	animation_frame: int
	life: int
	scale: float

	def __init__(
		self,
		position: Vector2D,
		animation_length: int,
		scale: float = 1.0,
		life: int | None = None,
	) -> None:
		self.position = position
		self.animation_length = animation_length
		self.animation_frame = 0
		self.life = life if life is not None else animation_length
		
	def get_position(self) -> Vector2D:
		return self.position
	
	def get_animation_frame(self) -> int:
		return self.animation_frame
	
	def get_animation_length(self) -> int:
		return self.animation_length
	
	def get_life(self) -> int:
		return self.life
	
	def update(self) -> None:
		self.life = max(0, self.life - 1)
		self.animation_frame = (self.animation_frame + 1) % self.animation_length
		return

	def draw(self) -> None:
		pyxel.blt(
			self.position.x - self.SPRITE_SIZE[0] // 2,
			self.position.y - self.SPRITE_SIZE[1] // 2,
			self.SPRITE_IMAGE,
			self.SPRITE_POSITION[0] + self.animation_frame * self.SPRITE_SIZE[0],
			self.SPRITE_POSITION[1],
			self.SPRITE_SIZE[0],
			self.SPRITE_SIZE[1],
			colkey=TRANSPARENCY,
		)
		return 
