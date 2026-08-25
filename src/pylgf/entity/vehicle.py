"""Vehicle entity for pylgf."""

from __future__ import annotations

from ..physics.vector import Vector2
from .entity import Entity


class Vehicle(Entity):
    """
    Generic controllable vehicle.

    Examples:
        - Car
        - Truck
        - Motorcycle
        - Boat
        - Spaceship
    """

    def __init__(
        self,
        x: float,
        y: float,
        width: float,
        height: float,
        *,
        mass: float = 1000.0,
        max_speed: float = 300.0,
        acceleration: float = 500.0,
        braking_force: float = 800.0,
        health: float | None = 100.0,
        use_gravity: bool = False,
        tag: str = "vehicle",
    ) -> None:

        super().__init__(
            x=x,
            y=y,
            width=width,
            height=height,

            mass=mass,
            use_gravity=use_gravity,
            physics_enabled=True,

            health=health,
            tag=tag,
        )

        self.max_speed = max_speed
        self.acceleration_force = acceleration
        self.braking_force = braking_force

        self.engine_enabled = False
        self.braking = False

    # ==========================================================
    # Engine
    # ==========================================================

    def accelerate(
        self,
        direction: float = 1.0,
    ) -> None:
        """
        Accelerate the vehicle.

        direction:
            1  -> forward
            -1 -> backward
        """

        direction = 1.0 if direction >= 0 else -1.0

        force = Vector2(
            self.acceleration_force * direction,
            0.0,
        )

        self.apply_force(force)

        self.engine_enabled = True
        self.braking = False

    def brake(self) -> None:
        """Apply braking."""

        self.braking = True

        velocity_x = self.velocity.x

        if velocity_x > 0:
            self.velocity.x = max(
                0.0,
                velocity_x - self.braking_force,
            )

        elif velocity_x < 0:
            self.velocity.x = min(
                0.0,
                velocity_x + self.braking_force,
            )

    def release_controls(self) -> None:
        """Release acceleration and braking."""

        self.engine_enabled = False
        self.braking = False

    # ==========================================================
    # Speed
    # ==========================================================

    @property
    def speed(self) -> float:
        """Return current speed."""

        return (
            self.velocity.x ** 2
            + self.velocity.y ** 2
        ) ** 0.5

    def limit_speed(self) -> None:
        """Limit velocity to max_speed."""

        current_speed = self.speed

        if current_speed <= self.max_speed:
            return

        if current_speed == 0:
            return

        scale = self.max_speed / current_speed

        self.velocity.x *= scale
        self.velocity.y *= scale

    # ==========================================================
    # Vehicle state
    # ==========================================================

    def stop_vehicle(self) -> None:
        """Immediately stop the vehicle."""

        self.stop()

        self.engine_enabled = False
        self.braking = False

    def destroy(self) -> None:
        """Destroy the vehicle."""

        self.stop_vehicle()
        self.kill()