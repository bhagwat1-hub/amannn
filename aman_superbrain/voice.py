"""Voice input with Whisper support and a keyboard fallback for all devices."""

from __future__ import annotations

import importlib


class VoiceListener:
    """Converts speech to text when possible, otherwise reads typed commands."""

    def __init__(self, energy_threshold: int = 300, voice_enabled: bool = True) -> None:
        self.voice_enabled = voice_enabled
        self.recognizer = None
        self.microphone = None
        if voice_enabled:
            self._initialize_microphone(energy_threshold)

    def _initialize_microphone(self, energy_threshold: int) -> None:
        try:
            sr = importlib.import_module("speech_recognition")
            self.recognizer = sr.Recognizer()
            self.recognizer.energy_threshold = energy_threshold
            self.microphone = sr.Microphone()
        except Exception:
            self.recognizer = None
            self.microphone = None

    @property
    def microphone_available(self) -> bool:
        return self.recognizer is not None and self.microphone is not None

    def listen_once(self, timeout: float = 5, phrase_time_limit: float = 10) -> str:
        if not self.microphone_available:
            return input("You: ").strip()

        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = self.recognizer.listen(
                source, timeout=timeout, phrase_time_limit=phrase_time_limit
            )
        try:
            return self.recognizer.recognize_whisper(audio).strip()
        except Exception:
            return ""
