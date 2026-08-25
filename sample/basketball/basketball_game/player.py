"""
Basketball player entity.
"""

from __future__ import annotations

from pylgf import Player as BasePlayer


class Player(BasePlayer):
    """
    Basketball-specific player.

    Generic player functionality such as:
        - movement
        - running
        - jumping
        - gravity
        - health
        - damage
        - healing
        - alive/dead state
        - physics

    is inherited from pylgf.Player.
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
        )

        # ------------------------------------------------------
        # Basketball-specific configuration
        # ------------------------------------------------------

        self.move_speed = 250.0

        self.jump_force = 500.0

        # The basketball player is controlled directly by
        # the game and should remain on the floor.
        self.use_gravity = False

        self.on_ground = True

    # ==========================================================
    # Ground
    # ==========================================================

    def land(
        self,
        ground_y: float,
    ) -> None:
        """
        Place the player on the basketball court floor.
        """

        self.y = ground_y - self.h

        self.stop_vertical()

        self.on_ground = True

    def leave_ground(self) -> None:
        """Mark the player as airborne."""

        self.on_ground = False