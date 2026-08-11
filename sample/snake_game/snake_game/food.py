from pylgf import Entity, Position


class Food(Entity):
    """Food that appears at a position on the game grid."""

    def __init__(self, width: int, height: int) -> None:
        super().__init__()

        self.width = width
        self.height = height

        self.position = Position(0, 0)

    def respawn(
        self,
        occupied: set[tuple[int, int]],
    ) -> None:
        """Place food at a free grid position."""

        import random

        available = [
            (x, y)
            for x in range(self.width)
            for y in range(self.height)
            if (x, y) not in occupied
        ]

        if not available:
            self.alive = False
            return

        x, y = random.choice(available)

        self.position = Position(x, y)
        self.alive = True

    @property
    def grid_position(self) -> tuple[int, int]:
        """Return food position as a grid coordinate."""

        return (
            self.position.x,
            self.position.y,
        )