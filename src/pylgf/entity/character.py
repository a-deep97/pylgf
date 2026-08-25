"""Character entity for pylgf."""

from __future__ import annotations

from .entity import Entity


class Character(Entity):
    """
    Base class for living, controllable or AI-driven characters.

    Provides generic character behaviour:

        - movement
        - jumping
        - gravity-aware movement
        - health
        - damage
        - healing
        - death
        - revival
        - facing direction
    """

    def __init__(
        self,
        x: float = 0.0,
        y: float = 0.0,
        width: float = 40.0,
        height: float = 70.0,

        # ------------------------------------------------------
        # Physics
        # ------------------------------------------------------

        mass: float = 70.0,
        use_gravity: bool = True,

        # ------------------------------------------------------
        # Movement
        # ------------------------------------------------------

        move_speed: float = 250.0,
        jump_force: float = 500.0,

        # ------------------------------------------------------
        # Health
        # ------------------------------------------------------

        health: float = 100.0,

        # ------------------------------------------------------
        # Identity
        # ------------------------------------------------------

        tag: str = "character",
    ) -> None:

        super().__init__(
            x=x,
            y=y,
            width=width,
            height=height,
            mass=mass,
            use_gravity=use_gravity,
            physics_enabled=True,
            tag=tag,
        )

        # ======================================================
        # Movement
        # ======================================================

        self.move_speed = float(move_speed)

        self.jump_force = float(jump_force)

        # ======================================================
        # Ground state
        # ======================================================

        self.on_ground = False

        # ======================================================
        # Facing
        # ======================================================

        self.facing = 1

        # ======================================================
        # Health
        # ======================================================

        self.max_health = max(
            float(health),
            0.0,
        )

        self.health = self.max_health

    # ==========================================================
    # Movement
    # ==========================================================

    def move_left(self) -> None:
        """Move left."""

        if not self.alive:
            return

        self.velocity.x = -self.move_speed
        self.facing = -1

    def move_right(self) -> None:
        """Move right."""

        if not self.alive:
            return

        self.velocity.x = self.move_speed
        self.facing = 1

    def stop_horizontal(self) -> None:
        """Stop horizontal movement."""

        self.velocity.x = 0.0

    # ==========================================================
    # Jump
    # ==========================================================

    def jump(
        self,
        force: float | None = None,
    ) -> None:
        """
        Jump opposite to gravity.

        Normal gravity:

            gravity_direction = (0, 1)

        therefore:

            jump_direction = (0, -1)
        """

        if not self.alive:
            return

        if not self.on_ground:
            return

        jump_force = (
            self.jump_force
            if force is None
            else float(force)
        )

        direction = self.gravity_direction

        self.velocity.x -= (
            direction.x * jump_force
        )

        self.velocity.y -= (
            direction.y * jump_force
        )

        self.on_ground = False

    # ==========================================================
    # Ground
    # ==========================================================

    def land(
        self,
        ground_y: float,
    ) -> None:
        """
        Place character on horizontal ground.
        """

        self.y = ground_y - self.h

        self.stop_vertical()

        self.on_ground = True

    # ==========================================================
    # Health
    # ==========================================================

    def take_damage(
        self,
        amount: float,
    ) -> None:
        """Reduce health."""

        if not self.alive:
            return

        if amount <= 0:
            return

        self.health -= float(amount)

        if self.health <= 0:
            self.health = 0.0
            self.kill()

    def heal(
        self,
        amount: float,
    ) -> None:
        """Restore health."""

        if not self.alive:
            return

        if amount <= 0:
            return

        self.health = min(
            self.health + float(amount),
            self.max_health,
        )

    # ==========================================================
    # Health state
    # ==========================================================

    @property
    def health_percentage(self) -> float:
        """Return health as 0.0 to 1.0."""

        if self.max_health <= 0:
            return 0.0

        return self.health / self.max_health

    @property
    def is_dead(self) -> bool:
        """Return whether the character is dead."""

        return not self.alive

    # ==========================================================
    # Lifecycle
    # ==========================================================

    def kill(self) -> None:
        """Kill the character."""

        super().kill()

        self.stop()

    def revive(
        self,
        health: float | None = None,
    ) -> None:
        """Revive the character."""

        self.alive = True

        if health is None:
            self.health = self.max_health
        else:
            self.health = min(
                float(health),
                self.max_health,
            )

    def reset_character(self) -> None:
        """Reset character state."""

        self.alive = True

        self.health = self.max_health

        self.on_ground = False

        self.facing = 1

        self.reset_physics()