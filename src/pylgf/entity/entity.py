"""
Entity — base object representing an object in a game world.

Entity contains game-state information but has no knowledge of
rendering, input, Pygame, or the Engine implementation.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Position:
    """
    Two-dimensional position.

    Coordinates are represented as floating-point values so that
    movement can be calculated using delta time.
    """

    x: float = 0.0
    y: float = 0.0


class Entity:
    """
    Base entity used by the framework.

    An Entity represents an object that exists in the game world.

    Examples:
        - Player
        - Enemy
        - Bullet
        - Platform
        - Pickup
        - NPC

    The base Entity intentionally contains only generic state.
    """

    def __init__(
        self,
        x: float = 0.0,
        y: float = 0.0,
        width: float = 0.0,
        height: float = 0.0,
    ):
        # ----------------------------------------------------------
        # Transform
        # ----------------------------------------------------------

        self.pos = Position(
            x=x,
            y=y,
        )

        self.w = width
        self.h = height

        # ----------------------------------------------------------
        # Lifecycle
        # ----------------------------------------------------------

        self.alive = True

    # ==============================================================
    # Lifecycle
    # ==============================================================

    def destroy(self) -> None:
        """
        Mark the entity for removal.

        The Engine removes entities marked as not alive after
        rendering.
        """

        self.alive = False

    # ==============================================================
    # Position helpers
    # ==============================================================

    @property
    def x(self) -> float:
        return self.pos.x

    @x.setter
    def x(self, value: float) -> None:
        self.pos.x = value

    @property
    def y(self) -> float:
        return self.pos.y

    @y.setter
    def y(self, value: float) -> None:
        self.pos.y = value

    # ==============================================================
    # Bounds
    # ==============================================================

    @property
    def left(self) -> float:
        return self.pos.x

    @property
    def right(self) -> float:
        return self.pos.x + self.w

    @property
    def top(self) -> float:
        return self.pos.y

    @property
    def bottom(self) -> float:
        return self.pos.y + self.h

    @property
    def center_x(self) -> float:
        return self.pos.x + self.w / 2

    @property
    def center_y(self) -> float:
        return self.pos.y + self.h / 2