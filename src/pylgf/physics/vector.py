"""
Vector mathematics used by the physics system.

This module is completely independent of Pygame.
"""

from __future__ import annotations

import math
from dataclasses import dataclass


@dataclass
class Vector2:
    """
    Two-dimensional vector.

    Used for positions, velocity, acceleration, forces, etc.
    """

    x: float = 0.0
    y: float = 0.0

    # ==============================================================
    # Basic arithmetic
    # ==============================================================

    def __add__(self, other: Vector2) -> Vector2:
        if not isinstance(other, Vector2):
            return NotImplemented

        return Vector2(
            self.x + other.x,
            self.y + other.y,
        )

    def __sub__(self, other: Vector2) -> Vector2:
        if not isinstance(other, Vector2):
            return NotImplemented

        return Vector2(
            self.x - other.x,
            self.y - other.y,
        )

    def __mul__(self, scalar: float) -> Vector2:
        return Vector2(
            self.x * scalar,
            self.y * scalar,
        )

    def __rmul__(self, scalar: float) -> Vector2:
        return self.__mul__(scalar)

    def __truediv__(self, scalar: float) -> Vector2:
        if scalar == 0:
            raise ZeroDivisionError(
                "Cannot divide a vector by zero."
            )

        return Vector2(
            self.x / scalar,
            self.y / scalar,
        )

    def __neg__(self) -> Vector2:
        return Vector2(
            -self.x,
            -self.y,
        )

    # ==============================================================
    # Vector properties
    # ==============================================================

    @property
    def magnitude(self) -> float:
        """Return the length of the vector."""

        return math.hypot(self.x, self.y)

    @property
    def magnitude_squared(self) -> float:
        """Return the squared length of the vector."""

        return self.x * self.x + self.y * self.y

    # ==============================================================
    # Vector operations
    # ==============================================================

    def normalized(self) -> Vector2:
        """
        Return a normalized copy of this vector.

        A zero vector remains a zero vector.
        """

        magnitude = self.magnitude

        if magnitude == 0:
            return Vector2()

        return self / magnitude

    def dot(self, other: Vector2) -> float:
        """
        Return the dot product of two vectors.
        """

        return (
            self.x * other.x
            + self.y * other.y
        )

    def distance_to(self, other: Vector2) -> float:
        """
        Return the distance between two vectors.
        """

        return (other - self).magnitude

    def copy(self) -> Vector2:
        """Return an independent copy."""

        return Vector2(
            self.x,
            self.y,
        )

    def zero(self) -> None:
        """Set both components to zero."""

        self.x = 0.0
        self.y = 0.0

    def __repr__(self) -> str:
        return (
            f"Vector2(x={self.x}, y={self.y})"
        )