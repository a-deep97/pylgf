"""
Player entity for the basketball game.
"""

from __future__ import annotations

from pylgf import Entity


class Player(Entity):
    """
    Represents the player-controlled basketball character.

    Generic movement, physics, jumping, health, and collision
    functionality are provided by the framework Entity class.
    """

    def __init__(
        self,
        x: float,
        y: float,
        width: float = 40.0,
        height: float = 70.0,
    ) -> None:

        super().__init__(
            x=x,
            y=y,
            width=width,
            height=height,

            # --------------------------------------------------
            # Physics
            # --------------------------------------------------

            mass=70.0,
            use_gravity=False,

            # --------------------------------------------------
            # Movement
            # --------------------------------------------------

            move_speed=250.0,
            jump_force=500.0,

            # --------------------------------------------------
            # Health
            # --------------------------------------------------

            health=100.0,

            # --------------------------------------------------
            # Identity
            # --------------------------------------------------

            tag="player",
        )

        # ------------------------------------------------------
        # Player-specific state
        # ------------------------------------------------------

        self.on_ground = False

    # ==========================================================
    # Ground collision
    # ==========================================================

    def land(
        self,
        ground_y: float,
    ) -> None:
        """
        Place the player on the ground.

        Parameters
        ----------
        ground_y:
            Y coordinate of the ground surface.
        """

        self.y = ground_y - self.h

        # Stop downward movement.
        self.stop_vertical()

        # Allow jumping again.
        self.allow_jump()

        self.on_ground = True

    def leave_ground(self) -> None:
        """Mark the player as being airborne."""

        self.on_ground = False

    # ==========================================================
    # Jumping
    # ==========================================================

    def jump(self, gravity) -> None:
        """
        Jump using the framework's generic jump system.

        The Entity determines the jump direction from gravity.
        """

        if not self.on_ground:
            return

        super().jump(gravity)

        # Only mark airborne if the jump actually happened.
        if not self.can_jump:
            self.on_ground = False