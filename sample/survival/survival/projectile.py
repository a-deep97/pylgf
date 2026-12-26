"""Projectile entity for the survival game."""

from __future__ import annotations

from pylgf import Projectile as BaseProjectile

from .constants import (
    PROJECTILE_DAMAGE,
    PROJECTILE_SIZE,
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

        self.set_velocity(
            direction * 700.0,
            0.0,
        )

    def hit_target(
        self,
        target,
    ) -> None:
        """Damage a target and destroy the projectile."""

        if not target.alive:
            self.kill()
            return

        target.take_damage(
            self.damage,
        )

        self.kill()