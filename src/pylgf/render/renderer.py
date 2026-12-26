"""
Renderer — abstract rendering interface for the game framework.

This module intentionally contains no Pygame-specific code.

Game implementations should interact with rendering through the
framework abstractions rather than directly depending on Pygame.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any


class Renderer(ABC):
    """
    Abstract renderer interface.

    A concrete renderer is responsible for translating game entities
    into visual output.

    The framework does not assume a particular rendering backend.

    Possible implementations:

        PygameRenderer
        OpenGLRenderer
        WebRenderer
        ...
    """

    @abstractmethod
    def begin_frame(self) -> None:
        """
        Prepare the renderer for a new frame.

        Called once before entities are rendered.
        """
        raise NotImplementedError

    @abstractmethod
    def draw(
        self,
        entities: list[Any],
    ) -> None:
        """
        Render the current game entities.

        Parameters
        ----------
        entities:
            Entities that should be rendered.
        """
        raise NotImplementedError

    @abstractmethod
    def end_frame(self) -> None:
        """
        Finish the current frame.

        Called once after all entities have been rendered.
        """
        raise NotImplementedError

    @abstractmethod
    def clear(self) -> None:
        """
        Clear the current rendering surface.
        """
        raise NotImplementedError

    # Drawing primitives. Not abstract, so existing renderers keep working.

    def draw_rect(self, x, y, width, height, color) -> None:
        """Draw a filled rectangle."""
        raise NotImplementedError

    def draw_circle(self, x, y, radius, color) -> None:
        """Draw a filled circle centred on (x, y)."""
        raise NotImplementedError

    def draw_text(self, text, x, y, color, size=30, center=False) -> None:
        """Draw text with its top-left corner, or its centre, at (x, y)."""
        raise NotImplementedError
