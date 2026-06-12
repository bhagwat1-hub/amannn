"""Safe cross-platform system, internet, and file automation helpers."""

from __future__ import annotations

import importlib
import os
import platform
import subprocess
import time
import webbrowser
from pathlib import Path
from urllib.parse import quote_plus


class Automation:
    """Executes desktop automation commands with safe fallbacks."""

    def __init__(self, base_dir: str | Path = ".", safe_mode: bool = True) -> None:
        self.base_dir = Path(base_dir).resolve()
        self.base_dir.mkdir(parents=True, exist_ok=True)
        self.safe_mode = safe_mode
        self.pyautogui = self._load_pyautogui()

    def _load_pyautogui(self):
        try:
            return importlib.import_module("pyautogui")
        except Exception:
            return None

    def run(self, command: str) -> str:
        cmd = command.lower().strip()

        if "open browser" in cmd:
            return self.open_url("https://www.google.com", "Opening browser.")
        if "open youtube" in cmd:
            return self.open_url("https://www.youtube.com", "Opening YouTube.")
        if "open github" in cmd:
            return self.open_url("https://github.com", "Opening GitHub.")
        if "search google" in cmd or "search the internet" in cmd or "find information about" in cmd:
            query = self._extract_query(command)
            url = f"https://www.google.com/search?q={quote_plus(query)}" if query else "https://www.google.com"
            return self.open_url(url, "Launching web search.")
        if "type message" in cmd:
            return self.type_message(command)
        if "scroll down" in cmd:
            return self.scroll_down()
        if "close window" in cmd:
            return self.close_window()
        if "create folder" in cmd:
            name = command.split("create folder", maxsplit=1)[-1].strip() or "aman_folder"
            return self.create_folder(name)
        if "create file" in cmd:
            name = command.split("create file", maxsplit=1)[-1].strip() or "aman_file.txt"
            return self.create_file(name)
        if "delete file" in cmd:
            name = command.split("delete file", maxsplit=1)[-1].strip()
            return self.delete_file(name)
        if "open file" in cmd:
            name = command.split("open file", maxsplit=1)[-1].strip()
            return self.open_file(name)
        if "set timer" in cmd:
            time.sleep(1)
            return "Timer command received. Add duration support in the next iteration."

        return "Automation command recognized, but action is not implemented yet."

    def _extract_query(self, command: str) -> str:
        lowered = command.lower()
        for marker in ["about", "for", "search google", "search the internet", "find information about"]:
            if marker in lowered:
                return command[lowered.index(marker) + len(marker) :].strip()
        return command.strip()

    def _safe_path(self, requested: str) -> Path | None:
        if not requested:
            return None
        path = (self.base_dir / requested).resolve()
        if self.safe_mode and self.base_dir not in [path, *path.parents]:
            return None
        return path

    def open_url(self, url: str, message: str) -> str:
        webbrowser.open(url)
        return message

    def type_message(self, command: str) -> str:
        message = command.split("type message", maxsplit=1)[-1].strip() or "Hello from AMAN"
        if self.pyautogui is None:
            return f"Desktop typing unavailable. Message prepared: {message}"
        self.pyautogui.write(message, interval=0.03)
        return "Typed your message."

    def scroll_down(self) -> str:
        if self.pyautogui is None:
            return "Desktop scrolling unavailable on this device."
        self.pyautogui.scroll(-800)
        return "Scrolled down."

    def close_window(self) -> str:
        if self.pyautogui is None:
            return "Desktop window control unavailable on this device."
        if platform.system() == "Darwin":
            self.pyautogui.hotkey("command", "w")
        else:
            self.pyautogui.hotkey("alt", "f4")
        return "Closing active window."

    def create_folder(self, name: str) -> str:
        path = self._safe_path(name)
        if path is None:
            return "Folder path blocked by safe mode."
        path.mkdir(parents=True, exist_ok=True)
        return f"Folder created at {path}."

    def create_file(self, name: str) -> str:
        path = self._safe_path(name)
        if path is None:
            return "File path blocked by safe mode."
        path.parent.mkdir(parents=True, exist_ok=True)
        path.touch(exist_ok=True)
        return f"File created at {path}."

    def delete_file(self, name: str) -> str:
        path = self._safe_path(name)
        if path is None:
            return "Please specify a safe file path to delete."
        if path.exists() and path.is_file():
            path.unlink()
            return f"Deleted file {path}."
        return f"File not found: {path}."

    def open_file(self, name: str) -> str:
        path = self._safe_path(name)
        if path is None:
            return "Please provide a safe file path to open."
        if not path.exists():
            return f"File not found: {path}."

        system = platform.system()
        if system == "Windows":
            os.startfile(path)  # type: ignore[attr-defined]
        elif system == "Darwin":
            subprocess.Popen(["open", str(path)])
        else:
            subprocess.Popen(["xdg-open", str(path)])
        return f"Opening file {path}."
