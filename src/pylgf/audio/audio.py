"""Abstract audio interface."""

from __future__ import annotations

from abc import ABC, abstractmethod

from .sound import Sound


class Audio(ABC):
    """Plays sounds. Implement this for a specific backend."""

    @abstractmethod
    def play(self, sound: Sound) -> None:
        """Play a sound once, without blocking."""
        raise NotImplementedError
