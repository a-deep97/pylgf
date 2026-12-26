"""
Physics system.

Responsible for updating entity motion and performing basic
collision detection.

No Pygame dependency.
"""

from __future__ import annotations

from typing import Iterable

from .collision import intersects
from .vector import Vector2


class Physics:
    """
    Basic physics simulation.

    Provides velocity, acceleration, gravity, and position
    integration for game entities.
    """

    def __init__(
        self,
        gravity: Vector2 | None = None,
    ) -> None:

        self.gravity = (
            gravity.copy()
            if gravity is not None
            else Vector2(0.0, 1200.0)
        )

    def initialize_entity(self, entity) -> None:
        """
        Initialize physics state for an entity.

        Physics attributes are added dynamically so that the
        Entity class itself does not need to depend on Physics.
        """

        if not hasattr(entity, "velocity"):
            entity.velocity = Vector2()

        if not isinstance(entity.velocity, Vector2):
            entity.velocity = Vector2()

        if not hasattr(entity, "acceleration"):
            entity.acceleration = Vector2()

        if not isinstance(entity.acceleration, Vector2):
            entity.acceleration = Vector2()

        if not hasattr(entity, "use_gravity"):
            entity.use_gravity = True

    def update(
        self,
        entities,
        dt: float,
    ) -> None:
        """Update physics for all physics-enabled entities."""

        for entity in entities:

            # ------------------------------------------------------
            # Skip non-physics entities
            # ------------------------------------------------------

            if not getattr(
                entity,
                "physics_enabled",
                False,
            ):
                continue

            # ------------------------------------------------------
            # Gravity
            # ------------------------------------------------------

            if entity.use_gravity:

                entity.acceleration.x += (
                    self.gravity.x
                )

                entity.acceleration.y += (
                    self.gravity.y
                )

            # ------------------------------------------------------
            # Acceleration -> velocity
            # ------------------------------------------------------

            entity.velocity.x += (
                entity.acceleration.x * dt
            )

            entity.velocity.y += (
                entity.acceleration.y * dt
            )

            # ------------------------------------------------------
            # Velocity -> position
            # ------------------------------------------------------

            entity.x += (
                entity.velocity.x * dt
            )

            entity.y += (
                entity.velocity.y * dt
            )

            # ------------------------------------------------------
            # Reset acceleration
            # ------------------------------------------------------

            entity.acceleration.x = 0.0
            entity.acceleration.y = 0.0

    # ==============================================================
    # Forces
    # ==============================================================

    def apply_force(
        self,
        entity,
        force: Vector2,
    ) -> None:
        """
        Apply a force to an entity.

        Uses:

            acceleration = force / mass
        """

        self.initialize_entity(entity)

        if entity.mass <= 0:
            raise ValueError(
                "Entity mass must be greater than zero."
            )

        entity.acceleration += (
            force / entity.mass
        )

    # ==============================================================
    # Collision
    # ==============================================================

    def collides(
        self,
        first,
        second,
    ) -> bool:
        """
        Return True if two entities collide.
        """

        return intersects(
            first,
            second,
        )

    def collision_pairs(
        self,
        entities: Iterable,
    ) -> list[tuple]:
        """
        Return all colliding entity pairs.

        Only alive entities are considered.
        """

        entities = [
            entity
            for entity in entities
            if getattr(
                entity,
                "alive",
                True,
            )
        ]

        collisions = []

        for index, first in enumerate(entities):

            for second in entities[index + 1:]:

                if intersects(first, second):
                    collisions.append(
                        (first, second)
                    )

        return collisions