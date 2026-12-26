"""Projectile entity for the survival game."""

from __future__ import annotations

from pylgf import Projectile as BaseProjectile

from .constants import (
    PROJECTILE_DAMAGE,
    PROJECTILE_SIZE,
    PROJECTILE_SPEED,
)


class Projectile(BaseProjectile):
    """Player projectile."""

    def __init__(
        self,
        x: float,
        y: float,
        direction: float,
    ) -> None:

        super().__init__(
            x=x,
            y=y,
            width=PROJECTILE_SIZE,
            height=PROJECTILE_SIZE,
        )

        self.damage = PROJECTILE_DAMAGE

        self.direction = direction

        self.use_gravity = False

        self.tag = "projectile"

        # Overlap enemies without pushing them.
        self.solid = False

        # launch() marks the projectile active, which hit_target() requires.
        self.launch(direction * PROJECTILE_SPEED, 0.0)

    def on_collision(self, other) -> None:
        if other.tag == "enemy":
            self.hit_target(other)
