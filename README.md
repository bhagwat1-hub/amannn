# AMAN Superbrain AI

AMAN is a modular, JARVIS-style personal AI assistant optimized for productivity, secure software work, and defensive cybersecurity workflows.

## What AMAN can do

- **Conversation and reasoning:** Uses OpenAI GPT models when configured, with a local fallback when cloud access is unavailable.
- **Voice and CLI:** Uses Whisper through `speech_recognition` when microphone support exists, and automatically falls back to typed commands on devices without audio.
- **Speech output:** Uses `pyttsx3` when available, and always prints responses to the terminal.
- **Persistent memory:** Stores notes, tasks, goals, reminders, and knowledge in SQLite.
- **JARVIS-style automation:** Opens sites, searches the web, creates/opens/deletes files, types messages, scrolls, and closes windows where desktop automation is available.
- **Defensive cybersecurity expert mode:** Supports security status, hardening checklists, URL review, file hashing, and threat modeling for authorized defensive work only.
- **Vision:** Uses OpenCV and YOLO when installed and when a webcam is available.
- **Cross-device behavior:** Optional capabilities are detected at runtime so the assistant can still run on headless servers, laptops, desktops, and minimal Python environments.

## Run

Minimal mode, with no optional AI/audio/vision dependencies required:

```bash
cd aman_superbrain
python main.py
```

Full mode:

```bash
cd aman_superbrain
pip install -r requirements.txt
export OPENAI_API_KEY="your-key"
python main.py
```

The startup voice/terminal message is:

> "AMAN Superbrain activated. High-efficiency JARVIS mode online. How can I assist you?"

## Useful commands

```text
AMAN what can you do
AMAN system report
AMAN remember I want to build a startup
AMAN save note review Linux hardening checklist
AMAN show my notes
create task patch dependencies
show my tasks
plan my day
security status
security checklist
check url https://example.com
hash file ./some-file.zip
threat model my home lab
open browser
search the internet for Python secure coding
activate vision
AMAN sleep
AMAN wake up
AMAN stop
```

## Safety stance

AMAN is designed as a defensive cybersecurity assistant. It can help with hardening, secure coding, incident response, threat modeling, and authorized testing. It should not be used for malware, credential theft, persistence, stealth, evasion, or unauthorized access.

## Configuration

Environment variables:

| Variable | Default | Purpose |
| --- | --- | --- |
| `AMAN_OPENAI_MODEL` | `gpt-4o-mini` | OpenAI model used by the reasoning engine. |
| `AMAN_MEMORY_DB` | `aman_memory.db` | SQLite memory database path. |
| `AMAN_AUTOMATION_ROOT` | `.` | Root directory for safe file operations. |
| `AMAN_SAFE_MODE` | `1` | Blocks file automation outside the automation root. |
| `AMAN_VOICE` | `1` | Enables microphone mode when packages/devices exist. |
| `AMAN_TTS` | `1` | Enables spoken output when `pyttsx3` works. |
| `AMAN_VISION` | `1` | Enables YOLO/OpenCV vision when packages/devices exist. |
