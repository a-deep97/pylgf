"""Generic item entity for pylgf."""

from __future__ import annotations

from typing import Optional

from .entity import Entity


class Item(Entity):
    """
    Generic interactable item.

    An Item can exist in the game world and optionally be owned
    by another entity.

    Examples
    --------
    - weapon
    - key
    - health potion
    - ammunition
    - equipment
    - quest item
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
        item_name: str = "Item",
        stackable: bool = False,
        max_stack: int = 1,

        # ------------------------------------------------------
        # Interaction
        # ------------------------------------------------------

        interactable: bool = True,

        # ------------------------------------------------------
        # Identity
        # ------------------------------------------------------

        tag: str = "item",
    ) -> None:

        super().__init__(
            x=x,
            y=y,
            width=width,
            height=height,
            mass=mass,
            use_gravity=use_gravity,
            physics_enabled=physics_enabled,
            tag=tag,
        )

        # ======================================================
        # Item identity
        # ======================================================

        self.item_id = item_id
        self.item_name = item_name

        # ======================================================
        # Inventory behavior
        # ======================================================

        self.stackable = stackable

        self.max_stack = max(
            1,
            int(max_stack),
        )

        self.quantity = 1

        # ======================================================
        # Interaction
        # ======================================================

        self.interactable = interactable
        self.is_interacting = False

        # ======================================================
        # Ownership
        # ======================================================

        self.owner: Optional[Entity] = None

        # ======================================================
        # World state
        # ======================================================

        self.in_world = True

        # Original spawn position.

        self.spawn_x = self.x
        self.spawn_y = self.y

    # ==========================================================
    # Interaction
    # ==========================================================

    def interact(
        self,
        entity: Entity,
    ) -> bool:
        """
        Interact with this item.

        Returns True when interaction succeeds.
        """

        if not self.alive:
            return False

        if not self.interactable:
            return False

        if entity is None:
            return False

        self.is_interacting = True

        return self.on_interact(entity)

    def on_interact(
        self,
        entity: Entity,
    ) -> bool:
        """
        Hook for subclasses.

        Override this in a specific item.

        Example:

            class Key(Item):

                def on_interact(self, entity):
                    ...
        """

        return False

    def stop_interaction(self) -> None:
        """Stop the current interaction."""

        self.is_interacting = False

    # ==========================================================
    # Ownership
    # ==========================================================

    def give_to(
        self,
        entity: Entity,
    ) -> bool:
        """
        Give ownership of the item to an entity.
        """

        if not self.alive:
            return False

        if entity is None:
            return False

        self.owner = entity
        self.in_world = False

        self.physics_enabled = False

        self.stop()

        return True

    def drop(self) -> None:
        """
        Drop the item into the world.
        """

        self.owner = None
        self.in_world = True

        self.physics_enabled = True

    # ==========================================================
    # Stack
    # ==========================================================

    def add_quantity(
        self,
        amount: int = 1,
    ) -> int:
        """
        Add quantity to the item.

        Returns the amount that could not be added.
        """

        if amount <= 0:
            return 0

        if not self.stackable:
            return amount

        available = self.max_stack - self.quantity

        added = min(
            amount,
            available,
        )

        self.quantity += added

        return amount - added

    def remove_quantity(
        self,
        amount: int = 1,
    ) -> int:
        """
        Remove quantity.

        Returns the amount actually removed.
        """

        if amount <= 0:
            return 0

        removed = min(
            amount,
            self.quantity,
        )

        self.quantity -= removed

        if self.quantity <= 0:
            self.quantity = 0
            self.kill()

        return removed

    # ==========================================================
    # Spawn / Reset
    # ==========================================================

    def reset(
        self,
        x: float | None = None,
        y: float | None = None,
    ) -> None:
        """Reset the item to the world."""

        if x is None:
            x = self.spawn_x

        if y is None:
            y = self.spawn_y

        self.x = float(x)
        self.y = float(y)

        self.owner = None
        self.in_world = True
        self.is_interacting = False

        self.quantity = 1

        self.alive = True

        self.physics_enabled = True

        self.reset_physics()