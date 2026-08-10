"""
Input abstraction for the game framework.

This module contains no platform-specific implementation.

Game implementations should interact with input through this
interface rather than directly using Pygame or another backend.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any


class Input(ABC):
    """
    Abstract input interface.

    Concrete implementations translate platform-specific input
    events into this common interface.

    Example
    -------

        if game.input.is_pressed("left"):
            player.move_left()

        if game.input.was_pressed("space"):
            player.jump()
    """

    @abstractmethod
    def process_events(self, events: list[Any]) -> None:
        """
        Process platform input events for the current frame.

        The Engine provides the events to the input implementation.

        Parameters
        ----------
        events:
            Collection of platform-specific input events.
        """
        raise NotImplementedError

    @abstractmethod
    def update(self) -> None:
        """
        Update the current input state.

        Called once per frame after process_events().
        """
        raise NotImplementedError

    @abstractmethod
    def is_pressed(self, key: str) -> bool:
        """
        Return True while a key is currently held down.

        This may return True across multiple frames.

        Parameters
        ----------
        key:
            Framework-defined key name.
        """
        raise NotImplementedError

    @abstractmethod
    def was_pressed(self, key: str) -> bool:
        """
        Return True only on the frame when the key was pressed.
        """
        raise NotImplementedError

    @abstractmethod
    def was_released(self, key: str) -> bool:
        """
        Return True only on the frame when the key was released.
        """
        raise NotImplementedError

    @abstractmethod
    def mouse_position(self) -> tuple[int, int]:
        """
        Return the current mouse position.

        Returns
        -------
        tuple[int, int]
            X and Y coordinates.
        """
        raise NotImplementedError

    @abstractmethod
    def mouse_button_pressed(self, button: int) -> bool:
        """
        Return True while a mouse button is held.

        Parameters
        ----------
        button:
            Framework mouse button number.
        """
        raise NotImplementedError

    @abstractmethod
    def mouse_button_was_pressed(self, button: int) -> bool:
        """
        Return True on the frame when a mouse button was pressed.
        """
        raise NotImplementedError

    @abstractmethod
    def mouse_button_was_released(self, button: int) -> bool:
        """
        Return True on the frame when a mouse button was released.
        """
        raise NotImplementedError