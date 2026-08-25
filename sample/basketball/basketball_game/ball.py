"""
Basketball entity.
"""

from __future__ import annotations

from pylgf import Projectile

from .constants import BALL_SIZE


class Ball(Projectile):
    """
    Represents the basketball.

    Generic projectile physics such as velocity, acceleration,
    gravity, forces, and movement are inherited from Projectile
    and Entity.

    Basketball-specific behavior such as launching, resetting,
    and attaching to the player lives here.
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
            physics_enabled=True,

            # --------------------------------------------------
            # Identity
            # --------------------------------------------------

            tag="ball",

            # --------------------------------------------------
            # Projectile
            # --------------------------------------------------

            # The ball is not automatically moving when created.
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

        Projectile/Entity handles the actual physics.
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
        Return the ball to the player's shooting position.
        """

        self.x = float(x)
        self.y = float(y)

        self.reset_physics()

        self.in_motion = False

    # ==========================================================
    # Stop
    # ==========================================================

    def stop_motion(self) -> None:
        """
        Stop the basketball.
        """

        self.reset_physics()

        self.in_motion = False

    # ==========================================================
    # Player attachment
    # ==========================================================

    def attach_to(
        self,
        player,
    ) -> None:
        """
        Attach the ball to the player's shooting position.

        While attached, the ball has no velocity or acceleration
        and is not considered to be in motion.
        """

        self.x = player.right
        self.y = player.y + 20

        self.reset_physics()

        self.in_motion = False