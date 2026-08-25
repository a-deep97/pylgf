"""Weapon entity for pylgf."""

from __future__ import annotations

from typing import TYPE_CHECKING

from ..physics.vector import Vector2
from .entity import Entity

if TYPE_CHECKING:
    from .projectile import Projectile


class Weapon(Entity):
    """
    Generic weapon entity.

    A weapon is responsible for producing/firing projectiles.

    Examples:
        - Pistol
        - Rifle
        - Shotgun
        - Bow
        - Rocket launcher
    """

    def __init__(
        self,
        x: float = 0.0,
        y: float = 0.0,
        *,
        damage: float = 10.0,
        fire_rate: float = 0.25,
        projectile_speed: float = 500.0,
        ammo: int | None = None,
        magazine_size: int | None = None,
        automatic: bool = False,
        tag: str = "weapon",
    ) -> None:

        super().__init__(
            x=x,
            y=y,
            width=0.0,
            height=0.0,

            physics_enabled=False,
            use_gravity=False,

            tag=tag,
        )

        self.damage = max(0.0, damage)
        self.fire_rate = max(0.0, fire_rate)
        self.projectile_speed = max(
            0.0,
            projectile_speed,
        )

        self.ammo = ammo
        self.magazine_size = magazine_size

        self.automatic = automatic

        self.cooldown = 0.0

        self.owner: Entity | None = None

    # ==========================================================
    # Weapon state
    # ==========================================================

    @property
    def ready(self) -> bool:
        """Return whether the weapon can fire."""

        return (
            self.cooldown <= 0.0
            and (
                self.ammo is None
                or self.ammo > 0
            )
        )

    def update_weapon(
        self,
        dt: float,
    ) -> None:
        """Update weapon cooldown."""

        if self.cooldown > 0:
            self.cooldown = max(
                0.0,
                self.cooldown - dt,
            )

    # ==========================================================
    # Ammo
    # ==========================================================

    def reload(
        self,
        amount: int | None = None,
    ) -> None:
        """Reload the weapon."""

        if self.magazine_size is None:
            return

        if amount is None:
            amount = self.magazine_size

        if self.ammo is None:
            self.ammo = 0

        self.ammo = min(
            self.ammo + amount,
            self.magazine_size,
        )

    # ==========================================================
    # Firing
    # ==========================================================

    def can_fire(self) -> bool:
        """Return whether the weapon can currently fire."""

        return self.ready

    def fire(
        self,
        direction: Vector2,
    ) -> "Projectile | None":
        """
        Fire the weapon.

        Subclasses should normally override this method to
        create a specific Projectile instance.
        """

        if not self.can_fire():
            return None

        if (
            direction.x == 0
            and direction.y == 0
        ):
            return None

        projectile = self.create_projectile()

        if projectile is None:
            return None

        projectile.damage = self.damage

        projectile.launch_direction(
            direction,
            self.projectile_speed,
        )

        self.cooldown = self.fire_rate

        if self.ammo is not None:
            self.ammo = max(
                0,
                self.ammo - 1,
            )

        return projectile

    # ==========================================================
    # Projectile creation
    # ==========================================================

    def create_projectile(
        self,
    ) -> "Projectile | None":
        """
        Create a projectile.

        Base implementation returns None.

        A concrete weapon should override this.

        Example:

            class Pistol(Weapon):

                def create_projectile(self):
                    return Bullet(...)
        """

        return None

    # ==========================================================
    # Ownership
    # ==========================================================

    def set_owner(
        self,
        owner: Entity | None,
    ) -> None:
        """Set the entity holding this weapon."""

        self.owner = owner