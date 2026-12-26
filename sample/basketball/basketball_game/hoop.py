"""
Basketball hoop entity.
"""

from __future__ import annotations

from pylgf import Obstacle
from pylgf.physics.collision import Bounds

from .constants import (
    BACKBOARD_HEIGHT,
    BACKBOARD_WIDTH,
    HOOP_HEIGHT,
    HOOP_WIDTH,
)


class Hoop(Obstacle):
    """
    Represents the basketball hoop and backboard.

    The hoop is a static obstacle. It does not move,
    fall, or participate in dynamic physics.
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

            # --------------------------------------------------
            # Static obstacle
            # --------------------------------------------------

            physics_enabled=False,
            use_gravity=False,

            # --------------------------------------------------
            # Identity
            # --------------------------------------------------

            tag="hoop",
        )

        # The game handles scoring and bounces itself, so the
        # generic collision system must not block the ball here.
        self.solid = False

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
        """Left edge of the rim."""

        return self.x

    @property
    def rim_right(self) -> float:
        """Right edge of the rim."""

        return self.x + self.w

    @property
    def rim_top(self) -> float:
        """Top edge of the rim."""

        return self.y

    @property
    def rim_bottom(self) -> float:
        """Bottom edge of the rim."""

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
        """Left edge of the backboard."""

        return self.backboard_x

    @property
    def backboard_right(self) -> float:
        """Right edge of the backboard."""

        return self.backboard_x + BACKBOARD_WIDTH

    @property
    def backboard_top(self) -> float:
        """Top edge of the backboard."""

        return self.backboard_y

    @property
    def backboard_bottom(self) -> float:
        """Bottom edge of the backboard."""

        return self.backboard_y + BACKBOARD_HEIGHT

    @property
    def backboard_bounds(self) -> Bounds:
        """Return the collision bounds of the backboard."""

        return Bounds(
            left=self.backboard_left,
            top=self.backboard_top,
            right=self.backboard_right,
            bottom=self.backboard_bottom,
        )