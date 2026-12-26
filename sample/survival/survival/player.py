"""Player entity for the survival game."""

from __future__ import annotations

from pylgf import Player as BasePlayer

from .constants import (
    HIT_COOLDOWN,
    PLAYER_HEIGHT,
    PLAYER_HEALTH,
    PLAYER_SPEED,
    PLAYER_WIDTH,
    PLAYER_JUMP_FORCE,
)


class Player(BasePlayer):
    """Player-controlled character."""

    def __init__(
        self,
        x: float,
        y: float,
    ) -> None:

        super().__init__(
            x=x,
            y=y,
            width=PLAYER_WIDTH,
            height=PLAYER_HEIGHT,
        )

        # --------------------------------------------------
        # Game configuration
        # --------------------------------------------------

        self.move_speed = PLAYER_SPEED
        self.jump_force = PLAYER_JUMP_FORCE

        self.max_health = PLAYER_HEALTH
        self.health = PLAYER_HEALTH

        self.tag = "player"

        # Player is affected by gravity.
        self.use_gravity = True
        self.physics_enabled = True

        self.on_ground = True
        self.hit_timer = 0.0

    # ======================================================
    # Ground
    # ======================================================

    def land(
        self,
        ground_y: float,
    ) -> None:
        """Place the player on the ground."""

        self.y = ground_y - self.h

        self.stop_vertical()

        self.on_ground = True

    def leave_ground(self) -> None:
        """Mark the player as airborne."""

        self.on_ground = False

    # ======================================================
    # Collision
    # ======================================================

    def on_collision(self, other) -> None:
        if other.tag == "enemy" and other.alive and self.hit_timer <= 0:
            self.play_sound("hurt")
            self.take_damage(other.damage)
            self.hit_timer = HIT_COOLDOWN
        elif other.tag == "pickup" and self.health < self.max_health:
            if other.collect(self):
                self.play_sound("pickup")

    # ======================================================
    # Sound
    # ======================================================

    def jump(self, force=None) -> None:
        if self.alive and self.on_ground:
            self.play_sound("jump")
        super().jump(force)

    def kill(self) -> None:
        if self.alive:
            self.play_sound("lose")
        super().kill()
