from __future__ import annotations

import pygame

from .input import Input


class GameInput(Input):
    """Default keyboard and mouse input implementation."""

    KEY_MAP = {
        pygame.K_LEFT: "left",
        pygame.K_RIGHT: "right",
        pygame.K_UP: "up",
        pygame.K_DOWN: "down",
        pygame.K_SPACE: "space",
        pygame.K_RETURN: "enter",
        pygame.K_ESCAPE: "escape",
        pygame.K_r: "r",
        pygame.K_w: "w",
        pygame.K_a: "a",
        pygame.K_s: "s",
        pygame.K_d: "d",
        pygame.K_f: "f",
    }

    def __init__(self):
        self._pressed = set()
        self._just_pressed = set()
        self._just_released = set()

        self._mouse_pressed = set()
        self._mouse_just_pressed = set()
        self._mouse_just_released = set()
        self._mouse_position = (0, 0)

    def process_events(self, events):
        for event in events:

            # ----------------------------
            # Keyboard
            # ----------------------------

            if event.type == pygame.KEYDOWN:

                action = self.KEY_MAP.get(event.key)

                if action is not None:
                    self._pressed.add(action)
                    self._just_pressed.add(action)

            elif event.type == pygame.KEYUP:

                action = self.KEY_MAP.get(event.key)

                if action is not None:
                    self._pressed.discard(action)
                    self._just_released.add(action)

            # ----------------------------
            # Mouse
            # ----------------------------

            elif event.type == pygame.MOUSEBUTTONDOWN:

                self._mouse_pressed.add(event.button)
                self._mouse_just_pressed.add(event.button)

            elif event.type == pygame.MOUSEBUTTONUP:

                self._mouse_pressed.discard(event.button)
                self._mouse_just_released.add(event.button)

            elif event.type == pygame.MOUSEMOTION:

                self._mouse_position = event.pos

    def update(self):
        """Clear one-frame input states."""

        self._just_pressed.clear()
        self._just_released.clear()

        self._mouse_just_pressed.clear()
        self._mouse_just_released.clear()

    def is_pressed(self, action: str) -> bool:
        return action in self._pressed

    def was_pressed(self, action: str) -> bool:
        return action in self._just_pressed

    def was_released(self, action: str) -> bool:
        return action in self._just_released

    def mouse_button_pressed(self, button: int) -> bool:
        return button in self._mouse_pressed

    def mouse_button_was_pressed(self, button: int) -> bool:
        return button in self._mouse_just_pressed

    def mouse_button_was_released(self, button: int) -> bool:
        return button in self._mouse_just_released

    def mouse_position(self) -> tuple[int, int]:
        return self._mouse_position