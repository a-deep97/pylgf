"""Survival game implementation."""

from __future__ import annotations

import pygame

from pylgf import Game

from .constants import (
    BACKGROUND_COLOR,
    ENEMY_COLOR,
    GROUND_COLOR,
    GROUND_Y,
    PLAYER_COLOR,
    PROJECTILE_COLOR,
    TEXT_COLOR,
    WINDOW_HEIGHT,
    WINDOW_WIDTH,
)
from .enemy import Enemy
from .player import Player
from .projectile import Projectile
from .ground import Ground

class SurvivalGame(Game):
    """Simple player-versus-enemy game."""

    START = "start"
    PLAYING = "playing"
    GAME_OVER = "game_over"
    WIN = "win"

    def __init__(self) -> None:
        super().__init__()

        self.state = self.START

        self.player: Player | None = None
        self.enemy: Enemy | None = None

        self.projectiles: list[Projectile] = []

        self.ground: Ground | None = None

        self.font = None
        self.large_font = None

    # ==========================================================
    # Lifecycle
    # ==========================================================

    def initialize(self) -> None:
        """Initialize game resources."""

        self.font = pygame.font.Font(
            None,
            30,
        )

        self.large_font = pygame.font.Font(
            None,
            70,
        )

    def setup(self) -> None:
        """Create a new game."""

        # ------------------------------------------------------
        # Ground
        # ------------------------------------------------------

        self.ground = Ground()

        # ------------------------------------------------------
        # Player
        # ------------------------------------------------------

        self.player = Player(
            x=50,
            y=GROUND_Y - 70,
        )

        # ------------------------------------------------------
        # Enemy
        # ------------------------------------------------------

        self.enemy = Enemy(
            x=700,
            y=GROUND_Y - 65,
        )

        # ------------------------------------------------------
        # Projectiles
        # ------------------------------------------------------

        self.projectiles = []

        # ------------------------------------------------------
        # Entities
        # ------------------------------------------------------

        self.entities.clear()

        self.entities.extend(
            [
                self.ground,
                self.player,
                self.enemy,
            ]
        )

        self.state = self.START

    def teardown(self) -> None:
        """Clean up the game."""

        self.player = None
        self.enemy = None
        self.projectiles.clear()

    # ==========================================================
    # Update
    # ==========================================================

    def update(
        self,
        dt: float,
    ) -> None:
        """Update the game."""

        if self.state == self.START:
            self._update_start()
            return

        if self.state == self.GAME_OVER:
            self._update_game_over()
            return

        if self.state == self.WIN:
            self._update_game_over()
            return

        if self.state != self.PLAYING:
            return

        self._process_input()

        self._update_enemy()

        self._check_collisions()

        self._check_game_state()

    # ==========================================================
    # Start
    # ==========================================================

    def _update_start(self) -> None:
        """Handle start screen."""

        if self.input is None:
            return

        if (
            self.input.was_pressed("space")
            or self.input.was_pressed("enter")
        ):
            self.state = self.PLAYING

    # ==========================================================
    # Game over
    # ==========================================================

    def _update_game_over(self) -> None:
        """Handle game-over input."""

        if self.input is None:
            return

        if self.input.was_pressed("r"):
            self.setup()
            self.state = self.PLAYING

        elif self.input.was_pressed("escape"):
            self.engine.stop()

    # ==========================================================
    # Input
    # ==========================================================

    def _process_input(self) -> None:
        """Process player input."""

        if self.input is None:
            return

        if self.player is None:
            return

        # ------------------------------------------------------
        # Horizontal movement
        # ------------------------------------------------------

        moving = False

        if (
            self.input.is_pressed("a")
            or self.input.is_pressed("left")
        ):
            self.player.move_left()
            moving = True

        elif (
            self.input.is_pressed("d")
            or self.input.is_pressed("right")
        ):
            self.player.move_right()
            moving = True

        if not moving:
            self.player.stop_horizontal()

        # ------------------------------------------------------
        # Jump
        # ------------------------------------------------------

        if (
            self.input.was_pressed("space")
            or self.input.was_pressed("w")
            or self.input.was_pressed("up")
        ):
            print("Jump!")
            print(f"self.player.on_ground: {self.player.on_ground}")
            self.player.jump()

        # ------------------------------------------------------
        # Shoot
        # ------------------------------------------------------

        if self.input.was_pressed("f"):
            self._shoot()

    # ==========================================================
    # Shooting
    # ==========================================================

    def _shoot(self) -> None:
        """Create a projectile."""

        if self.player is None:
            return

        # Shoot toward the enemy.
        direction = 1.0

        if self.enemy is not None:
            if self.enemy.x < self.player.x:
                direction = -1.0

        projectile = Projectile(
            x=self.player.center[0],
            y=self.player.center[1],
            direction=direction,
        )

        self.projectiles.append(
            projectile,
        )

        self.entities.append(
            projectile,
        )

    # ==========================================================
    # Enemy
    # ==========================================================

    def _update_enemy(self) -> None:
        """Update enemy AI."""

        if self.enemy is None:
            return

        if self.player is None:
            return

        if not self.enemy.alive:
            return

        self.enemy.chase(
            self.player,
        )

    # ==========================================================
    # Collision
    # ==========================================================

    def _check_collisions(self) -> None:
        """Check gameplay collisions."""

        if self.player is None:
            return

        if self.enemy is None:
            return

        # ------------------------------------------------------
        # Projectile -> enemy
        # ------------------------------------------------------

        for projectile in self.projectiles:

            if not projectile.alive:
                continue

            if not self.enemy.alive:
                break

            if self._intersects(
                projectile,
                self.enemy,
            ):
                projectile.hit_target(
                    self.enemy,
                )

        # ------------------------------------------------------
        # Enemy -> player
        # ------------------------------------------------------

        if (
            self.enemy.alive
            and self._intersects(
                self.player,
                self.enemy,
            )
        ):
            self.enemy.attack(
                self.player,
            )

    # ==========================================================
    # Game state
    # ==========================================================

    def _check_game_state(self) -> None:
        """Check win/lose conditions."""

        if self.player is not None:

            if not self.player.alive:
                self.state = self.GAME_OVER
                return

        if self.enemy is not None:

            if not self.enemy.alive:
                self.state = self.WIN

    # ==========================================================
    # Collision helper
    # ==========================================================

    @staticmethod
    def _intersects(
        a,
        b,
    ) -> bool:
        """Simple AABB collision test."""

        return (
            a.left < b.right
            and a.right > b.left
            and a.top < b.bottom
            and a.bottom > b.top
        )

    # ==========================================================
    # Rendering
    # ==========================================================

    def render(self) -> None:
        """Render the game."""

        if self.renderer is None:
            return

        surface = self.renderer.surface

        surface.fill(
            BACKGROUND_COLOR,
        )

        self._draw_ground(
            surface,
        )

        if self.state == self.START:
            self._render_start(
                surface,
            )
            return

        self._draw_entities(
            surface,
        )

        self._draw_hud(
            surface,
        )

        if self.state == self.GAME_OVER:
            self._render_game_over(
                surface,
                "GAME OVER",
            )

        elif self.state == self.WIN:
            self._render_game_over(
                surface,
                "YOU WIN!",
            )

    # ==========================================================
    # Drawing
    # ==========================================================

    def _draw_ground(
        self,
        surface,
    ) -> None:
        """Draw ground."""

        pygame.draw.rect(
            surface,
            GROUND_COLOR,
            (
                0,
                GROUND_Y,
                WINDOW_WIDTH,
                WINDOW_HEIGHT - GROUND_Y,
            ),
        )

    def _draw_entities(
        self,
        surface,
    ) -> None:
        """Draw player, enemy and projectiles."""

        # ------------------------------------------------------
        # Player
        # ------------------------------------------------------

        if self.player is not None:

            if self.player.alive:

                pygame.draw.rect(
                    surface,
                    PLAYER_COLOR,
                    (
                        int(self.player.x),
                        int(self.player.y),
                        int(self.player.w),
                        int(self.player.h),
                    ),
                )

        # ------------------------------------------------------
        # Enemy
        # ------------------------------------------------------

        if self.enemy is not None:

            if self.enemy.alive:

                pygame.draw.rect(
                    surface,
                    ENEMY_COLOR,
                    (
                        int(self.enemy.x),
                        int(self.enemy.y),
                        int(self.enemy.w),
                        int(self.enemy.h),
                    ),
                )

        # ------------------------------------------------------
        # Projectiles
        # ------------------------------------------------------

        for projectile in self.projectiles:

            if not projectile.alive:
                continue

            pygame.draw.circle(
                surface,
                PROJECTILE_COLOR,
                (
                    int(projectile.center[0]),
                    int(projectile.center[1]),
                ),
                int(projectile.w / 2),
            )

    # ==========================================================
    # HUD
    # ==========================================================

    def _draw_hud(
        self,
        surface,
    ) -> None:
        """Draw health information."""

        if self.font is None:
            return

        if self.player is not None:

            health = self.font.render(
                f"Health: {int(self.player.health)}",
                True,
                TEXT_COLOR,
            )

            surface.blit(
                health,
                (20, 20),
            )

        if self.enemy is not None:

            enemy_health = self.font.render(
                f"Enemy: {int(self.enemy.health)}",
                True,
                TEXT_COLOR,
            )

            surface.blit(
                enemy_health,
                (20, 55),
            )

        controls = self.font.render(
            "A/D: Move   SPACE: Jump   F: Shoot",
            True,
            TEXT_COLOR,
        )

        surface.blit(
            controls,
            (
                20,
                WINDOW_HEIGHT - 40,
            ),
        )

    # ==========================================================
    # Start screen
    # ==========================================================

    def _render_start(
        self,
        surface,
    ) -> None:
        """Render start screen."""

        if self.large_font is None:
            return

        if self.font is None:
            return

        self._draw_centered_text(
            surface,
            "SURVIVAL",
            self.large_font,
            220,
        )

        self._draw_centered_text(
            surface,
            "A/D = Move    SPACE = Jump    F = Shoot",
            self.font,
            320,
        )

        self._draw_centered_text(
            surface,
            "Press SPACE to Start",
            self.font,
            380,
        )

    # ==========================================================
    # Game over / win
    # ==========================================================

    def _render_game_over(
        self,
        surface,
        message: str,
    ) -> None:
        """Render game-over or win screen."""

        if self.large_font is None:
            return

        if self.font is None:
            return

        self._draw_centered_text(
            surface,
            message,
            self.large_font,
            220,
        )

        self._draw_centered_text(
            surface,
            "Press R to Replay",
            self.font,
            320,
        )

        self._draw_centered_text(
            surface,
            "Press ESC to Quit",
            self.font,
            370,
        )

    # ==========================================================
    # Text
    # ==========================================================

    @staticmethod
    def _draw_centered_text(
        surface,
        text: str,
        font,
        y: int,
    ) -> None:
        """Draw centered text."""

        rendered = font.render(
            text,
            True,
            TEXT_COLOR,
        )

        rect = rendered.get_rect(
            center=(
                surface.get_width() // 2,
                y,
            ),
        )

        surface.blit(
            rendered,
            rect,
        )