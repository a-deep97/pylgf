"""Ground entity for the survival game."""

from __future__ import annotations

from pylgf import Entity

from .constants import (
    GROUND_Y,
    WINDOW_WIDTH,
    WINDOW_HEIGHT,
)


class Ground(Entity):
    """Static solid ground."""

    def __init__(self) -> None:

        super().__init__(
            x=0,
            y=GROUND_Y,
            width=WINDOW_WIDTH,
            height=WINDOW_HEIGHT - GROUND_Y,

            # Ground doesn't move.
            physics_enabled=False,

            # Ground doesn't fall.
            use_gravity=False,

            # Ground participates in collisions.
            collider=True,

            # Ground physically blocks objects.
            solid=True,

            tag="ground",
        )