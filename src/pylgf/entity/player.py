"""Player entity for pylgf."""

from __future__ import annotations

from .character import Character


class Player(Character):
    """
    Generic player-controlled character.

    Character contains the actual physical and biological
    properties. Player represents the fact that the character
    is controlled by the user.
    """

    def __init__(
        self,
        x: float = 0.0,
        y: float = 0.0,
        width: float = 40.0,
        height: float = 70.0,

        mass: float = 70.0,
        use_gravity: bool = True,

        move_speed: float = 250.0,
        jump_force: float = 500.0,

        health: float = 100.0,

        tag: str = "player",
    ) -> None:

        super().__init__(
            x=x,
            y=y,
            width=width,
            height=height,
            mass=mass,
            use_gravity=use_gravity,
            move_speed=move_speed,
            jump_force=jump_force,
            health=health,
            tag=tag,
        )