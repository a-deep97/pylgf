"""
Pygame application lifecycle.

Responsible for initializing and shutting down Pygame.

This module does not create or manage a game window.
Window management belongs to window.py.
"""

from __future__ import annotations

import pygame


class PygameApplication:
    """
    Manages the lifecycle of the Pygame runtime.

    The application must be started before creating a PygameWindow.

    Example
    -------
        application = PygameApplication()

        application.start()

        # Create windows / run the game here.

        application.stop()
    """

    def __init__(self):
        self._running = False

    # ==============================================================
    # Lifecycle
    # ==============================================================

    def start(self) -> None:
        """
        Initialize Pygame.

        Calling start() more than once has no effect.
        """

        if self._running:
            return

        pygame.init()

        self._running = True

    def stop(self) -> None:
        """
        Shut down Pygame.

        Calling stop() when the application is already stopped
        has no effect.
        """

        if not self._running:
            return

        pygame.quit()

        self._running = False

    # ==============================================================
    # State
    # ==============================================================

    @property
    def running(self) -> bool:
        """
        Return True if the Pygame runtime is active.
        """

        return self._running

    # ==============================================================
    # Context manager support
    # ==============================================================

    def __enter__(self) -> PygameApplication:
        """
        Allow:

            with PygameApplication():
                ...
        """

        self.start()

        return self

    def __exit__(
        self,
        exc_type,
        exc_value,
        traceback,
    ) -> None:
        """
        Automatically shut down Pygame when leaving the context.
        """

        self.stop()