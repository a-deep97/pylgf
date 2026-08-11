"""Snake game entity."""

from __future__ import annotations

from collections import deque

from pylgf.entity import Entity

from .constants import CELL_SIZE


class Snake:
    """Represents the player-controlled snake."""

    def __init__(self, x: int, y: int) -> None:
        self.segments = deque(
            [
                (x, y),
                (x - 1, y),
                (x - 2, y),
            ]
        )

        self.direction = (1, 0)
        self.next_direction = (1, 0)

    @property
    def head(self) -> tuple[int, int]:
        """Return the snake head position."""

        return self.segments[0]

    def set_direction(
        self,
        direction: tuple[int, int],
    ) -> None:
        """Change the snake's movement direction."""

        dx, dy = direction
        current_dx, current_dy = self.direction

        # Prevent reversing directly into itself.
        if dx == -current_dx and dy == -current_dy:
            return

        self.next_direction = direction

    def move(self) -> tuple[int, int]:
        """
        Move the snake forward.

        Returns
        -------
        tuple[int, int]
            The new head position.
        """

        self.direction = self.next_direction

        head_x, head_y = self.head
        dx, dy = self.direction

        new_head = (
            head_x + dx,
            head_y + dy,
        )

        self.segments.appendleft(new_head)

        return new_head

    def grow(self) -> None:
        """Keep the tail when food is eaten."""

        # The tail is already retained because move()
        # adds the new head without removing the tail.
        pass

    def remove_tail(self) -> None:
        """Remove the last segment."""

        self.segments.pop()

    def occupies(
        self,
        position: tuple[int, int],
    ) -> bool:
        """Return whether the snake occupies a position."""

        return position in self.segments

    def collides_with_self(self) -> bool:
        """Return whether the snake hit itself."""

        return self.head in list(self.segments)[1:]