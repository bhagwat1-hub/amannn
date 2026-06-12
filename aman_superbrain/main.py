"""Main runtime loop for AMAN Superbrain."""

from __future__ import annotations

from datetime import datetime

if __package__ in (None, ""):
    from automation import Automation
    from brain import Brain
    from config import RuntimeConfig, capability_report
    from memory import MemoryStore
    from personality import STARTUP_MESSAGE
    from planner import Planner
    from security import CyberSecurityExpert
    from speak import Speaker
    from vision import VisionSystem
    from voice import VoiceListener
else:
    from .automation import Automation
    from .brain import Brain
    from .config import RuntimeConfig, capability_report
    from .memory import MemoryStore
    from .personality import STARTUP_MESSAGE
    from .planner import Planner
    from .security import CyberSecurityExpert
    from .speak import Speaker
    from .vision import VisionSystem
    from .voice import VoiceListener


class AmanSuperbrain:
    """Coordinates voice input, reasoning, memory, automation, security, and vision."""

    def __init__(self, config: RuntimeConfig | None = None) -> None:
        self.config = config or RuntimeConfig()
        self.speaker = Speaker(enabled=self.config.tts_enabled)
        self.listener = VoiceListener(voice_enabled=self.config.voice_enabled)
        self.memory = MemoryStore(str(self.config.memory_db))
        self.planner = Planner(self.memory)
        self.brain = Brain(model=self.config.model)
        self.automation = Automation(
            base_dir=self.config.automation_root,
            safe_mode=self.config.safe_mode,
        )
        self.vision = VisionSystem(enabled=self.config.vision_enabled)
        self.security = CyberSecurityExpert()
        self.is_awake = True

    def handle_command(self, command: str) -> str:
        text = command.strip()
        lower = text.lower()

        if not text:
            return "Standing by."
        if "aman wake up" in lower:
            self.is_awake = True
            return "I am awake. Systems ready."
        if "aman sleep" in lower:
            self.is_awake = False
            return "Entering standby mode. Say AMAN wake up to resume."
        if "aman stop" in lower or "aman cancel" in lower or lower in {"exit", "quit"}:
            return "stop"

        if not self.is_awake:
            return "Standing by."

        if "what can you do" in lower or "system report" in lower:
            return self.capabilities()

        if self._is_security_command(lower):
            return self.security.handle(text)

        if lower.startswith("remember ") or lower.startswith("aman remember "):
            content = text.split("remember", maxsplit=1)[-1].strip()
            self.memory.add_memory("knowledge", content)
            return "Saved to memory."
        if "save note" in lower:
            content = text.split("save note", maxsplit=1)[-1].strip() or "Empty note"
            return self.planner.save_note(content)
        if "what do you remember" in lower:
            return self.memory.format_memories(limit=25)
        if "show my notes" in lower:
            return self.planner.show_notes()

        if "create task" in lower:
            task = text.split("create task", maxsplit=1)[-1].strip() or "Unnamed task"
            return self.planner.create_task(task)
        if "show my tasks" in lower:
            return self.planner.show_tasks()
        if "plan my day" in lower:
            return self.planner.plan_day()
        if "set reminder" in lower or "remind me later" in lower:
            reminder = text.split("later", maxsplit=1)[-1].strip() or text
            self.memory.add_memory("reminder", reminder)
            return "Reminder saved."

        if "what time is it" in lower:
            return f"Current time is {datetime.now().strftime('%H:%M:%S')}."

        if "activate vision" in lower or "detect objects" in lower or "what do you see" in lower:
            labels = self.vision.detect_from_webcam()
            if not labels:
                return "Vision is unavailable or no objects were detected on this device."
            return f"I detected: {', '.join(labels)}"

        automation_triggers = [
            "open browser",
            "open file",
            "search google",
            "search the internet",
            "open youtube",
            "open github",
            "find information about",
            "type message",
            "scroll down",
            "close window",
            "create folder",
            "create file",
            "delete file",
            "set timer",
        ]
        if any(trigger in lower for trigger in automation_triggers):
            return self.automation.run(text)

        context = self.memory.format_memories(limit=10)
        return self.brain.reply(user_message=text, context=context)

    def _is_security_command(self, lower: str) -> bool:
        security_triggers = [
            "cyber",
            "security status",
            "security checklist",
            "harden",
            "threat model",
            "hash file",
            "check url",
            "analyze url",
        ]
        return any(trigger in lower for trigger in security_triggers)

    def capabilities(self) -> str:
        return "\n".join(
            [
                "AMAN high-efficiency JARVIS-style assistant online.",
                "Core systems: conversation, memory, planning, automation, defensive cybersecurity, vision, voice, and CLI fallback.",
                "Security stance: defensive and authorized work only.",
                capability_report(),
            ]
        )

    def run(self) -> None:
        self.speaker.say(STARTUP_MESSAGE)

        while True:
            try:
                heard = self.listener.listen_once()
                response = self.handle_command(heard)
                if response == "stop":
                    self.speaker.say("AMAN shutting down. Stay strategic and secure.")
                    break
                self.speaker.say(response)
            except KeyboardInterrupt:
                self.speaker.say("Session ended. Stay strategic and secure.")
                break
            except Exception as exc:
                self.speaker.say(f"Recovered from runtime issue: {exc}")


if __name__ == "__main__":
    AmanSuperbrain().run()
