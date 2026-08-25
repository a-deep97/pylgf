"""Platform entity for pylgf."""

from __future__ import annotations

from .entity import Entity


class Platform(Entity):
    """
    Generic platform entity.

    Platforms are normally static objects that other entities
    can stand on or collide with.

    Examples:
        - Ground
        - Floating platform
        - Moving platform
        - Wall platform
        - Level geometry
    """

    def __init__(
        self,
        x: float,
        y: float,
        width: float,
        height: float,
        *,
        tag: str = "platform",
        solid: bool = True,
        one_way: bool = False,
        friction: float = 1.0,
    ) -> None:

        super().__init__(
            x=x,
            y=y,
            width=width,
            height=height,

            # Platforms don't normally participate in
            # dynamic physics.
            physics_enabled=False,
            use_gravity=False,

            tag=tag,
        )

        self.solid = solid
        self.one_way = one_way
        self.friction = max(0.0, friction)

    # ==========================================================
    # Collision
    # ==========================================================

    def is_solid(self) -> bool:
        """Return whether the platform blocks movement."""

        return self.solid

    def enable_collision(self) -> None:
        """Make the platform solid."""

        self.solid = True

    def disable_collision(self) -> None:
        """Make the platform non-solid."""

        self.solid = False

    # ==========================================================
    # One-way platforms
    # ==========================================================

    def is_one_way(self) -> bool:
        """
        Return whether entities can pass through the platform
        from below.
        """

        return self.one_way

    # ==========================================================
    # Destruction
    # ==========================================================

    def destroy(self) -> None:
        """Destroy the platform."""

        self.kill()