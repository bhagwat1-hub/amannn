"""Reasoning engine powered by OpenAI GPT models with local fallback."""

from __future__ import annotations

import importlib

if __package__ in (None, ""):
    from personality import system_prompt
else:
    from .personality import system_prompt


class Brain:
    """Handles conversation, coding help, and strategic responses."""

    def __init__(self, model: str = "gpt-4o-mini") -> None:
        self.model = model
        self.client = self._load_client()

    def _load_client(self):
        try:
            openai = importlib.import_module("openai")
            return openai.OpenAI()
        except Exception:
            return None

    def reply(self, user_message: str, context: str = "") -> str:
        if self.client is None:
            return self.local_reply(user_message)

        messages = [{"role": "system", "content": system_prompt()}]
        if context:
            messages.append({"role": "system", "content": f"Context:\n{context}"})
        messages.append({"role": "user", "content": user_message})

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.35,
            )
            return response.choices[0].message.content or self.local_reply(user_message)
        except Exception as exc:
            return (
                "OpenAI reasoning is unavailable right now, so I am using local mode. "
                f"Issue: {exc}.\n{self.local_reply(user_message)}"
            )

    def local_reply(self, user_message: str) -> str:
        lower = user_message.lower()
        if "code" in lower or "debug" in lower or "program" in lower:
            return (
                "Local coding mode: describe the language, goal, error message, and expected "
                "behavior. I will break it into reproduce, inspect, fix, and verify steps."
            )
        if "cyber" in lower or "security" in lower:
            return (
                "Local cybersecurity mode: I can help defensively with hardening, secure coding, "
                "threat modeling, incident response, and authorized testing."
            )
        return (
            "Local mode active. I can still manage memory, tasks, files, basic automation, "
            "planning, and defensive security commands without cloud access."
        )
