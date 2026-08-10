"""
Pygame renderer.

Responsible only for drawing game entities to a Pygame surface.
"""

from __future__ import annotations

import pygame


class PygameRenderer:
    """
    Basic Pygame renderer.

    The renderer knows nothing about Game or Engine.
    It only receives a surface and a collection of entities.
    """

    def __init__(
        self,
        background_color="black",
    ):
        self.background_color = background_color

    def draw(
        self,
        screen: pygame.Surface,
        entities,
    ):
        """
        Render all alive entities.
        """

        screen.fill(self.background_color)

        for entity in entities:

            if not getattr(
                entity,
                "alive",
                True,
            ):
                continue

            self.draw_entity(
                screen,
                entity,
            )

        pygame.display.flip()

    def draw_entity(
        self,
        screen: pygame.Surface,
        entity,
    ):
        """
        Draw an individual entity.

        Default implementation draws a rectangle.
        """

        position = getattr(
            entity,
            "pos",
            None,
        )

        if position is None:
            return

        color = getattr(
            entity,
            "color",
            "white",
        )

        width = getattr(
            entity,
            "w",
            0,
        )

        height = getattr(
            entity,
            "h",
            0,
        )

        pygame.draw.rect(
            screen,
            color,
            (
                position.x,
                position.y,
                width,
                height,
            ),
        )