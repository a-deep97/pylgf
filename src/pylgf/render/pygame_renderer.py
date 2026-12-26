"""
Pygame renderer implementation.

This module contains all Pygame-specific rendering logic.

The renderer currently supports basic rectangle rendering and is
intended to provide the initial rendering backend for the framework.
"""

from __future__ import annotations

from typing import Any

import pygame

from .renderer import Renderer


class PygameRenderer(Renderer):
    """
    Renderer implementation using Pygame.

    Parameters
    ----------
    surface:
        Pygame surface on which the game is rendered.

    background:
        Background color used when clearing the frame.
    """

    def __init__(
        self,
        surface: pygame.Surface,
        background: tuple[int, int, int] = (0, 0, 0),
    ):
        self.surface = surface
        self.background = background
        self._fonts = {}

    # ==============================================================
    # Frame lifecycle
    # ==============================================================

    def begin_frame(self) -> None:
        """
        Prepare the renderer for a new frame.
        """

        self.clear()

    def end_frame(self) -> None:
        """
        Finish the frame.

        PygameRenderer presents the completed frame by updating
        the display.
        """

        pygame.display.flip()

    # ==============================================================
    # Clearing
    # ==============================================================

    def clear(self) -> None:
        """
        Clear the entire rendering surface.
        """

        self.surface.fill(self.background)

    # ==============================================================
    # Rendering
    # ==============================================================

    def draw(
        self,
        entities: list[Any],
    ) -> None:
        """
        Render all visible entities.

        Currently entities are rendered as simple rectangles.

        Entities are expected to provide:

            entity.pos.x
            entity.pos.y
            entity.w
            entity.h
            entity.color
            entity.alive
        """

        for entity in entities:

            if not getattr(entity, "alive", True):
                continue

            x = entity.pos.x
            y = entity.pos.y

            width = entity.w
            height = entity.h

            color = getattr(
                entity,
                "color",
                (255, 255, 255),
            )

            pygame.draw.rect(
                self.surface,
                color,
                pygame.Rect(
                    int(x),
                    int(y),
                    int(width),
                    int(height),
                ),
            )

    # ==============================================================
    # Primitives
    # ==============================================================

    def draw_rect(self, x, y, width, height, color) -> None:
        pygame.draw.rect(self.surface, color, (int(x), int(y), int(width), int(height)))

    def draw_circle(self, x, y, radius, color) -> None:
        pygame.draw.circle(self.surface, color, (int(x), int(y)), int(radius))

    def draw_text(self, text, x, y, color, size=30, center=False) -> None:
        if size not in self._fonts:
            self._fonts[size] = pygame.font.Font(None, size)
        image = self._fonts[size].render(text, True, color)
        anchor = {"center" if center else "topleft": (int(x), int(y))}
        self.surface.blit(image, image.get_rect(**anchor))
