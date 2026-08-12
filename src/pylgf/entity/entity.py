"""Base entity for pylgf."""

from __future__ import annotations

from dataclasses import dataclass

from ..physics.vector import Vector2


@dataclass
class Position:
    """2D position."""

    x: float
    y: float


class Entity:
    """
    Base object for all game entities.

    Entities can optionally participate in the physics system.
    """

    def __init__(
        self,
        x: float = 0.0,
        y: float = 0.0,
        width: float = 0.0,
        height: float = 0.0,

        # ------------------------------------------------------
        # Physics
        # ------------------------------------------------------

        mass: float = 1.0,
        use_gravity: bool = False,
        physics_enabled: bool = True,

        # ------------------------------------------------------
        # Movement
        # ------------------------------------------------------

        move_speed: float = 0.0,
        jump_force: float = 0.0,

        # ------------------------------------------------------
        # Health
        # ------------------------------------------------------

        health: float | None = None,

        # ------------------------------------------------------
        # Identity
        # ------------------------------------------------------

        tag: str = "entity",
    ) -> None:

        # ======================================================
        # Transform
        # ======================================================

        self.x = float(x)
        self.y = float(y)

        self.w = float(width)
        self.h = float(height)

        # ======================================================
        # Physics
        # ======================================================

        self.physics_enabled = physics_enabled

        self.mass = float(mass)

        self.velocity = Vector2(0.0, 0.0)
        self.acceleration = Vector2(0.0, 0.0)

        self.use_gravity = use_gravity

        # ======================================================
        # Movement
        # ======================================================

        self.move_speed = float(move_speed)
        self.jump_force = float(jump_force)

        # Direction gravity acts in.
        #
        # Default:
        #     down = +Y
        #
        # This allows jump() to work with different
        # gravity directions later.

        self.gravity_direction = Vector2(0.0, 1.0)

        self.on_ground = False

        # ======================================================
        # Health
        # ======================================================

        self.max_health = (
            float(health)
            if health is not None
            else 0.0
        )

        self.health = self.max_health

        # ======================================================
        # State
        # ======================================================

        self.alive = True
        self.tag = tag

    # ==========================================================
    # Position
    # ==========================================================

    @property
    def position(self) -> Position:
        """Return entity position."""

        return Position(
            self.x,
            self.y,
        )

    @position.setter
    def position(
        self,
        value: Position,
    ) -> None:
        """Set entity position."""

        self.x = float(value.x)
        self.y = float(value.y)

    # ==========================================================
    # Bounds
    # ==========================================================

    @property
    def left(self) -> float:
        return self.x

    @property
    def right(self) -> float:
        return self.x + self.w

    @property
    def top(self) -> float:
        return self.y

    @property
    def bottom(self) -> float:
        return self.y + self.h

    @property
    def center(self) -> tuple[float, float]:
        return (
            self.x + self.w / 2,
            self.y + self.h / 2,
        )

    # ==========================================================
    # Movement
    # ==========================================================

    def move_left(self) -> None:
        """Move left."""

        self.velocity.x = -self.move_speed

    def move_right(self) -> None:
        """Move right."""

        self.velocity.x = self.move_speed

    def stop_horizontal(self) -> None:
        """Stop horizontal movement."""

        self.velocity.x = 0.0

    def move_up(self) -> None:
        """Move upward."""

        self.velocity.y = -self.move_speed

    def move_down(self) -> None:
        """Move downward."""

        self.velocity.y = self.move_speed

    def stop_vertical(self) -> None:
        """Stop vertical movement."""

        self.velocity.y = 0.0

    def stop(self) -> None:
        """Stop all movement."""

        self.velocity.x = 0.0
        self.velocity.y = 0.0

    # ==========================================================
    # Forces
    # ==========================================================

    def apply_force(
        self,
        force: Vector2,
    ) -> None:
        """
        Apply a force to the entity.

        F = ma

        Therefore:

            a = F / m
        """

        if self.mass <= 0:
            return

        self.acceleration.x += force.x / self.mass
        self.acceleration.y += force.y / self.mass

    # ==========================================================
    # Jump
    # ==========================================================

    def jump(
        self,
        force: float | None = None,
    ) -> None:
        """
        Jump in the direction opposite to gravity.

        The entity itself doesn't need to know whether gravity
        is vertical or horizontal.
        """

        if not self.on_ground:
            return

        jump_force = (
            self.jump_force
            if force is None
            else force
        )

        direction = self.gravity_direction

        self.velocity.x -= direction.x * jump_force
        self.velocity.y -= direction.y * jump_force

        self.on_ground = False

    # ==========================================================
    # Damage / Health
    # ==========================================================

    def take_damage(
        self,
        amount: float,
    ) -> None:
        """Apply damage to the entity."""

        if amount <= 0:
            return

        self.health -= amount

        if self.health <= 0:
            self.health = 0
            self.kill()

    def heal(
        self,
        amount: float,
    ) -> None:
        """Restore health."""

        if amount <= 0:
            return

        self.health = min(
            self.health + amount,
            self.max_health,
        )

    def kill(self) -> None:
        """Destroy this entity."""

        self.alive = False

    # ==========================================================
    # Collision interaction
    # ==========================================================

    def hit(
        self,
        target: "Entity",
        damage: float = 0.0,
    ) -> None:
        """
        Interact with another entity.

        Useful for bullets, enemies, projectiles, etc.
        """

        if not target.alive:
            return

        if damage > 0:
            target.take_damage(damage)

    # ==========================================================
    # Reset
    # ==========================================================

    def reset_physics(self) -> None:
        """Reset velocity and acceleration."""

        self.velocity.x = 0.0
        self.velocity.y = 0.0

        self.acceleration.x = 0.0
        self.acceleration.y = 0.0


    def set_velocity(
        self,
        x: float,
        y: float,
    ) -> None:
        """Set the entity's velocity."""

        self.velocity.x = float(x)
        self.velocity.y = float(y)


    def set_velocity_x(
        self,
        x: float,
    ) -> None:
        """Set horizontal velocity."""

        self.velocity.x = float(x)


    def set_velocity_y(
        self,
        y: float,
    ) -> None:
        """Set vertical velocity."""

        self.velocity.y = float(y)


    def stop_horizontal(self) -> None:
        """Stop horizontal movement."""

        self.velocity.x = 0.0


    def stop_vertical(self) -> None:
        """Stop vertical movement."""

        self.velocity.y = 0.0


    def stop(self) -> None:
        """Stop all movement."""

        self.velocity.x = 0.0
        self.velocity.y = 0.0

        self.acceleration.x = 0.0
        self.acceleration.y = 0.0