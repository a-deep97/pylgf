"""
Basketball entity.
"""

from __future__ import annotations

from pylgf import Entity

from .constants import BALL_SIZE


class Ball(Entity):
    """
    Represents the basketball.

    Physics, velocity, forces, gravity, collision bounds,
    and lifecycle behavior are inherited from Entity.
    """

    def __init__(
        self,
        x: float,
        y: float,
    ) -> None:

        super().__init__(
            x=x,
            y=y,
            width=BALL_SIZE,
            height=BALL_SIZE,

            # --------------------------------------------------
            # Physics
            # --------------------------------------------------

            mass=0.62,
            use_gravity=True,

            # --------------------------------------------------
            # Identity
            # --------------------------------------------------

            tag="ball",

            # Ball does not need health.
            health=None,
        )

        self.in_motion = False

    # ==========================================================
    # Shooting
    # ==========================================================

    def launch(
        self,
        velocity_x: float,
        velocity_y: float,
    ) -> None:
        """
        Launch the basketball.

        Uses Entity's generic velocity functionality.
        """

        self.set_velocity(
            velocity_x,
            velocity_y,
        )

        self.in_motion = True

    # ==========================================================
    # Reset
    # ==========================================================

    def reset(
        self,
        x: float,
        y: float,
    ) -> None:
        """
        Return the ball to its starting position.
        """

        self.x = x
        self.y = y

        self.stop()

        self.in_motion = False

    # ==========================================================
    # State
    # ==========================================================

    def stop_motion(self) -> None:
        """Stop the ball and mark it as stationary."""

        self.stop()
        self.in_motion = False

    # ==========================================================
    # Geometry
    # ==========================================================

    @property
    def center(self) -> tuple[float, float]:
        """Return the center point of the ball."""

        return (
            self.x + self.w / 2,
            self.y + self.h / 2,
        )

    # ==========================================================
    # Parent
    # ==========================================================

    def attach_to(self, player) -> None:
        """Attach the ball to the player's shooting position."""

        self.x = player.right
        self.y = player.y + 20

        self.velocity.x = 0.0
        self.velocity.y = 0.0
        self.acceleration.x = 0.0
        self.acceleration.y = 0.0

        self.in_motion = False