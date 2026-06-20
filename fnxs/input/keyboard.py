"""Keyboard input for movement and build actions."""

from __future__ import annotations

import pyautogui

pyautogui.PAUSE = 0


class KeyboardController:
    def __init__(self, forward_key: str = "w"):
        self.forward_key = forward_key
        self._held: set[str] = set()

    def hold(self, key: str) -> None:
        if key not in self._held:
            pyautogui.keyDown(key)
            self._held.add(key)

    def release(self, key: str) -> None:
        if key in self._held:
            pyautogui.keyUp(key)
            self._held.discard(key)

    def tap(self, key: str) -> None:
        pyautogui.press(key)

    def release_all(self) -> None:
        for key in list(self._held):
            pyautogui.keyUp(key)
        self._held.clear()