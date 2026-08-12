"""Food entity for the Snake game."""

from __future__ import annotations

import random

from pylgf import Entity


class Food(Entity):
    """Represents food that the snake can collect."""

    def __init__(
        self,
        width: int,
        height: int,
        cell_size: int,
    ) -> None:

        super().__init__(
            x=0,
            y=0,
            width=cell_size,
            height=cell_size,
            use_gravity=False,
            health=None,
            tag="food",
        )

        self.board_width = width
        self.board_height = height
        self.cell_size = cell_size

    def respawn(
        self,
        occupied_positions: list[tuple[int, int]] | None = None,
    ) -> None:
        """
        Place food at a random unoccupied grid position.
        """

        occupied = set(
            occupied_positions or []
        )

        positions = [
            (x, y)
            for x in range(
                0,
                self.board_width,
                self.cell_size,
            )
            for y in range(
                0,
                self.board_height,
                self.cell_size,
            )
            if (x, y) not in occupied
        ]

        if not positions:
            return

        x, y = random.choice(positions)

        self.x = x
        self.y = y

    @property
    def grid_position(self) -> tuple[int, int]:
        """Return food position as a grid coordinate."""

        return (
            self.position.x,
            self.position.y,
        )