"""Main basketball game."""

from __future__ import annotations

import math

import pygame

from pylgf import Game

from .ball import Ball
from .constants import (
    BACKBOARD_HEIGHT,
    BACKGROUND_COLOR,
    BALL_COLOR,
    BALL_RADIUS,
    BACKBOARD_COLOR,
    GROUND_COLOR,
    GROUND_Y,
    HOOP_COLOR,
    HOOP_HEIGHT,
    HOOP_WIDTH,
    HOOP_X,
    HOOP_Y,
    MAX_ANGLE,
    MAX_POWER,
    MAX_SHOTS,
    MIN_ANGLE,
    MIN_POWER,
    PLAYER_COLOR,
    POWER_STEP,
    TEXT_COLOR,
    ANGLE_STEP,
    CHARGE_SPEED
)
from .hoop import Hoop
from .player import Player


class BasketballGame(Game):
    """A simple 2D basketball shooting game."""

    START = "start"
    PLAYING = "playing"
    GAME_OVER = "game_over"

    def __init__(self) -> None:
        super().__init__()

        self.state = self.START

        # ------------------------------------------------------
        # Game entities
        # ------------------------------------------------------

        self.player: Player | None = None
        self.ball: Ball | None = None
        self.hoop: Hoop | None = None

        # ------------------------------------------------------
        # Game state
        # ------------------------------------------------------

        self.score = 0
        self.shots = 0

        self.angle = 45.0
        self.power = 700.0

        # ------------------------------------------------------
        # Rendering
        # ------------------------------------------------------

        self.font = None
        self.large_font = None

        # ------------------------------------------------------
        # Basket detection
        # ------------------------------------------------------

        self.previous_ball_y = 0.0
        self.ball_was_above_rim = False


        self.is_charging = False
        self.charge_time = 0.0

    # ==========================================================
    # Lifecycle
    # ==========================================================

    def initialize(self) -> None:
        """Initialize game resources."""

        self.font = pygame.font.Font(None, 36)
        self.large_font = pygame.font.Font(None, 72)

    def setup(self) -> None:
        """Start a new basketball game."""

        # ------------------------------------------------------
        # Reset game state
        # ------------------------------------------------------

        self.score = 0
        self.shots = 0

        self.angle = 45.0
        self.power = 700.0

        # ------------------------------------------------------
        # Clear previous entities
        # ------------------------------------------------------

        self.entities.clear()

        # ------------------------------------------------------
        # Player
        # ------------------------------------------------------

        self.player = Player(
            x=120,
            y=GROUND_Y - 80,
            width=40,
            height=80,
        )

        # Player is standing on the ground.
        self.player.on_ground = True

        # ------------------------------------------------------
        # Ball
        # ------------------------------------------------------

        self.ball = Ball(
            x=self.player.right,
            y=self.player.y + 20,
        )

        # Ball starts stationary.
        self.ball.stop()

        # ------------------------------------------------------
        # Hoop
        # ------------------------------------------------------

        self.hoop = Hoop(
            x=HOOP_X,
            y=HOOP_Y,
        )

        # ------------------------------------------------------
        # Register entities with the framework.
        #
        # Physics will automatically process these entities.
        # ------------------------------------------------------

        self.entities.extend(
            [
                self.player,
                self.ball,
                self.hoop,
            ]
        )

        # ------------------------------------------------------
        # Basket tracking
        # ------------------------------------------------------

        self.previous_ball_y = self.ball.center[1]
        self.ball_was_above_rim = False

        # ------------------------------------------------------
        # Game state
        # ------------------------------------------------------

        self.state = self.START

    def teardown(self) -> None:
        """Clean up the current game."""

        self.player = None
        self.ball = None
        self.hoop = None

        self.entities.clear()

    # ==========================================================
    # Update
    # ==========================================================

    def update(self, dt: float) -> None:
        """
        Update basketball game logic.

        Physics movement is handled by the framework Physics
        system. This method handles only game-specific logic.
        """

        if self.state == self.START:
            self._update_start()
            return

        if self.state == self.GAME_OVER:
            self._update_game_over()
            return

        if self.state != self.PLAYING:
            return

        self._process_input(dt)

        if self.ball is None:
            return

        if self.ball.in_motion:
            self._update_ball(dt)
        else:
            self._attach_ball_to_player()

    def _attach_ball_to_player(self) -> None:
        """Keep the ball attached to the player's hand."""

        if self.ball is None or self.player is None:
            return

        self.ball.attach_to(self.player)

    # ==========================================================
    # Start screen
    # ==========================================================

    def _update_start(self) -> None:
        """Handle start-screen input."""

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

    def _process_input(self, dt: float) -> None:
        """Process player controls."""

        if self.input is None:
            return

        if self.ball is not None and self.ball.in_motion:
            return

        # ------------------------------------------------------
        # Aim
        # ------------------------------------------------------

        if self.input.was_pressed("left"):
            self.angle += ANGLE_STEP

        if self.input.was_pressed("right"):
            self.angle -= ANGLE_STEP

        self.angle = max(
            MIN_ANGLE,
            min(MAX_ANGLE, self.angle),
        )

        # ------------------------------------------------------
        # Charge power
        # ------------------------------------------------------

        if self.input.is_pressed("space"):

            if not self.is_charging:
                self.is_charging = True
                self.charge_time = 0.0

            self.charge_time += dt

            self.power = MIN_POWER + (
                self.charge_time * CHARGE_SPEED * 1000
            )

            self.power = min(
                self.power,
                MAX_POWER,
            )

        # ------------------------------------------------------
        # Release SPACE → Shoot
        # ------------------------------------------------------

        elif self.is_charging:

            self.is_charging = False
            self._shoot()

    # ==========================================================
    # Shooting
    # ==========================================================

    def _shoot(self) -> None:
        """Shoot the basketball."""

        if self.ball is None:
            return

        if self.ball.in_motion:
            return

        radians = math.radians(self.angle)

        velocity_x = (
            math.cos(radians)
            * self.power
        )

        velocity_y = (
            -math.sin(radians)
            * self.power
        )

        self.ball.launch(
            velocity_x,
            velocity_y,
        )

        self.shots += 1

        self.previous_ball_y = self.ball.center[1]
        self.ball_was_above_rim = False

    # ==========================================================
    # Ball gameplay
    # ==========================================================

    def _update_ball(self, dt: float) -> None:
        """
        Handle basketball-specific gameplay.

        The framework Physics system is responsible for:

            gravity
            acceleration
            velocity
            position

        This method is responsible for:

            basket detection
            backboard collision
            ground collision
            shot completion
        """

        if self.ball is None:
            return

        if self.hoop is None:
            return

        # ------------------------------------------------------
        # Rim
        # ------------------------------------------------------

        rim_y = self.hoop.rim_top

        current_ball_y = self.ball.center[1]

        # Ball has travelled above the rim.
        if current_ball_y < rim_y:
            self.ball_was_above_rim = True

        # ------------------------------------------------------
        # Basket detection
        # ------------------------------------------------------

        if (
            self.ball_was_above_rim
            and self.ball.velocity.y > 0
            and self.previous_ball_y <= rim_y
            and current_ball_y >= rim_y
        ):
            ball_x = self.ball.center[0]

            if (
                self.hoop.rim_left
                <= ball_x
                <= self.hoop.rim_right
            ):
                self.score += 1

                self._reset_ball()

                return

        self.previous_ball_y = current_ball_y

        # ------------------------------------------------------
        # Backboard
        # ------------------------------------------------------

        self._handle_backboard_collision()

        # ------------------------------------------------------
        # Ground
        # ------------------------------------------------------

        self._handle_ground_collision()

        # ------------------------------------------------------
        # Screen boundaries
        # ------------------------------------------------------

        self._handle_screen_boundary()

    # ==========================================================
    # Backboard
    # ==========================================================

    def _handle_backboard_collision(self) -> None:
        """Handle collision between ball and backboard."""

        if self.ball is None:
            return

        if self.hoop is None:
            return

        if not self.ball.velocity.x > 0:
            return

        if not (
            self.ball.right
            >= self.hoop.backboard_left
        ):
            return

        if not (
            self.ball.left
            <= self.hoop.backboard_right
        ):
            return

        if not (
            self.ball.bottom
            >= self.hoop.backboard_top
        ):
            return

        if not (
            self.ball.top
            <= self.hoop.backboard_bottom
        ):
            return

        # Bounce off the backboard.
        self.ball.velocity.x *= -0.8

        # Move the ball slightly away from the board.
        self.ball.x = (
            self.hoop.backboard_left
            - self.ball.w
        )

    # ==========================================================
    # Ground
    # ==========================================================

    def _handle_ground_collision(self) -> None:
        """Handle collision between ball and ground."""

        if self.ball is None:
            return

        if self.ball.bottom < GROUND_Y:
            return

        # Place ball on top of ground.
        self.ball.y = (
            GROUND_Y
            - self.ball.h
        )

        # Bounce vertically.
        self.ball.velocity.y *= -0.65

        # Apply horizontal friction.
        self.ball.velocity.x *= 0.85

        # Stop very small bounces.
        if abs(self.ball.velocity.y) < 80:
            self._finish_shot()

    # ==========================================================
    # Screen boundary
    # ==========================================================

    def _handle_screen_boundary(self) -> None:
        """Finish a shot when the ball leaves the screen."""

        if self.ball is None:
            return

        if self.renderer is None:
            return

        surface = self.renderer.surface

        if (
            self.ball.right < 0
            or self.ball.left > surface.get_width()
            or self.ball.top
            > surface.get_height() + 100
        ):
            self._finish_shot()

    # ==========================================================
    # Shot lifecycle
    # ==========================================================

    def _finish_shot(self) -> None:
        """Finish the current shot."""

        if self.ball is None:
            return

        self._reset_ball()

        if self.shots >= MAX_SHOTS:
            self.state = self.GAME_OVER

    def _reset_ball(self) -> None:
        """Return the ball to the player's shooting position."""

        if self.ball is None:
            return

        if self.player is None:
            return

        self.ball.reset(
            self.player.right,
            self.player.y + 20,
        )

        self.previous_ball_y = self.ball.center[1]
        self.ball_was_above_rim = False

    # ==========================================================
    # Rendering
    # ==========================================================

    def render(self) -> None:
        """Render the current game state."""

        if self.renderer is None:
            return

        surface = self.renderer.surface

        surface.fill(BACKGROUND_COLOR)

        # ------------------------------------------------------
        # Ground
        # ------------------------------------------------------

        self._draw_ground(surface)

        # ------------------------------------------------------
        # Start screen
        # ------------------------------------------------------

        if self.state == self.START:
            self._render_start(surface)
            return

        # ------------------------------------------------------
        # Game
        # ------------------------------------------------------

        self._draw_hoop(surface)
        self._draw_player(surface)
        self._draw_ball(surface)
        self._draw_aim_arrow(surface)
        self._draw_hud(surface)

        # ------------------------------------------------------
        # Game over
        # ------------------------------------------------------

        if self.state == self.GAME_OVER:
            self._render_game_over(surface)

    # ==========================================================
    # Ground rendering
    # ==========================================================

    def _draw_ground(self, surface) -> None:
        """Draw the floor."""

        pygame.draw.rect(
            surface,
            GROUND_COLOR,
            (
                0,
                GROUND_Y,
                surface.get_width(),
                surface.get_height()
                - GROUND_Y,
            ),
        )

    # ==========================================================
    # Player rendering
    # ==========================================================

    def _draw_player(self, surface) -> None:
        """Draw the player."""

        if self.player is None:
            return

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

    # ==========================================================
    # Ball rendering
    # ==========================================================

    def _draw_ball(self, surface) -> None:
        """Draw the basketball."""

        if self.ball is None:
            return

        pygame.draw.circle(
            surface,
            BALL_COLOR,
            (
                int(self.ball.center[0]),
                int(self.ball.center[1]),
            ),
            BALL_RADIUS,
        )

    # ==========================================================
    # Hoop rendering
    # ==========================================================

    def _draw_hoop(self, surface) -> None:
        """Draw the hoop and backboard."""

        if self.hoop is None:
            return

        # ------------------------------------------------------
        # Backboard
        # ------------------------------------------------------

        pygame.draw.rect(
            surface,
            BACKBOARD_COLOR,
            (
                int(self.hoop.backboard_x),
                int(self.hoop.backboard_y),
                15,
                BACKBOARD_HEIGHT,
            ),
        )

        # ------------------------------------------------------
        # Rim
        # ------------------------------------------------------

        pygame.draw.rect(
            surface,
            HOOP_COLOR,
            (
                int(self.hoop.x),
                int(self.hoop.y),
                HOOP_WIDTH,
                HOOP_HEIGHT,
            ),
        )

    # ==========================================================
    # HUD
    # ==========================================================

    def _draw_hud(self, surface) -> None:
        """Draw score, shots, angle, and power."""

        if self.font is None:
            return

        score = self.font.render(
            f"Score: {self.score}",
            True,
            TEXT_COLOR,
        )

        shots = self.font.render(
            f"Shots: {self.shots}/{MAX_SHOTS}",
            True,
            TEXT_COLOR,
        )

        surface.blit(
            score,
            (20, 20),
        )

        surface.blit(
            shots,
            (180, 20),
        )

        if self.is_charging:
            power_text = self.font.render(
                "CHARGING...",
                True,
                TEXT_COLOR,
            )

            surface.blit(
                power_text,
                (20, 60),
            )

        # ------------------------------------------------------
        # Instructions
        # ------------------------------------------------------

        instructions = self.font.render(
            "LEFT/RIGHT: Aim   "
            "UP/DOWN: Power   "
            "SPACE: Shoot",
            True,
            TEXT_COLOR,
        )

        surface.blit(
            instructions,
            (
                20,
                surface.get_height() - 45,
            ),
        )

    # ==========================================================
    # Start screen
    # ==========================================================

    def _render_start(self, surface) -> None:
        """Render the start screen."""

        if (
            self.large_font is None
            or self.font is None
        ):
            return

        self._draw_centered_text(
            surface,
            "BASKETBALL",
            self.large_font,
            240,
        )

        self._draw_centered_text(
            surface,
            "Press SPACE to Start",
            self.font,
            330,
        )

        self._draw_centered_text(
            surface,
            "LEFT / RIGHT: Aim    "
            "UP / DOWN: Power",
            self.font,
            390,
        )

    # ==========================================================
    # Game over
    # ==========================================================

    def _render_game_over(self, surface) -> None:
        """Render the game-over screen."""

        if (
            self.large_font is None
            or self.font is None
        ):
            return

        self._draw_centered_text(
            surface,
            "GAME OVER",
            self.large_font,
            230,
        )

        self._draw_centered_text(
            surface,
            f"Score: {self.score} / {MAX_SHOTS}",
            self.font,
            320,
        )

        self._draw_centered_text(
            surface,
            "Press R to Replay",
            self.font,
            380,
        )

        self._draw_centered_text(
            surface,
            "Press ESC to Quit",
            self.font,
            430,
        )

    # ==========================================================
    # Text helper
    # ==========================================================

    def _draw_centered_text(
        self,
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

    def _draw_aim_arrow(self, surface) -> None:
        """Draw the player's aiming and power arrow."""

        if self.player is None:
            return

        if self.ball is None or self.ball.in_motion:
            return

        start_x = self.ball.center[0]
        start_y = self.ball.center[1]

        radians = math.radians(self.angle)

        # Convert power into visual arrow length.
        arrow_length = 80 + (
            (self.power - MIN_POWER)
            / (MAX_POWER - MIN_POWER)
        ) * 180

        end_x = start_x + math.cos(radians) * arrow_length
        end_y = start_y - math.sin(radians) * arrow_length

        # Main arrow line
        pygame.draw.line(
            surface,
            TEXT_COLOR,
            (int(start_x), int(start_y)),
            (int(end_x), int(end_y)),
            5,
        )

        # Arrow head
        head_length = 15
        head_angle = math.radians(30)

        left_x = end_x - math.cos(
            radians - head_angle
        ) * head_length

        left_y = end_y + math.sin(
            radians - head_angle
        ) * head_length

        right_x = end_x - math.cos(
            radians + head_angle
        ) * head_length

        right_y = end_y + math.sin(
            radians + head_angle
        ) * head_length

        pygame.draw.line(
            surface,
            TEXT_COLOR,
            (int(end_x), int(end_y)),
            (int(left_x), int(left_y)),
            5,
        )

        pygame.draw.line(
            surface,
            TEXT_COLOR,
            (int(end_x), int(end_y)),
            (int(right_x), int(right_y)),
            5,
        )