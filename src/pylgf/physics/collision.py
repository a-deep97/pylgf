"""
Collision detection utilities.

The initial implementation uses axis-aligned bounding boxes (AABB).

No Pygame dependency.
"""

from __future__ import annotations

from dataclasses import dataclass

from .vector import Vector2


@dataclass(frozen=True)
class Bounds:
    """
    Axis-aligned rectangular bounds.
    """

    x: float
    y: float
    width: float
    height: float

    @property
    def left(self) -> float:
        return self.x

    @property
    def right(self) -> float:
        return self.x + self.width

    @property
    def top(self) -> float:
        return self.y

    @property
    def bottom(self) -> float:
        return self.y + self.height

    @property
    def center(self) -> Vector2:
        return Vector2(
            self.x + self.width / 2,
            self.y + self.height / 2,
        )


def get_bounds(entity) -> Bounds:
    """
    Create collision bounds from an Entity.

    The entity is expected to provide:

        entity.pos.x
        entity.pos.y
        entity.w
        entity.h
    """

    return Bounds(
        x=entity.pos.x,
        y=entity.pos.y,
        width=entity.w,
        height=entity.h,
    )


def intersects(
    first,
    second,
) -> bool:
    """
    Return True if two entities overlap.
    """

    a = get_bounds(first)
    b = get_bounds(second)

    return (
        a.left < b.right
        and a.right > b.left
        and a.top < b.bottom
        and a.bottom > b.top
    )


def contains_point(
    entity,
    point: Vector2,
) -> bool:
    """
    Return True if an entity contains a point.
    """

    bounds = get_bounds(entity)

    return (
        bounds.left <= point.x <= bounds.right
        and bounds.top <= point.y <= bounds.bottom
    )


def collision_normal(
    first,
    second,
) -> Vector2:
    """
    Calculate an approximate collision normal.

    The normal points from `second` toward `first`.

    Returns a zero vector when the objects do not intersect.
    """

    if not intersects(first, second):
        return Vector2()

    first_bounds = get_bounds(first)
    second_bounds = get_bounds(second)

    dx = (
        first_bounds.center.x
        - second_bounds.center.x
    )

    dy = (
        first_bounds.center.y
        - second_bounds.center.y
    )

    overlap_x = (
        first_bounds.width / 2
        + second_bounds.width / 2
        - abs(dx)
    )

    overlap_y = (
        first_bounds.height / 2
        + second_bounds.height / 2
        - abs(dy)
    )

    if overlap_x < overlap_y:
        return Vector2(
            1.0 if dx > 0 else -1.0,
            0.0,
        )

    return Vector2(
        0.0,
        1.0 if dy > 0 else -1.0,
    )