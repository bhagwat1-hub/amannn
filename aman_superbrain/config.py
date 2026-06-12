"""Runtime configuration and cross-device capability detection for AMAN."""

from __future__ import annotations

import importlib.util
import os
import platform
from dataclasses import dataclass
from pathlib import Path


OPTIONAL_PACKAGES = {
    "openai": "OpenAI reasoning",
    "speech_recognition": "microphone speech recognition",
    "pyttsx3": "text-to-speech voice output",
    "pyautogui": "desktop automation",
    "cv2": "camera/video processing",
    "ultralytics": "YOLO object detection",
}


@dataclass(frozen=True)
class RuntimeConfig:
    """Device-aware settings used by all AMAN modules."""

    assistant_name: str = "AMAN"
    model: str = os.getenv("AMAN_OPENAI_MODEL", "gpt-4o-mini")
    memory_db: Path = Path(os.getenv("AMAN_MEMORY_DB", "aman_memory.db"))
    automation_root: Path = Path(os.getenv("AMAN_AUTOMATION_ROOT", ".")).resolve()
    safe_mode: bool = os.getenv("AMAN_SAFE_MODE", "1") != "0"
    voice_enabled: bool = os.getenv("AMAN_VOICE", "1") != "0"
    tts_enabled: bool = os.getenv("AMAN_TTS", "1") != "0"
    vision_enabled: bool = os.getenv("AMAN_VISION", "1") != "0"
    security_mode: str = os.getenv("AMAN_SECURITY_MODE", "defensive")


def package_available(package_name: str) -> bool:
    """Return whether an optional runtime package is installed."""
    return importlib.util.find_spec(package_name) is not None


def capability_report() -> str:
    """Summarize platform and optional feature availability."""
    lines = [
        f"Platform: {platform.system()} {platform.release()} ({platform.machine()})",
        "Capabilities:",
    ]
    for package, description in OPTIONAL_PACKAGES.items():
        status = "available" if package_available(package) else "missing"
        lines.append(f"- {description}: {status}")
    return "\n".join(lines)
