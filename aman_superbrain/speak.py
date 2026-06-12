"""Cross-device text output with optional pyttsx3 speech."""

from __future__ import annotations

import importlib


class Speaker:
    """Speech output abstraction that falls back to console output."""

    def __init__(self, rate: int = 180, enabled: bool = True) -> None:
        self.engine = None
        self.enabled = enabled
        if enabled:
            self.engine = self._load_engine(rate)

    def _load_engine(self, rate: int):
        try:
            pyttsx3 = importlib.import_module("pyttsx3")
            engine = pyttsx3.init()
            engine.setProperty("rate", rate)
            return engine
        except Exception:
            return None

    def say(self, text: str) -> None:
        print(f"AMAN: {text}")
        if self.engine is None:
            return
        try:
            self.engine.say(text)
            self.engine.runAndWait()
        except Exception:
            self.engine = None
