"""Health pickup for the survival game."""

from __future__ import annotations

from pylgf import Collectible

from .constants import PICKUP_HEAL, PICKUP_SIZE


class HealthPickup(Collectible):
    """Restores health when the player touches it."""

    def __init__(self, x: float, y: float) -> None:
        super().__init__(
            x=x,
            y=y,
            width=PICKUP_SIZE,
            height=PICKUP_SIZE,
            physics_enabled=False,
            tag="pickup",
        )
        self.solid = False

    def on_collect(self, collector) -> None:
        collector.heal(PICKUP_HEAL)
