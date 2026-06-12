"""Defensive cybersecurity expert module for AMAN."""

from __future__ import annotations

import hashlib
import os
import socket
import ssl
from pathlib import Path
from urllib.parse import urlparse


class CyberSecurityExpert:
    """Provides safe, defensive cybersecurity guidance and local checks."""

    POLICY = (
        "I can help with defensive security, hardening, threat modeling, secure coding, "
        "incident response, and authorized testing. I will not assist with credential theft, "
        "malware, evasion, persistence, or unauthorized access."
    )

    def handle(self, command: str) -> str:
        lower = command.lower()
        if "security status" in lower or "cyber status" in lower:
            return self.security_status()
        if "hash file" in lower:
            target = command.lower().split("hash file", maxsplit=1)[-1].strip()
            return self.hash_file(target)
        if "check url" in lower or "analyze url" in lower:
            marker = "check url" if "check url" in lower else "analyze url"
            url = command.split(marker, maxsplit=1)[-1].strip()
            return self.check_url(url)
        if "security checklist" in lower or "harden" in lower:
            return self.security_checklist()
        if "threat model" in lower:
            asset = command.lower().split("threat model", maxsplit=1)[-1].strip() or "your system"
            return self.threat_model(asset)
        return self.POLICY

    def security_status(self) -> str:
        hostname = socket.gethostname()
        return (
            "Defensive cybersecurity mode is active.\n"
            f"Host: {hostname}\n"
            f"Current user: {os.getenv('USER') or os.getenv('USERNAME') or 'unknown'}\n"
            f"OpenSSL: {ssl.OPENSSL_VERSION}\n"
            f"Policy: {self.POLICY}"
        )

    def hash_file(self, target: str) -> str:
        if not target:
            return "Provide a file path after 'hash file'."
        path = Path(target).expanduser()
        if not path.exists() or not path.is_file():
            return f"File not found: {path}"

        digest = hashlib.sha256()
        with path.open("rb") as file_obj:
            for chunk in iter(lambda: file_obj.read(1024 * 1024), b""):
                digest.update(chunk)
        return f"SHA-256 for {path}: {digest.hexdigest()}"

    def check_url(self, url: str) -> str:
        if not url:
            return "Provide a URL after 'check url'."
        parsed = urlparse(url if "://" in url else f"https://{url}")
        warnings: list[str] = []
        if parsed.scheme != "https":
            warnings.append("URL does not use HTTPS.")
        if not parsed.netloc:
            warnings.append("URL does not include a valid hostname.")
        if "@" in parsed.netloc:
            warnings.append("Hostname contains '@', which can hide the real destination.")
        if parsed.netloc.replace(".", "").isdigit():
            warnings.append("Hostname appears to be an IP address; verify ownership before trusting it.")
        if not warnings:
            warnings.append("No obvious URL red flags found. Still verify sender, domain, and context.")
        return "\n".join([f"URL checked: {parsed.geturl()}", *[f"- {item}" for item in warnings]])

    def security_checklist(self) -> str:
        return "\n".join(
            [
                "High-priority hardening checklist:",
                "1. Enable MFA on all critical accounts.",
                "2. Use a password manager and unique passwords.",
                "3. Keep OS, browser, Python, and dependencies patched.",
                "4. Run least-privilege user accounts for daily work.",
                "5. Back up important data with one offline or immutable copy.",
                "6. Review startup apps, browser extensions, and exposed services.",
                "7. Log security events and review anomalies weekly.",
            ]
        )

    def threat_model(self, asset: str) -> str:
        return "\n".join(
            [
                f"Threat model for {asset}:",
                "1. Assets: identify data, accounts, devices, and services that matter.",
                "2. Adversaries: define likely attackers and their motivation.",
                "3. Entry points: map logins, APIs, files, network ports, and humans.",
                "4. Abuse cases: list what could go wrong and expected impact.",
                "5. Controls: apply MFA, patching, least privilege, validation, logging, and backups.",
                "6. Verification: test only systems you own or are explicitly authorized to assess.",
            ]
        )
