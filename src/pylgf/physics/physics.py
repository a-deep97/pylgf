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
    Basic 2D physics system.

    Parameters
    ----------
    gravity:
        Global acceleration applied to entities.

    Example
    -------

        physics = Physics(
            gravity=Vector2(0, 980)
        )
    """

    def __init__(
        self,
        gravity: Vector2 | None = None,
    ):
        self.gravity = (
            gravity.copy()
            if gravity is not None
            else Vector2()
        )

    # ==============================================================
    # Entity setup
    # ==============================================================

    def initialize_entity(self, entity) -> None:
        """
        Add physics state to an entity if it does not already
        have one.

        This allows the framework's basic Entity to remain simple.
        """

        if not hasattr(entity, "velocity"):
            entity.velocity = Vector2()

        if not hasattr(entity, "acceleration"):
            entity.acceleration = Vector2()

        if not hasattr(entity, "use_gravity"):
            entity.use_gravity = False

        if not hasattr(entity, "mass"):
            entity.mass = 1.0

    # ==============================================================
    # Update
    # ==============================================================

    def update(
        self,
        entities: Iterable,
        dt: float,
    ) -> None:
        """
        Update physics for all entities.

        Motion is integrated using:

            velocity += acceleration * dt
            position += velocity * dt
        """

        for entity in entities:

            if not getattr(
                entity,
                "alive",
                True,
            ):
                continue

            self.initialize_entity(entity)

            # ------------------------------------------------------
            # Gravity
            # ------------------------------------------------------

            acceleration = entity.acceleration.copy()

            if entity.use_gravity:
                acceleration += self.gravity

            # ------------------------------------------------------
            # Velocity
            # ------------------------------------------------------

            entity.velocity += (
                acceleration * dt
            )

            # ------------------------------------------------------
            # Position
            # ------------------------------------------------------

            entity.pos.x += (
                entity.velocity.x * dt
            )

            entity.pos.y += (
                entity.velocity.y * dt
            )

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