"""Base entity for pylgf."""

from __future__ import annotations

from dataclasses import dataclass

from ..audio.sound import Sound
from ..physics.vector import Vector2
from ..render.visuals import Visual


@dataclass
class Position:
    """2D position."""

    x: float
    y: float


class Entity:
    """
    Base class for every object that exists in a game.

    Entity contains generic functionality:

        - position
        - dimensions
        - bounds
        - velocity
        - acceleration
        - mass
        - gravity
        - forces
        - collision participation
        - lifecycle
        - generic interaction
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
        # Collision
        # ------------------------------------------------------

        collider: bool = True,
        solid: bool = True,

        # ------------------------------------------------------
        # Identity
        # ------------------------------------------------------

        tag: str = "entity",

        # ------------------------------------------------------
        # Compatibility
        # ------------------------------------------------------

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

        self.physics_enabled = bool(
            physics_enabled
        )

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

        self.use_gravity = bool(
            use_gravity
        )

        self.gravity_direction = Vector2(
            0.0,
            1.0,
        )

        # ======================================================
        # Collision
        # ======================================================

        # Whether this entity participates in
        # collision detection.
        self.collider = bool(collider)

        # Whether this entity physically blocks
        # other entities.
        self.solid = bool(solid)

        # ======================================================
        # Lifecycle
        # ======================================================

        self.alive = True

        # ======================================================
        # Identity
        # ======================================================

        self.tag = tag

        # How the entity looks. None draws a plain rectangle.
        self.visual: Visual | None = None

        # Sounds this entity can make, keyed by event name.
        self.sounds: dict[str, Sound] = {}
        self._pending_sounds: list[Sound] = []

        # ======================================================
        # Compatibility
        # ======================================================

        # These remain here temporarily so older games
        # do not immediately break.

        self.health = (
            float(health)
            if health is not None
            else 0.0
        )

        self.max_health = self.health

        self.move_speed = (
            float(move_speed)
            if move_speed is not None
            else 0.0
        )

        self.jump_force = (
            float(jump_force)
            if jump_force is not None
            else 0.0
        )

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
        self.velocity.x = -self.move_speed

    def move_right(self) -> None:
        self.velocity.x = self.move_speed

    def move_up(self) -> None:
        self.velocity.y = -self.move_speed

    def move_down(self) -> None:
        self.velocity.y = self.move_speed

    def stop_horizontal(self) -> None:
        self.velocity.x = 0.0

    def stop_vertical(self) -> None:
        self.velocity.y = 0.0

    def stop(self) -> None:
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
        """Apply a force."""

        if self.mass <= 0:
            return

        self.acceleration.x += (
            force.x / self.mass
        )

        self.acceleration.y += (
            force.y / self.mass
        )

    # ==========================================================
    # Collision
    # ==========================================================

    def on_collision(
        self,
        other: "Entity",
    ) -> None:
        """
        Called when this entity collides with another entity.

        Subclasses can override this method.

        The base Entity intentionally does nothing.
        """

        pass

    # ==========================================================
    # Interaction
    # ==========================================================

    def hit(
        self,
        target: "Entity",
        damage: float = 0.0,
    ) -> None:
        """Interact with another entity."""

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
    # Lifecycle
    # ==========================================================

    def kill(self) -> None:
        self.alive = False

    def revive(self) -> None:
        self.alive = True

    # ==========================================================
    # Health compatibility
    # ==========================================================

    def take_damage(
        self,
        amount: float,
    ) -> None:
        """Reduce health if this entity has health."""

        if amount <= 0:
            return

        if self.max_health <= 0:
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

        if self.max_health <= 0:
            return

        self.health = min(
            self.health + amount,
            self.max_health,
        )

    # ==========================================================
    # Physics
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
        """Set velocity."""

        self.velocity.x = float(x)
        self.velocity.y = float(y)

    def set_velocity_x(
        self,
        x: float,
    ) -> None:
        self.velocity.x = float(x)

    def set_velocity_y(
        self,
        y: float,
    ) -> None:
        self.velocity.y = float(y)

    # ==========================================================
    # Sound
    # ==========================================================

    def play_sound(self, event: str) -> None:
        """
        Ask for this entity's sound for ``event`` to be played.

        The engine plays it this frame. An unknown event raises KeyError.
        """

        self._pending_sounds.append(self.sounds[event])

    def take_pending_sounds(self) -> list[Sound]:
        """Return the requested sounds and clear the queue."""

        pending, self._pending_sounds = self._pending_sounds, []
        return pending
