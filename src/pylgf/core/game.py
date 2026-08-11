"""
Game — base contract for games built using the framework.

A game implementation should inherit from Game and implement the
four lifecycle hooks:

    initialize()
    setup()
    update(dt)
    teardown()

The framework Engine owns the lifecycle and calls these methods.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .engine import Engine


class Game(ABC):
    """
    Base class for all games built with the framework.

    Game implementations should contain game-specific logic here.
    The framework itself never imports concrete game implementations.
    """

    def __init__(self):
        # ----------------------------------------------------------
        # Framework references
        # ----------------------------------------------------------

        self.engine: Engine | None = None

        # Injected framework subsystems.
        #
        # These are assigned by Engine.run().
        self.physics = None
        self.input = None
        self.renderer = None

        # ----------------------------------------------------------
        # Game state
        # ----------------------------------------------------------

        self.entities = []

    # ==============================================================
    # Lifecycle
    # ==============================================================

    @abstractmethod
    def initialize(self) -> None:
        """
        Application-level initialization.

        Called exactly once when Engine.run() starts the game.

        Use this for resources/configuration that should survive
        across multiple rounds.

        Examples:
            - Load assets
            - Create persistent objects
            - Configure game systems
            - Initialize score/settings
        """
        raise NotImplementedError

    @abstractmethod
    def setup(self) -> None:
        """
        Round-level initialization.

        Called every time a new round starts.

        Examples:
            - Create player
            - Create enemies
            - Reset level
            - Reset score/state
        """
        raise NotImplementedError

    @abstractmethod
    def update(self, dt: float) -> None:
        """
        Update the game for one frame.

        Parameters
        ----------
        dt:
            Time elapsed since the previous update, in seconds.
        """
        raise NotImplementedError

    @abstractmethod
    def teardown(self) -> None:
        """
        Round-level cleanup.

        Called when the current round ends.

        Use this for round-specific cleanup or to create a final
        state such as a Game Over screen.
        """
        raise NotImplementedError

    @abstractmethod
    def render(self) -> None:
        """Draw the current game."""
        pass