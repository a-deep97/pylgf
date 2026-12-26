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
from .visuals import Sprite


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
        self._images = {}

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
        Draw all living entities.

        An entity with a Sprite visual is drawn as that image. Any other
        entity is drawn as a rectangle in its ``color`` (white by default).
        """

        for entity in entities:

            if not getattr(entity, "alive", True):
                continue

            visual = getattr(entity, "visual", None)

            if isinstance(visual, Sprite):
                self._draw_sprite(entity, visual)
            else:
                self.draw_rect(
                    entity.x,
                    entity.y,
                    entity.w,
                    entity.h,
                    getattr(entity, "color", (255, 255, 255)),
                )

    def _draw_sprite(self, entity: Any, sprite: Sprite) -> None:
        image = self._load_image(sprite.path, (int(entity.w), int(entity.h)))

        if sprite.flip_x:
            image = pygame.transform.flip(image, True, False)

        self.surface.blit(
            image,
            (int(entity.x + sprite.offset_x), int(entity.y + sprite.offset_y)),
        )

    def _load_image(self, path, size: tuple[int, int]) -> pygame.Surface:
        """Load and scale an image once. A missing file raises an error."""

        key = (str(path), size)

        if key not in self._images:
            image = pygame.image.load(path).convert_alpha()
            self._images[key] = pygame.transform.scale(image, size)

        return self._images[key]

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
