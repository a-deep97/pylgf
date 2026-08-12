"""
Basketball hoop entity.
"""

from __future__ import annotations

from pylgf import Entity
from pylgf.physics.collision import Bounds

from .constants import (
    BACKBOARD_HEIGHT,
    BACKBOARD_WIDTH,
    HOOP_HEIGHT,
    HOOP_WIDTH,
)


class Hoop(Entity):
    """
    Represents the basketball hoop and backboard.

    The hoop is a static entity. It does not move or
    participate in dynamic physics.
    """

    def __init__(
        self,
        x: float,
        y: float,
    ) -> None:

        super().__init__(
            x=x,
            y=y,
            width=HOOP_WIDTH,
            height=HOOP_HEIGHT,

            # Static object.
            use_gravity=False,

            tag="hoop",
        )

        # ------------------------------------------------------
        # Backboard
        # ------------------------------------------------------

        self.backboard_x = (
            x + HOOP_WIDTH - BACKBOARD_WIDTH
        )

        self.backboard_y = (
            y - BACKBOARD_HEIGHT
        )

    # ==========================================================
    # Rim
    # ==========================================================

    @property
    def rim_left(self) -> float:
        return self.x

    @property
    def rim_right(self) -> float:
        return self.x + self.w

    @property
    def rim_top(self) -> float:
        return self.y

    @property
    def rim_bottom(self) -> float:
        return self.y + self.h

    @property
    def rim_bounds(self) -> Bounds:
        """Return the collision bounds of the rim."""

        return Bounds(
            left=self.rim_left,
            top=self.rim_top,
            right=self.rim_right,
            bottom=self.rim_bottom,
        )

    # ==========================================================
    # Backboard
    # ==========================================================

    @property
    def backboard_left(self) -> float:
        return self.backboard_x

    @property
    def backboard_right(self) -> float:
        return (
            self.backboard_x +
            BACKBOARD_WIDTH
        )

    @property
    def backboard_top(self) -> float:
        return self.backboard_y

    @property
    def backboard_bottom(self) -> float:
        return (
            self.backboard_y +
            BACKBOARD_HEIGHT
        )

    @property
    def backboard_bounds(self) -> Bounds:
        """Return the collision bounds of the backboard."""

        return Bounds(
            left=self.backboard_left,
            top=self.backboard_top,
            right=self.backboard_right,
            bottom=self.backboard_bottom,
        )