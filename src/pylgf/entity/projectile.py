"""Projectile entity for pylgf."""

from __future__ import annotations

from ..physics.vector import Vector2
from .entity import Entity


class Projectile(Entity):
    """
    Generic moving projectile.

    Examples:
        - Bullet
        - Arrow
        - Rocket
        - Grenade
        - Fireball
        - Basketball
    """

    def __init__(
        self,
        x: float,
        y: float,
        width: float = 10.0,
        height: float = 10.0,
        *,
        mass: float = 1.0,
        damage: float = 0.0,
        speed: float = 0.0,
        lifetime: float | None = None,
        use_gravity: bool = False,
        physics_enabled: bool = True,
        tag: str = "projectile",
    ) -> None:

        super().__init__(
            x=x,
            y=y,
            width=width,
            height=height,

            mass=mass,
            use_gravity=use_gravity,
            physics_enabled=physics_enabled,

            tag=tag,
        )

        self.damage = max(0.0, damage)
        self.speed = max(0.0, speed)

        # None means unlimited lifetime.
        self.lifetime = lifetime

        self.age = 0.0

        self.active = False

    # ==========================================================
    # Launch
    # ==========================================================

    def launch(
        self,
        velocity_x: float,
        velocity_y: float,
    ) -> None:
        """Launch the projectile."""

        self.set_velocity(
            velocity_x,
            velocity_y,
        )

        self.active = True
        self.age = 0.0
        self.alive = True

    def launch_direction(
        self,
        direction: Vector2,
        speed: float | None = None,
    ) -> None:
        """
        Launch the projectile in a direction.

        The direction does not need to be normalized.
        """

        magnitude = (
            self.speed
            if speed is None
            else speed
        )

        length = (
            direction.x ** 2
            + direction.y ** 2
        ) ** 0.5

        if length == 0:
            return

        self.launch(
            direction.x / length * magnitude,
            direction.y / length * magnitude,
        )

    # ==========================================================
    # Update
    # ==========================================================

    def update_projectile(
        self,
        dt: float,
    ) -> None:
        """
        Update projectile-specific state.

        Physics movement itself is still handled by the
        framework Physics system.
        """

        if not self.active or not self.alive:
            return

        self.age += dt

        if (
            self.lifetime is not None
            and self.age >= self.lifetime
        ):
            self.destroy()

    # ==========================================================
    # Collision
    # ==========================================================

    def hit_target(
        self,
        target: Entity,
    ) -> None:
        """
        Damage another entity and optionally destroy the
        projectile.
        """

        if not self.active:
            return

        if not target.alive:
            return

        if self.damage > 0:
            target.take_damage(self.damage)

        self.on_hit(target)

    def on_hit(
        self,
        target: Entity,
    ) -> None:
        """
        Hook called when the projectile hits something.

        Subclasses can override this.

        Example:
            Bullet -> destroy itself
            Grenade -> explode
            Arrow -> remain embedded
        """

        self.destroy()

    # ==========================================================
    # Lifecycle
    # ==========================================================

    def destroy(self) -> None:
        """Deactivate and destroy the projectile."""

        self.active = False
        self.kill()

    def reset_projectile(
        self,
        x: float,
        y: float,
    ) -> None:
        """Reset the projectile."""

        self.x = x
        self.y = y

        self.reset_physics()

        self.age = 0.0
        self.active = False
        self.alive = True