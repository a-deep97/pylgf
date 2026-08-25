"""Generic obstacle entity for pylgf."""

from __future__ import annotations

from .entity import Entity


class Obstacle(Entity):
    """
    Generic environmental obstacle.

    Examples
    --------
    - wall
    - rock
    - barrier
    - crate
    - destructible object
    """

    def __init__(
        self,
        x: float = 0.0,
        y: float = 0.0,
        width: float = 40.0,
        height: float = 40.0,

        # ------------------------------------------------------
        # Physics
        # ------------------------------------------------------

        mass: float = 1.0,
        physics_enabled: bool = True,

        # Obstacles are normally not affected by gravity.

        use_gravity: bool = False,

        # ------------------------------------------------------
        # Collision
        # ------------------------------------------------------

        solid: bool = True,
        static: bool = True,

        # ------------------------------------------------------
        # Damage
        # ------------------------------------------------------

        damage_on_contact: float = 0.0,

        # ------------------------------------------------------
        # Destructibility
        # ------------------------------------------------------

        destructible: bool = False,
        health: float | None = None,

        # ------------------------------------------------------
        # Identity
        # ------------------------------------------------------

        tag: str = "obstacle",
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

        # ======================================================
        # Collision
        # ======================================================

        self.solid = solid
        self.static = static

        # ======================================================
        # Contact damage
        # ======================================================

        self.damage_on_contact = max(
            0.0,
            float(damage_on_contact),
        )

        # ======================================================
        # Destruction
        # ======================================================

        self.destructible = destructible

        if destructible:

            if health is None:
                health = 100.0

            self.max_health = float(health)
            self.health = self.max_health

        else:

            self.max_health = 0.0
            self.health = 0.0

        # ======================================================
        # State
        # ======================================================

        self.destroyed = False

        # ======================================================
        # Spawn position
        # ======================================================

        self.spawn_x = self.x
        self.spawn_y = self.y

    # ==========================================================
    # Collision
    # ==========================================================

    def on_collision(
        self,
        other: Entity,
    ) -> None:
        """
        Handle collision with another entity.

        Subclasses can override this.
        """

        if not self.alive:
            return

        if other is None:
            return

        if self.damage_on_contact > 0:

            if hasattr(other, "take_damage"):

                other.take_damage(
                    self.damage_on_contact
                )

    # ==========================================================
    # Damage
    # ==========================================================

    def take_damage(
        self,
        amount: float,
    ) -> None:
        """
        Damage the obstacle if it is destructible.
        """

        if not self.destructible:
            return

        if amount <= 0:
            return

        self.health -= amount

        if self.health <= 0:

            self.health = 0

            self.destroy()

    # ==========================================================
    # Destruction
    # ==========================================================

    def destroy(self) -> None:
        """Destroy the obstacle."""

        if self.destroyed:
            return

        self.destroyed = True
        self.solid = False

        self.kill()

    # ==========================================================
    # Repair
    # ==========================================================

    def repair(
        self,
        amount: float,
    ) -> None:
        """Repair a destructible obstacle."""

        if not self.destructible:
            return

        if amount <= 0:
            return

        self.health = min(
            self.max_health,
            self.health + amount,
        )

        if self.health > 0:

            self.destroyed = False
            self.alive = True
            self.solid = True

    # ==========================================================
    # Reset
    # ==========================================================

    def reset(self) -> None:
        """Restore obstacle to its original state."""

        self.x = self.spawn_x
        self.y = self.spawn_y

        self.alive = True
        self.destroyed = False

        self.solid = True

        if self.destructible:
            self.health = self.max_health

        self.reset_physics()