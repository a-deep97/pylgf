"""
Vector mathematics used by the physics system.

Vector2 represents a two-dimensional vector and is intentionally
independent of Entity, Physics, Pygame, and the rendering system.
"""

from __future__ import annotations

import math
from dataclasses import dataclass


@dataclass
class Vector2:
    """
    Two-dimensional vector.

    Examples
    --------
    >>> v = Vector2(3, 4)
    >>> v.magnitude()
    5.0

    >>> Vector2(1, 2) + Vector2(3, 4)
    Vector2(x=4, y=6)
    """

    x: float = 0.0
    y: float = 0.0

    # ==============================================================
    # Arithmetic
    # ==============================================================

    def __add__(self, other: Vector2) -> Vector2:
        """Return the sum of two vectors."""

        if not isinstance(other, Vector2):
            return NotImplemented

        return Vector2(
            self.x + other.x,
            self.y + other.y,
        )

    def __sub__(self, other: Vector2) -> Vector2:
        """Return the difference between two vectors."""

        if not isinstance(other, Vector2):
            return NotImplemented

        return Vector2(
            self.x - other.x,
            self.y - other.y,
        )

    def __mul__(self, scalar: float) -> Vector2:
        """Multiply the vector by a scalar."""

        if not isinstance(scalar, (int, float)):
            return NotImplemented

        return Vector2(
            self.x * scalar,
            self.y * scalar,
        )

    def __rmul__(self, scalar: float) -> Vector2:
        """Support scalar * vector."""

        return self.__mul__(scalar)

    def __truediv__(self, scalar: float) -> Vector2:
        """Divide the vector by a scalar."""

        if not isinstance(scalar, (int, float)):
            return NotImplemented

        if scalar == 0:
            raise ZeroDivisionError(
                "Cannot divide a Vector2 by zero."
            )

        return Vector2(
            self.x / scalar,
            self.y / scalar,
        )

    def __neg__(self) -> Vector2:
        """Return the negated vector."""

        return Vector2(
            -self.x,
            -self.y,
        )

    # ==============================================================
    # Magnitude
    # ==============================================================

    def magnitude(self) -> float:
        """
        Return the length of the vector.

        Uses:

            sqrt(x² + y²)
        """

        return math.sqrt(
            self.x ** 2 +
            self.y ** 2
        )

    def magnitude_squared(self) -> float:
        """
        Return the squared length of the vector.

        This avoids a square-root operation and is useful when
        only relative lengths need to be compared.
        """

        return (
            self.x ** 2 +
            self.y ** 2
        )

    # ==============================================================
    # Normalization
    # ==============================================================

    def normalized(self) -> Vector2:
        """
        Return a normalized copy of the vector.

        A zero vector remains a zero vector.
        """

        magnitude = self.magnitude()

        if magnitude == 0:
            return Vector2(0.0, 0.0)

        return Vector2(
            self.x / magnitude,
            self.y / magnitude,
        )

    def normalize(self) -> None:
        """
        Normalize this vector in place.

        A zero vector remains unchanged.
        """

        magnitude = self.magnitude()

        if magnitude == 0:
            return

        self.x /= magnitude
        self.y /= magnitude

    # ==============================================================
    # Products
    # ==============================================================

    def dot(self, other: Vector2) -> float:
        """
        Return the dot product with another vector.

        Formula:

            x1*x2 + y1*y2
        """

        if not isinstance(other, Vector2):
            raise TypeError(
                "dot() requires another Vector2."
            )

        return (
            self.x * other.x +
            self.y * other.y
        )

    # ==============================================================
    # Distance
    # ==============================================================

    def distance(self, other: Vector2) -> float:
        """
        Return the distance between this vector and another vector.
        """

        if not isinstance(other, Vector2):
            raise TypeError(
                "distance() requires another Vector2."
            )

        return math.sqrt(
            (self.x - other.x) ** 2 +
            (self.y - other.y) ** 2
        )

    def distance_squared(self, other: Vector2) -> float:
        """
        Return the squared distance between two vectors.
        """

        if not isinstance(other, Vector2):
            raise TypeError(
                "distance_squared() requires another Vector2."
            )

        return (
            (self.x - other.x) ** 2 +
            (self.y - other.y) ** 2
        )

    # ==============================================================
    # Utility
    # ==============================================================

    def copy(self) -> Vector2:
        """Return an independent copy of this vector."""

        return Vector2(
            self.x,
            self.y,
        )

    def is_zero(self) -> bool:
        """Return True if both components are zero."""

        return self.x == 0 and self.y == 0

    def __iter__(self):
        """Allow unpacking: x, y = vector."""

        yield self.x
        yield self.y