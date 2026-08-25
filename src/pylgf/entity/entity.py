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
    Base class for every object that exists in a game.

    Entity contains only generic functionality:

        - position
        - dimensions
        - bounds
        - velocity
        - acceleration
        - mass
        - gravity participation
        - forces
        - lifecycle
        - generic interaction

    Entity should NOT contain character-specific behaviour
    such as jumping, health, running, or attacking.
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
        physics_enabled: bool = False,

        # ------------------------------------------------------
        # Identity
        # ------------------------------------------------------

        tag: str = "entity",

        # ------------------------------------------------------
        # Compatibility
        # ------------------------------------------------------

        # These are accepted temporarily so older games do not
        # immediately break. They should not be used by Entity.
        health: float | None = None,
        move_speed: float | None = None,
        jump_force: float | None = None,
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

        self.physics_enabled = bool(physics_enabled)

        self.mass = max(
            float(mass),
            0.0001,
        )

        self.velocity = Vector2(
            0.0,
            0.0,
        )

        self.acceleration = Vector2(
            0.0,
            0.0,
        )

        self.use_gravity = bool(use_gravity)

        # Direction gravity acts.

        self.gravity_direction = Vector2(
            0.0,
            1.0,
        )

        # ======================================================
        # Lifecycle
        # ======================================================

        self.alive = True

        # ======================================================
        # Identity
        # ======================================================

        self.tag = tag

    # ==========================================================
    # Position
    # ==========================================================

    @property
    def position(self) -> Position:
        """Return the entity position."""

        return Position(
            self.x,
            self.y,
        )

    @position.setter
    def position(
        self,
        value: Position,
    ) -> None:
        """Set the entity position."""

        self.x = float(value.x)
        self.y = float(value.y)

    # ==========================================================
    # Bounds
    # ==========================================================

    @property
    def left(self) -> float:
        """Left edge."""

        return self.x

    @property
    def right(self) -> float:
        """Right edge."""

        return self.x + self.w

    @property
    def top(self) -> float:
        """Top edge."""

        return self.y

    @property
    def bottom(self) -> float:
        """Bottom edge."""

        return self.y + self.h

    @property
    def center(self) -> tuple[float, float]:
        """Center point."""

        return (
            self.x + self.w / 2,
            self.y + self.h / 2,
        )

    # ==========================================================
    # Velocity
    # ==========================================================

    def set_velocity(
        self,
        x: float,
        y: float,
    ) -> None:
        """Set velocity."""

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

    # ==========================================================
    # Generic movement control
    # ==========================================================

    def stop_horizontal(self) -> None:
        """Stop horizontal velocity."""

        self.velocity.x = 0.0

    def stop_vertical(self) -> None:
        """Stop vertical velocity."""

        self.velocity.y = 0.0

    def stop(self) -> None:
        """Stop all movement."""

        self.velocity.x = 0.0
        self.velocity.y = 0.0

        self.acceleration.x = 0.0
        self.acceleration.y = 0.0

    # ==========================================================
    # Forces
    # ==========================================================

    def apply_force(
        self,
        force: Vector2,
    ) -> None:
        """
        Apply a force.

        F = ma

        Therefore:

            a = F / m
        """

        if self.mass <= 0:
            return

        self.acceleration.x += (
            force.x / self.mass
        )

        self.acceleration.y += (
            force.y / self.mass
        )

    # ==========================================================
    # Lifecycle
    # ==========================================================

    def kill(self) -> None:
        """Mark this entity as dead."""

        self.alive = False

    def revive(self) -> None:
        """Bring this entity back to life."""

        self.alive = True

    # ==========================================================
    # Interaction
    # ==========================================================

    def hit(
        self,
        target: "Entity",
        damage: float = 0.0,
    ) -> None:
        """
        Interact with another entity.

        Entity does not assume that every object has health.

        If the target supports take_damage(), it will be called.
        """

        if not target.alive:
            return

        if damage <= 0:
            return

        take_damage = getattr(
            target,
            "take_damage",
            None,
        )

        if callable(take_damage):
            take_damage(damage)

    # ==========================================================
    # Physics reset
    # ==========================================================

    def reset_physics(self) -> None:
        """Reset velocity and acceleration."""

        self.velocity.x = 0.0
        self.velocity.y = 0.0

        self.acceleration.x = 0.0
        self.acceleration.y = 0.0