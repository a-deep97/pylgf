"""Survival game implementation: hold out against waves of enemies."""

from __future__ import annotations

from pathlib import Path

from pylgf import Game, Sound, Sprite

from .constants import (
    ENEMY_HEIGHT, ENEMY_SPEED, ENEMY_WIDTH, GROUND_COLOR,
    GROUND_Y, PICKUP_SIZE, PLAYER_HEIGHT,
    PLAYER_X, SHOT_COOLDOWN, SPAWN_INTERVAL, TEXT_COLOR,
    TOTAL_WAVES, WINDOW_HEIGHT, WINDOW_WIDTH,
)
from .enemy import Enemy
from .ground import Ground
from .health_pickup import HealthPickup
from .player import Player
from .projectile import Projectile

ASSETS = Path(__file__).resolve().parent.parent / "assets"


class SurvivalGame(Game):
    """Survive every wave to win."""

    START = "start"
    PLAYING = "playing"
    GAME_OVER = "game_over"
    WIN = "win"

    def initialize(self) -> None:
        pass

    def setup(self) -> None:
        self.state = self.START
        self.player = Player(x=PLAYER_X, y=GROUND_Y - PLAYER_HEIGHT)
        self.player.visual = Sprite(ASSETS / "player.png")
        self.player.sounds["shoot"] = Sound(ASSETS / "shoot.wav")
        self.player.sounds["jump"] = Sound(ASSETS / "jump.wav")
        self.player.sounds["hurt"] = Sound(ASSETS / "hurt.wav")
        self.player.sounds["pickup"] = Sound(ASSETS / "pickup.wav")
        self.player.sounds["win"] = Sound(ASSETS / "win.wav")
        self.player.sounds["lose"] = Sound(ASSETS / "lose.wav")
        self.entities.clear()
        self.entities.extend([Ground(), self.player])
        self.shot_timer = 0.0
        self.wave = 0
        self._next_wave()

    def teardown(self) -> None:
        self.entities.clear()

    # ----------------------------------------------------------
    # Update
    # ----------------------------------------------------------

    def update(self, dt: float) -> None:
        if self.state == self.PLAYING:
            self._play(dt)
            return

        # Stop movement behind the menu and result screens.
        for entity in self.entities:
            entity.velocity.x = 0.0

        if self.state == self.START:
            if self.input.was_pressed("space") or self.input.was_pressed("enter"):
                self.state = self.PLAYING
        elif self.input.was_pressed("r"):
            self.setup()
            self.state = self.PLAYING
        elif self.input.was_pressed("escape"):
            self.engine.stop()

    def _play(self, dt: float) -> None:
        if not self.player.alive:
            self.state = self.GAME_OVER
            return

        self.shot_timer -= dt
        self.player.hit_timer -= dt
        self._control_player()

        self.spawn_timer -= dt
        if self.to_spawn and self.spawn_timer <= 0:
            self._spawn_enemy()

        enemies = self._tagged("enemy")
        for enemy in enemies:
            enemy.chase(self.player)

        for shot in self._tagged("projectile"):
            if shot.right < 0 or shot.left > WINDOW_WIDTH:
                shot.destroy()

        if not enemies and not self.to_spawn:
            if self.wave == TOTAL_WAVES:
                self.state = self.WIN
                self.player.play_sound("win")
            else:
                pickup = HealthPickup(
                    (WINDOW_WIDTH - PICKUP_SIZE) / 2, GROUND_Y - PICKUP_SIZE)
                pickup.visual = Sprite(ASSETS / "pickup.png")
                self.entities.append(pickup)
                self._next_wave()

    def _control_player(self) -> None:
        keys = self.input
        direction = (
            (keys.is_pressed("d") or keys.is_pressed("right"))
            - (keys.is_pressed("a") or keys.is_pressed("left"))
        )
        if direction > 0:
            self.player.move_right()
        elif direction < 0:
            self.player.move_left()
        else:
            self.player.stop_horizontal()

        # Keep the player on screen.
        self.player.x = max(0.0, min(self.player.x, WINDOW_WIDTH - self.player.w))

        if any(keys.was_pressed(k) for k in ("space", "w", "up")):
            self.player.jump()

        if keys.was_pressed("f") and self.shot_timer <= 0:
            self.shot_timer = SHOT_COOLDOWN
            self.player.play_sound("shoot")
            shot = Projectile(
                x=self.player.center[0],
                y=self.player.center[1],
                direction=self.player.facing,
            )
            shot.visual = Sprite(ASSETS / "bullet.png")
            self.entities.append(shot)

    # ----------------------------------------------------------
    # Waves
    # ----------------------------------------------------------

    def _next_wave(self) -> None:
        self.wave += 1
        self.to_spawn = self.wave
        self.spawn_timer = SPAWN_INTERVAL

    def _spawn_enemy(self) -> None:
        # Enter from the side farther from the player.
        on_left = self.player.center[0] > WINDOW_WIDTH / 2
        enemy = Enemy(0 if on_left else WINDOW_WIDTH - ENEMY_WIDTH,
                      GROUND_Y - ENEMY_HEIGHT)
        enemy.move_speed = ENEMY_SPEED + 10 * (self.wave - 1)
        enemy.visual = Sprite(ASSETS / "enemy.png")
        enemy.sounds["die"] = Sound(ASSETS / "die.wav")
        self.entities.append(enemy)
        self.to_spawn -= 1
        self.spawn_timer = SPAWN_INTERVAL

    def _tagged(self, tag: str) -> list:
        return [e for e in self.entities if e.alive and e.tag == tag]

    # ----------------------------------------------------------
    # Rendering
    # ----------------------------------------------------------

    def render(self) -> None:
        screen = self.renderer
        screen.draw_rect(0, GROUND_Y, WINDOW_WIDTH, WINDOW_HEIGHT - GROUND_Y, GROUND_COLOR)
        middle = WINDOW_WIDTH // 2

        if self.state == self.START:
            screen.draw_text("SURVIVAL", middle, 220, TEXT_COLOR, size=70, center=True)
            screen.draw_text(f"Survive {TOTAL_WAVES} waves. Press SPACE to start",
                             middle, 320, TEXT_COLOR, center=True)
            screen.draw_text("A/D: Move   W/SPACE: Jump   F: Shoot",
                             middle, 370, TEXT_COLOR, center=True)
            return

        # Character art faces right; flip it when facing left.
        for e in self.entities:
            if e.tag in ("player", "enemy"):
                e.visual.flip_x = e.facing < 0
        screen.draw([e for e in self.entities if e.visual])

        screen.draw_text(f"Health: {int(self.player.health)}", 20, 20, TEXT_COLOR)
        screen.draw_text(f"Wave: {self.wave}/{TOTAL_WAVES}", 20, 55, TEXT_COLOR)

        if self.state in (self.GAME_OVER, self.WIN):
            title = "YOU WIN!" if self.state == self.WIN else "GAME OVER"
            screen.draw_text(title, middle, 220, TEXT_COLOR, size=70, center=True)
            screen.draw_text("R: Replay   ESC: Quit", middle, 320, TEXT_COLOR, center=True)
