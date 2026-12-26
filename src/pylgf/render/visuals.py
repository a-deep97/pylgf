"""
Visual descriptions that can be attached to entities.

No Pygame imports: these are plain data, and renderers decide how to draw them.
"""

from __future__ import annotations

from dataclasses import dataclass
from os import PathLike


class Visual:
    """Base class for anything that describes how an entity looks."""


@dataclass
class Sprite(Visual):
    """
    A static image, scaled to the entity's width and height.

    The offsets move the image relative to the entity's top-left corner.
    """

    path: str | PathLike[str]
    offset_x: float = 0.0
    offset_y: float = 0.0
    flip_x: bool = False
