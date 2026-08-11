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

    # ==============================================================
    # Game lifecycle
    # ==============================================================

    def initialize(self) -> None:
        """Initialize game resources."""

        self.font = pygame.font.Font(None, 36)
        self.large_font = pygame.font.Font(None, 72)

    def setup(self) -> None:
        """Start a new Snake round."""

        start_x = GRID_WIDTH // 2
        start_y = GRID_HEIGHT // 2

        self.snake = Snake(
            start_x,
            start_y,
        )

        self.food = Food(
            GRID_WIDTH,
            GRID_HEIGHT,
        )

        self.score = 0
        self.move_timer = 0.0

        self.food.respawn(
            set(self.snake.segments)
        )

        self.state = self.START

    def teardown(self) -> None:
        """Clean up the current round."""

        pass

    # ==============================================================
    # Update
    # ==============================================================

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

    # ==============================================================
    # Input
    # ==============================================================

    def _process_input(self) -> None:
        """Process player input."""

        if self.input is None:
            return

        if (
            self.input.was_pressed("up")
            or self.input.was_pressed("w")
        ):
            self.snake.set_direction((0, -1))

        elif (
            self.input.was_pressed("down")
            or self.input.was_pressed("s")
        ):
            self.snake.set_direction((0, 1))

        elif (
            self.input.was_pressed("left")
            or self.input.was_pressed("a")
        ):
            self.snake.set_direction((-1, 0))

        elif (
            self.input.was_pressed("right")
            or self.input.was_pressed("d")
        ):
            self.snake.set_direction((1, 0))

    def _update_start(self) -> None:
        """Process start screen input."""

        if self.input is None:
            return

        if (
            self.input.was_pressed("space")
            or self.input.was_pressed("enter")
        ):
            self.state = self.PLAYING

    def _update_game_over(self) -> None:
        """Process game-over input."""

        if self.input is None:
            return

        if self.input.was_pressed("r"):
            self.setup()
            self.state = self.PLAYING

        elif self.input.was_pressed("escape"):
            self.engine.stop()

    # ==============================================================
    # Snake logic
    # ==============================================================

    def _move_snake(self) -> None:
        """Move the snake and process collisions."""

        if self.snake is None:
            return

        if self.food is None:
            return

        new_head = self.snake.move()

        x, y = new_head

        # ----------------------------------------------------------
        # Wall collision
        # ----------------------------------------------------------

        if (
            x < 0
            or x >= GRID_WIDTH
            or y < 0
            or y >= GRID_HEIGHT
        ):
            self._game_over()
            return

        # ----------------------------------------------------------
        # Self collision
        # ----------------------------------------------------------

        if self.snake.collides_with_self():
            self._game_over()
            return

        # ----------------------------------------------------------
        # Food
        # ----------------------------------------------------------

        if new_head == self.food.grid_position:

            self.score += 1

            self.food.respawn(
                set(self.snake.segments)
            )

        else:

            self.snake.remove_tail()

    def _game_over(self) -> None:
        """Transition to the game-over state."""

        self.state = self.GAME_OVER

    # ==============================================================
    # Rendering
    # ==============================================================

    def render(self) -> None:
        """Render the current game state."""

        if self.renderer is None:
            return

        surface = self.renderer.surface

        surface.fill(BACKGROUND_COLOR)

        if self.state == self.START:
            self._render_start(surface)
            return

        self._render_game(surface)

        if self.state == self.GAME_OVER:
            self._render_game_over(surface)

    def _render_start(
        self,
        surface,
    ) -> None:
        """Render the start screen."""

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

    def _render_game(
        self,
        surface,
    ) -> None:
        """Render active gameplay."""

        if self.snake is None:
            return

        if self.food is None:
            return

        # ----------------------------------------------------------
        # Snake
        # ----------------------------------------------------------

        for index, (x, y) in enumerate(
            self.snake.segments
        ):
            color = (
                SNAKE_HEAD_COLOR
                if index == 0
                else SNAKE_COLOR
            )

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

        # ----------------------------------------------------------
        # Food
        # ----------------------------------------------------------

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

        # ----------------------------------------------------------
        # Score
        # ----------------------------------------------------------

        score_surface = self.font.render(
            f"Score: {self.score}",
            True,
            TEXT_COLOR,
        )

        surface.blit(
            score_surface,
            (10, 10),
        )

    def _render_game_over(
        self,
        surface,
    ) -> None:
        """Render game-over overlay."""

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
            )
        )

        surface.blit(
            rendered,
            rect,
        )