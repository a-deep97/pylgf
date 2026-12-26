"""Pygame audio implementation."""

from __future__ import annotations

import warnings

import pygame

from .audio import Audio
from .sound import Sound


class PygameAudio(Audio):
    """Plays sounds through pygame.mixer, loading each file once."""

    def __init__(self) -> None:
        self._sounds = {}
        self._disabled = False

    def play(self, sound: Sound) -> None:
        if not self._ready():
            return

        key = str(sound.path)

        if key not in self._sounds:
            self._sounds[key] = pygame.mixer.Sound(key)

        channel = self._sounds[key].play()

        # None means every channel is busy, so this sound is skipped.
        if channel is not None:
            channel.set_volume(sound.volume)

    def _ready(self) -> bool:
        """Start the mixer if needed. A missing audio device is not fatal."""

        if self._disabled:
            return False

        if not pygame.mixer.get_init():
            try:
                pygame.mixer.init()
            except pygame.error as error:
                warnings.warn(f"Audio disabled: {error}")
                self._disabled = True
                return False

        return True
