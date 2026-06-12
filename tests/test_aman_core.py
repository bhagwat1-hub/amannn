"""Core behavior tests for AMAN's dependency-light runtime."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from aman_superbrain import AmanSuperbrain
from aman_superbrain.config import RuntimeConfig


class AmanCoreTests(unittest.TestCase):
    def build_app(self) -> AmanSuperbrain:
        temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(temp_dir.cleanup)
        root = Path(temp_dir.name)
        return AmanSuperbrain(
            RuntimeConfig(
                memory_db=root / "memory.sqlite",
                automation_root=root,
                voice_enabled=False,
                tts_enabled=False,
                vision_enabled=False,
            )
        )

    def test_memory_and_planning_commands(self) -> None:
        app = self.build_app()

        self.assertEqual(app.handle_command("remember build secure tools"), "Saved to memory.")
        self.assertIn("build secure tools", app.handle_command("what do you remember"))
        self.assertIn("Task added", app.handle_command("create task review logs"))
        self.assertIn("review logs", app.handle_command("plan my day"))

    def test_security_commands_are_defensive(self) -> None:
        app = self.build_app()

        self.assertIn("defensive", app.handle_command("security status").lower())
        self.assertIn("High-priority", app.handle_command("security checklist"))
        self.assertIn("URL checked", app.handle_command("check url example.com"))

    def test_safe_file_automation_stays_inside_root(self) -> None:
        app = self.build_app()

        self.assertIn("File created", app.handle_command("create file notes/today.txt"))
        self.assertIn("blocked", app.handle_command("create file ../outside.txt"))


if __name__ == "__main__":
    unittest.main()
