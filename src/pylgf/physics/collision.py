"""
Collision detection utilities.

This module contains generic collision primitives and helper functions.
It has no dependency on Pygame, Renderer, Engine, or Game.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Bounds:
    """
    Axis-aligned rectangular bounds.

    Parameters
    ----------
    left:
        X coordinate of the left edge.

    top:
        Y coordinate of the top edge.

    right:
        X coordinate of the right edge.

    bottom:
        Y coordinate of the bottom edge.

    Example
    -------
    bounds = Bounds(
        left=0,
        top=0,
        right=100,
        bottom=50,
    )
    """

    left: float = 0.0
    top: float = 0.0
    right: float = 0.0
    bottom: float = 0.0

    # ==============================================================
    # Dimensions
    # ==============================================================

    @property
    def width(self) -> float:
        """Return the width of the bounds."""

        return self.right - self.left

    @property
    def height(self) -> float:
        """Return the height of the bounds."""

        return self.bottom - self.top

    # ==============================================================
    # Center
    # ==============================================================

    @property
    def center_x(self) -> float:
        """Return the horizontal center of the bounds."""

        return (self.left + self.right) / 2

    @property
    def center_y(self) -> float:
        """Return the vertical center of the bounds."""

        return (self.top + self.bottom) / 2

    # ==============================================================
    # Position
    # ==============================================================

    @property
    def position(self) -> tuple[float, float]:
        """
        Return the top-left position.

        Returns
        -------
        tuple[float, float]
            ``(left, top)``
        """

        return self.left, self.top

    # ==============================================================
    # Collision helpers
    # ==============================================================

    def intersects(self, other: Bounds) -> bool:
        """
        Check whether this rectangle intersects another rectangle.
        """

        return intersects(self, other)

    def contains(self, other: Bounds) -> bool:
        """
        Check whether this rectangle completely contains another.
        """

        return contains(self, other)

    def contains_point(
        self,
        x: float,
        y: float,
    ) -> bool:
        """
        Check whether a point lies inside the bounds.
        """

        return (
            self.left <= x <= self.right
            and self.top <= y <= self.bottom
        )

class CollisionSystem:
    """
    Generic collision detection and resolution system.

    The system does not know anything about:

        player
        enemy
        ground
        projectile
        weapon
        etc.

    It only knows about entities.
    """

    def update(
        self,
        entities,
    ) -> None:
        """Detect, resolve and dispatch collisions."""

        active_entities = [
            entity
            for entity in entities
            if getattr(entity, "alive", False)
            and getattr(entity, "collider", False)
        ]

        for index, entity_a in enumerate(
            active_entities
        ):

            for entity_b in active_entities[
                index + 1:
            ]:

                if not collision_between_entities(
                    entity_a,
                    entity_b,
                ):
                    continue

                # --------------------------------------------------
                # Collision resolution
                # --------------------------------------------------

                if (
                    entity_a.solid
                    and entity_b.solid
                ):
                    self.resolve(
                        entity_a,
                        entity_b,
                    )

                # --------------------------------------------------
                # Collision events
                # --------------------------------------------------

                entity_a.on_collision(
                    entity_b,
                )

                entity_b.on_collision(
                    entity_a,
                )

    # ==========================================================
    # Resolution
    # ==========================================================

    @staticmethod
    def resolve(
        a,
        b,
    ) -> None:
        """
        Resolve a simple AABB collision.

        This currently handles the most common case:

            dynamic entity
                +
            static entity

        It pushes the dynamic entity outside
        the static entity and stops the relevant velocity.
        """

        # ------------------------------------------------------
        # Static detection
        # ------------------------------------------------------

        a_dynamic = getattr(
            a,
            "physics_enabled",
            False,
        )

        b_dynamic = getattr(
            b,
            "physics_enabled",
            False,
        )

        # A dynamic object hitting a static object.
        if a_dynamic and not b_dynamic:
            CollisionSystem._resolve_dynamic_static(
                a,
                b,
            )
            return

        if b_dynamic and not a_dynamic:
            CollisionSystem._resolve_dynamic_static(
                b,
                a,
            )
            return

        # ------------------------------------------------------
        # Dynamic vs dynamic
        # ------------------------------------------------------

        if a_dynamic and b_dynamic:
            CollisionSystem._resolve_dynamic_dynamic(
                a,
                b,
            )

    # ==========================================================
    # Dynamic / static
    # ==========================================================

    @staticmethod
    def _resolve_dynamic_static(
        dynamic,
        static,
    ) -> None:
        """Resolve a dynamic entity against a static entity."""

        overlap_left = (
            dynamic.right - static.left
        )

        overlap_right = (
            static.right - dynamic.left
        )

        overlap_top = (
            dynamic.bottom - static.top
        )

        overlap_bottom = (
            static.bottom - dynamic.top
        )

        overlaps = [
            ("left", overlap_left),
            ("right", overlap_right),
            ("top", overlap_top),
            ("bottom", overlap_bottom),
        ]

        # Only consider positive overlaps.
        overlaps = [
            item
            for item in overlaps
            if item[1] > 0
        ]

        if not overlaps:
            return

        direction, penetration = min(
            overlaps,
            key=lambda item: item[1],
        )

        # ------------------------------------------------------
        # Dynamic object is above static object.
        # ------------------------------------------------------

        if direction == "top":

            dynamic.y -= penetration

            if dynamic.velocity.y > 0:
                dynamic.velocity.y = 0.0

            if hasattr(
                dynamic,
                "on_ground",
            ):
                dynamic.on_ground = True

            return

        # ------------------------------------------------------
        # Dynamic object is below static object.
        # ------------------------------------------------------

        if direction == "bottom":

            dynamic.y += penetration

            if dynamic.velocity.y < 0:
                dynamic.velocity.y = 0.0

            return

        # ------------------------------------------------------
        # Dynamic object is to the right.
        # ------------------------------------------------------

        if direction == "left":

            dynamic.x -= penetration

            if dynamic.velocity.x > 0:
                dynamic.velocity.x = 0.0

            return

        # ------------------------------------------------------
        # Dynamic object is to the left.
        # ------------------------------------------------------

        if direction == "right":

            dynamic.x += penetration

            if dynamic.velocity.x < 0:
                dynamic.velocity.x = 0.0

    # ==========================================================
    # Dynamic / dynamic
    # ==========================================================

    @staticmethod
    def _resolve_dynamic_dynamic(
        a,
        b,
    ) -> None:
        """Simple dynamic-vs-dynamic separation."""

        overlap_x = min(
            a.right - b.left,
            b.right - a.left,
        )

        overlap_y = min(
            a.bottom - b.top,
            b.bottom - a.top,
        )

        if overlap_x <= 0 or overlap_y <= 0:
            return

        # Resolve along the smallest penetration axis.

        if overlap_x < overlap_y:

            if a.center[0] < b.center[0]:

                a.x -= overlap_x / 2
                b.x += overlap_x / 2

            else:

                a.x += overlap_x / 2
                b.x -= overlap_x / 2

            a.velocity.x = 0.0
            b.velocity.x = 0.0

        else:

            if a.center[1] < b.center[1]:

                a.y -= overlap_y / 2
                b.y += overlap_y / 2

            else:

                a.y += overlap_y / 2
                b.y -= overlap_y / 2

            a.velocity.y = 0.0
            b.velocity.y = 0.0

            
# ==================================================================
# Collision functions
# ==================================================================


def intersects(
    a: Bounds,
    b: Bounds,
) -> bool:
    """
    Determine whether two axis-aligned rectangles intersect.

    Parameters
    ----------
    a:
        First rectangle.

    b:
        Second rectangle.

    Returns
    -------
    bool
        ``True`` when the rectangles overlap.

    Notes
    -----
    Two rectangles that only touch at their edges are not considered
    intersecting.

    Example
    -------
    >>> a = Bounds(0, 0, 10, 10)
    >>> b = Bounds(5, 5, 15, 15)
    >>> intersects(a, b)
    True
    """

    return (
        a.left < b.right
        and a.right > b.left
        and a.top < b.bottom
        and a.bottom > b.top
    )


def contains(
    outer: Bounds,
    inner: Bounds,
) -> bool:
    """
    Determine whether one rectangle completely contains another.

    Parameters
    ----------
    outer:
        The potentially containing rectangle.

    inner:
        The rectangle being tested.

    Returns
    -------
    bool
        ``True`` if ``inner`` is completely inside ``outer``.
    """

    return (
        outer.left <= inner.left
        and outer.right >= inner.right
        and outer.top <= inner.top
        and outer.bottom >= inner.bottom
    )


def point_in_bounds(
    x: float,
    y: float,
    bounds: Bounds,
) -> bool:
    """
    Determine whether a point lies inside a rectangle.

    Parameters
    ----------
    x:
        Point X coordinate.

    y:
        Point Y coordinate.

    bounds:
        Rectangle to test against.

    Returns
    -------
    bool
        ``True`` when the point is inside the rectangle.
    """

    return bounds.contains_point(x, y)


def collision_between_entities(
    entity_a,
    entity_b,
) -> bool:
    """
    Determine whether two entities collide.
    """

    return intersects(
        get_bounds(entity_a),
        get_bounds(entity_b),
    )


def bounds_from_entity(entity) -> Bounds:
    """
    Create Bounds from an entity.

    The entity must provide:

        x
        y
        w
        h
    """

    return Bounds(
        left=entity.x,
        top=entity.y,
        right=entity.x + entity.w,
        bottom=entity.y + entity.h,
    )

def get_bounds(entity) -> Bounds:
    """
    Return the collision bounds of an entity.

    The entity must expose the following properties:

        left
        right
        top
        bottom

    This keeps collision detection independent of the Entity
    implementation.
    """

    return Bounds(
        left=entity.left,
        top=entity.top,
        right=entity.right,
        bottom=entity.bottom,
    )