"""Generic collectible entity for pylgf."""

from __future__ import annotations

from .item import Item
from .entity import Entity


class Collectible(Item):
    """
    Generic collectible item.

    A collectible can be picked up by another entity.

    Examples
    --------
    - coin
    - health pickup
    - ammunition
    - power-up
    - star
    - food
    """

    def __init__(
        self,
        x: float = 0.0,
        y: float = 0.0,
        width: float = 20.0,
        height: float = 20.0,

        # ------------------------------------------------------
        # Physics
        # ------------------------------------------------------

        mass: float = 1.0,
        use_gravity: bool = False,
        physics_enabled: bool = True,

        # ------------------------------------------------------
        # Item
        # ------------------------------------------------------

        item_id: str | None = None,
        item_name: str = "Collectible",

        # ------------------------------------------------------
        # Collection
        # ------------------------------------------------------

        collection_enabled: bool = True,
        destroy_on_collect: bool = True,

        # ------------------------------------------------------
        # Respawn
        # ------------------------------------------------------

        respawn_enabled: bool = False,
        respawn_delay: float = 0.0,

        # ------------------------------------------------------
        # Identity
        # ------------------------------------------------------

        tag: str = "collectible",
    ) -> None:

        super().__init__(
            x=x,
            y=y,
            width=width,
            height=height,

            mass=mass,
            use_gravity=use_gravity,
            physics_enabled=physics_enabled,

            item_id=item_id,
            item_name=item_name,

            stackable=False,

            interactable=True,

            tag=tag,
        )

        # ======================================================
        # Collection
        # ======================================================

        self.collection_enabled = collection_enabled

        self.destroy_on_collect = destroy_on_collect

        self.collected = False

        self.collector: Entity | None = None

        # ======================================================
        # Respawn
        # ======================================================

        self.respawn_enabled = respawn_enabled

        self.respawn_delay = max(
            0.0,
            float(respawn_delay),
        )

        self.respawn_timer = 0.0

    # ==========================================================
    # Collection
    # ==========================================================

    def collect(
        self,
        collector: Entity,
    ) -> bool:
        """
        Collect this object.

        Returns True if collection succeeded.
        """

        if not self.alive:
            return False

        if not self.collection_enabled:
            return False

        if self.collected:
            return False

        if collector is None:
            return False

        # ------------------------------------------------------
        # Record collector
        # ------------------------------------------------------

        self.collector = collector
        self.collected = True

        # ------------------------------------------------------
        # Custom collection behavior
        # ------------------------------------------------------

        success = self.on_collect(collector)

        if not success:
            self.collected = False
            self.collector = None
            return False

        # ------------------------------------------------------
        # Destroy / hide
        # ------------------------------------------------------

        if self.destroy_on_collect:

            if self.respawn_enabled:
                self._hide_for_respawn()
            else:
                self.kill()

        return True

    def on_collect(
        self,
        collector: Entity,
    ) -> bool:
        """
        Hook called when the collectible is collected.

        Override this in subclasses.

        Example:

            class Coin(Collectible):

                def on_collect(self, collector):
                    collector.coins += 1
                    return True
        """

        return True

    # ==========================================================
    # Respawn
    # ==========================================================

    def _hide_for_respawn(self) -> None:
        """Hide the collectible until respawn."""

        self.in_world = False
        self.physics_enabled = False

        self.respawn_timer = self.respawn_delay

        self.stop()

    def respawn(self) -> None:
        """Respawn the collectible."""

        self.alive = True

        self.collected = False
        self.collector = None

        self.in_world = True
        self.physics_enabled = True

        self.respawn_timer = 0.0

        self.reset_physics()

    # ==========================================================
    # Update
    # ==========================================================

    def update(
        self,
        dt: float,
    ) -> None:
        """Update collectible state."""

        if dt <= 0:
            return

        if not self.respawn_enabled:
            return

        if self.in_world:
            return

        if self.respawn_timer <= 0:
            return

        self.respawn_timer = max(
            0.0,
            self.respawn_timer - dt,
        )

        if self.respawn_timer <= 0:
            self.respawn()

    # ==========================================================
    # Reset
    # ==========================================================

    def reset(
        self,
        x: float | None = None,
        y: float | None = None,
    ) -> None:
        """Reset collectible."""

        super().reset(
            x=x,
            y=y,
        )

        self.collected = False
        self.collector = None

        self.respawn_timer = 0.0