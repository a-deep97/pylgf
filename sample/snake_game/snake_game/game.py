"""Snake game implementation."""

from __future__ import annotations

import pygame

from pylgf.core import Game

from .constants import (
    BACKGROUND_COLOR,
    CELL_SIZE,
    FOOD_COLOR,
    GRID_HEIGHT,
    GRID_WIDTH,
    SNAKE_COLOR,
    SNAKE_HEAD_COLOR,
    TEXT_COLOR,
)
from .food import Food
from .snake import Snake


class SnakeGame(Game):
    """A simple Snake game built using pylgf."""

    START = "start"
    PLAYING = "playing"
    GAME_OVER = "game_over"

    def __init__(self) -> None:
        super().__init__()

        self.state = self.START

        self.snake: Snake | None = None
        self.food: Food | None = None

        self.score = 0

        self.move_timer = 0.0
        self.move_interval = 0.1

        self.font = None
        self.large_font = None

    # ==========================================================
    # Game lifecycle
    # ==========================================================

    def initialize(self) -> None:
        """Initialize game resources."""

        self.font = pygame.font.Font(None, 36)
        self.large_font = pygame.font.Font(None, 72)

    def setup(self) -> None:
        """Start a new Snake round."""

        # ------------------------------------------------------
        # Reset game state
        # ------------------------------------------------------

        self.score = 0
        self.move_timer = 0.0

        self.state = self.START

        # ------------------------------------------------------
        # Create snake
        # ------------------------------------------------------

        start_x = GRID_WIDTH // 2
        start_y = GRID_HEIGHT // 2

        self.snake = Snake(
            start_x,
            start_y,
        )

        # ------------------------------------------------------
        # Create food
        # ------------------------------------------------------

        self.food = Food(
            GRID_WIDTH,
            GRID_HEIGHT,
            cell_size=CELL_SIZE,
        )

        # ------------------------------------------------------
        # Register entities with the framework
        # ------------------------------------------------------

        self.entities.clear()

        self.entities.append(self.snake)
        self.entities.append(self.food)

        # ------------------------------------------------------
        # Spawn food
        # ------------------------------------------------------

        self.food.respawn(
            set(self.snake.segments)
        )

    def teardown(self) -> None:
        """Clean up the current round."""

        self.snake = None
        self.food = None

        self.entities.clear()

    # ==========================================================
    # Update
    # ==========================================================

    def update(
        self,
        dt: float,
    ) -> None:
        """Update game logic."""

        if self.state == self.START:
            self._update_start()
            return

        if self.state == self.GAME_OVER:
            self._update_game_over()
            return

        if self.state != self.PLAYING:
            return

        self._process_input()

        self.move_timer += dt

        if self.move_timer >= self.move_interval:
            self.move_timer = 0.0
            self._move_snake()

    # ==========================================================
    # Input
    # ==========================================================

    def _process_input(self) -> None:
        """Process player input."""

        if self.input is None:
            return

        if self.snake is None:
            return

        # ------------------------------------------------------
        # Up
        # ------------------------------------------------------

        if (
            self.input.was_pressed("up")
            or self.input.was_pressed("w")
        ):
            self.snake.set_direction((0, -1))

        # ------------------------------------------------------
        # Down
        # ------------------------------------------------------

        elif (
            self.input.was_pressed("down")
            or self.input.was_pressed("s")
        ):
            self.snake.set_direction((0, 1))

        # ------------------------------------------------------
        # Left
        # ------------------------------------------------------

        elif (
            self.input.was_pressed("left")
            or self.input.was_pressed("a")
        ):
            self.snake.set_direction((-1, 0))

        # ------------------------------------------------------
        # Right
        # ------------------------------------------------------

        elif (
            self.input.was_pressed("right")
            or self.input.was_pressed("d")
        ):
            self.snake.set_direction((1, 0))

    # ==========================================================
    # Start screen
    # ==========================================================

    def _update_start(self) -> None:
        """Process start-screen input."""

        if self.input is None:
            return

        if (
            self.input.was_pressed("space")
            or self.input.was_pressed("enter")
        ):
            self.state = self.PLAYING

    # ==========================================================
    # Game-over screen
    # ==========================================================

    def _update_game_over(self) -> None:
        """Process game-over input."""

        if self.input is None:
            return

        if self.input.was_pressed("r"):
            self.setup()
            self.state = self.PLAYING

        elif self.input.was_pressed("escape"):
            self.engine.stop()

    # ==========================================================
    # Snake logic
    # ==========================================================

    def _move_snake(self) -> None:
        """Move the snake and process collisions."""

        if self.snake is None:
            return

        if self.food is None:
            return

        # ------------------------------------------------------
        # Move snake
        # ------------------------------------------------------

        new_head = self.snake.move()

        x, y = new_head

        # ------------------------------------------------------
        # Wall collision
        # ------------------------------------------------------

        if (
            x < 0
            or x >= GRID_WIDTH
            or y < 0
            or y >= GRID_HEIGHT
        ):
            self._game_over()
            return

        # ------------------------------------------------------
        # Self collision
        # ------------------------------------------------------

        if self.snake.collides_with_self():
            self._game_over()
            return

        # ------------------------------------------------------
        # Food collision
        # ------------------------------------------------------

        if new_head == self.food.grid_position:

            self.score += 1

            self.food.respawn(
                set(self.snake.segments)
            )

        else:

            self.snake.remove_tail()

    # ==========================================================
    # Game over
    # ==========================================================

    def _game_over(self) -> None:
        """Transition to the game-over state."""

        self.state = self.GAME_OVER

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
        # Start screen
        # ------------------------------------------------------

        if self.state == self.START:
            self._render_start(surface)
            return

        # ------------------------------------------------------
        # Game
        # ------------------------------------------------------

        self._render_game(surface)

        # ------------------------------------------------------
        # Game over
        # ------------------------------------------------------

        if self.state == self.GAME_OVER:
            self._render_game_over(surface)

    # ==========================================================
    # Start screen rendering
    # ==========================================================

    def _render_start(
        self,
        surface,
    ) -> None:
        """Render the start screen."""

        if self.large_font is None:
            return

        if self.font is None:
            return

        self._draw_centered_text(
            surface,
            "SNAKE",
            self.large_font,
            220,
        )

        self._draw_centered_text(
            surface,
            "Press SPACE to Start",
            self.font,
            320,
        )

        self._draw_centered_text(
            surface,
            "Arrow Keys / WASD to Move",
            self.font,
            370,
        )

    # ==========================================================
    # Game rendering
    # ==========================================================

    def _render_game(
        self,
        surface,
    ) -> None:
        """Render active gameplay."""

        if self.snake is None:
            return

        if self.food is None:
            return

        # ------------------------------------------------------
        # Snake
        # ------------------------------------------------------

        for index, (x, y) in enumerate(
            self.snake.segments
        ):

            if index == 0:
                color = SNAKE_HEAD_COLOR
            else:
                color = SNAKE_COLOR

            pygame.draw.rect(
                surface,
                color,
                (
                    x * CELL_SIZE,
                    y * CELL_SIZE,
                    CELL_SIZE - 1,
                    CELL_SIZE - 1,
                ),
            )

        # ------------------------------------------------------
        # Food
        # ------------------------------------------------------

        food_x, food_y = self.food.grid_position

        pygame.draw.rect(
            surface,
            FOOD_COLOR,
            (
                food_x * CELL_SIZE,
                food_y * CELL_SIZE,
                CELL_SIZE - 1,
                CELL_SIZE - 1,
            ),
        )

        # ------------------------------------------------------
        # Score
        # ------------------------------------------------------

        if self.font is None:
            return

        score_surface = self.font.render(
            f"Score: {self.score}",
            True,
            TEXT_COLOR,
        )

        surface.blit(
            score_surface,
            (10, 10),
        )

    # ==========================================================
    # Game over rendering
    # ==========================================================

    def _render_game_over(
        self,
        surface,
    ) -> None:
        """Render game-over overlay."""

        if self.large_font is None:
            return

        if self.font is None:
            return

        self._draw_centered_text(
            surface,
            "GAME OVER",
            self.large_font,
            220,
        )

        self._draw_centered_text(
            surface,
            f"Score: {self.score}",
            self.font,
            300,
        )

        self._draw_centered_text(
            surface,
            "Press R to Replay",
            self.font,
            360,
        )

        self._draw_centered_text(
            surface,
            "Press ESC to Quit",
            self.font,
            400,
        )

    # ==========================================================
    # Text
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