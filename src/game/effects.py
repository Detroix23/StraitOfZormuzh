"""
# Le détroit de Zormuzh.
src/game/effects.py
"""
import abc

from maths.vectors import Vector2D
from game.scene import SceneObject


class Effect(SceneObject, abc.ABC):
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
		Retrieve the effect position on the game map.
		"""

	@abc.abstractmethod
	def get_animation_frame(self) -> int:
		"""
		Retrieve the effect current animation frame.
		"""

	@abc.abstractmethod
	def get_animation_length(self) -> int:
		"""
		Retrieve the effect animation frame duration.
		"""

	@abc.abstractmethod
	def get_life(self) -> int:
		"""
		Retrieve remaining game frames to live.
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
