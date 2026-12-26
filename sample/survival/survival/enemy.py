"""Enemy entity for the survival game."""

from __future__ import annotations

from pylgf import Enemy as BaseEnemy

from .constants import (
    ENEMY_DAMAGE,
    ENEMY_HEIGHT,
    ENEMY_HEALTH,
    ENEMY_SPEED,
    ENEMY_WIDTH,
)


class Enemy(BaseEnemy):
    """Simple enemy that follows the player."""

    def __init__(
        self,
        x: float,
        y: float,
    ) -> None:

        super().__init__(
            x=x,
            y=y,
            width=ENEMY_WIDTH,
            height=ENEMY_HEIGHT,
        )

        # --------------------------------------------------
        # Configuration
        # --------------------------------------------------

        self.move_speed = ENEMY_SPEED

        self.max_health = ENEMY_HEALTH
        self.health = ENEMY_HEALTH

        self.damage = ENEMY_DAMAGE

        self.use_gravity = True
        self.physics_enabled = True

        self.tag = "enemy"

    # ======================================================
    # AI
    # ======================================================

    def chase(
        self,
        target,
    ) -> None:
        """
        Move toward the target horizontally.
        """

        if not self.alive:
            return

        if target.x < self.x:
            self.move_left()

        elif target.x > self.x:
            self.move_right()

        else:
            self.stop_horizontal()

    # ======================================================
    # Attack
    # ======================================================

    def attack(
        self,
        target,
    ) -> None:
        """Damage the target."""

        if not self.alive:
            return

        if not target.alive:
            return

        target.take_damage(
            self.damage,
        )

    def kill(self) -> None:
        if self.alive:
            self.play_sound("die")
        super().kill()
