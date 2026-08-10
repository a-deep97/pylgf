"""
Pygame window implementation.

Responsible for creating, configuring, and closing the game window.

Rendering logic belongs to PygameRenderer.
Input handling belongs to PygameInput.
"""

from __future__ import annotations

import pygame


class PygameWindow:
    """
    Represents the application's game window.

    Parameters
    ----------
    width:
        Window width in pixels.

    height:
        Window height in pixels.

    title:
        Window title.

    resizable:
        Whether the user can resize the window.

    Example
    -------
        window = PygameWindow(
            width=800,
            height=600,
            title="My Game",
        )

        window.create()

        surface = window.surface
    """

    def __init__(
        self,
        width: int = 640,
        height: int = 400,
        title: str = "Game",
        resizable: bool = False,
    ):
        if width <= 0:
            raise ValueError(
                "Window width must be greater than zero."
            )

        if height <= 0:
            raise ValueError(
                "Window height must be greater than zero."
            )

        self.width = width
        self.height = height
        self.title = title
        self.resizable = resizable

        self._surface: pygame.Surface | None = None

    # ==============================================================
    # Lifecycle
    # ==============================================================

    def create(self) -> None:
        """
        Create the Pygame window.

        Raises
        ------
        RuntimeError
            If the Pygame display has not been initialized.
        """

        if self._surface is not None:
            return

        if not pygame.get_init():
            raise RuntimeError(
                "Pygame must be initialized before creating "
                "a window. Call PygameApplication.start() first."
            )

        flags = 0

        if self.resizable:
            flags |= pygame.RESIZABLE

        self._surface = pygame.display.set_mode(
            (self.width, self.height),
            flags,
        )

        pygame.display.set_caption(
            self.title
        )

    def close(self) -> None:
        """
        Close the window.

        The Pygame runtime itself is not shut down here.
        """

        if self._surface is None:
            return

        pygame.display.quit()

        self._surface = None

    # ==============================================================
    # Properties
    # ==============================================================

    @property
    def surface(self) -> pygame.Surface:
        """
        Return the underlying Pygame rendering surface.

        Raises
        ------
        RuntimeError
            If the window has not been created.
        """

        if self._surface is None:
            raise RuntimeError(
                "Window has not been created. "
                "Call create() first."
            )

        return self._surface

    @property
    def is_open(self) -> bool:
        """
        Return True if the window currently exists.
        """

        return self._surface is not None

    # ==============================================================
    # Window operations
    # ==============================================================

    def set_title(
        self,
        title: str,
    ) -> None:
        """
        Change the window title.
        """

        self.title = title

        if self._surface is not None:
            pygame.display.set_caption(
                self.title
            )

    def resize(
        self,
        width: int,
        height: int,
    ) -> None:
        """
        Resize the window.

        This recreates the underlying Pygame display surface.
        """

        if width <= 0:
            raise ValueError(
                "Window width must be greater than zero."
            )

        if height <= 0:
            raise ValueError(
                "Window height must be greater than zero."
            )

        self.width = width
        self.height = height

        if self._surface is None:
            return

        flags = 0

        if self.resizable:
            flags |= pygame.RESIZABLE

        self._surface = pygame.display.set_mode(
            (self.width, self.height),
            flags,
        )

        pygame.display.set_caption(
            self.title
        )