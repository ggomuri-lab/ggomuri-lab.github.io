"""The few things the site builder needs, for the build that runs on GitHub. No private data lives here."""
from __future__ import annotations

import json
import os
import re
from pathlib import Path

WS = Path(".")
OUT = Path("out")
REPORTS = OUT / "reports"
PRIVATE = OUT / "private"
MANIFEST = {"projects": [], "remote_excluded": []}
TERMS: dict = {}
BLOCK = {
    "private_key": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "telegram_bot_token": r"\b\d{8,10}:[A-Za-z0-9_-]{35}\b",
    "api_key_shape": r"\b(sk-[A-Za-z0-9_-]{20,}|ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|AIza[0-9A-Za-z_-]{30,}|AKIA[0-9A-Z]{16}|GOCSPX-[A-Za-z0-9_-]{20,})\b",
    "assigned_secret": r"(?i)\b(api[_-]?key|client[_-]?secret|access[_-]?token|bot[_-]?token|password|passwd)\b[\"']?\s*[:=]\s*[\"'](?!(test|fake|dummy|example|your|change|secret|placeholder|xxx))[A-Za-z0-9+/_\-]{20,}[\"']",
}
REVIEW = {
    "email": r"\b[A-Za-z0-9._%+-]+@(?!example\.)[A-Za-z0-9.-]+\.(com|net|org|co\.kr|kr|io)\b",
    "user_profile_path": r"(?i)[A-Z]:\\+Users\\+(?!<)[A-Za-z0-9._-]+",
    "tailnet_host": r"\b[a-z0-9-]+\.tail[a-z0-9]+\.ts\.net\b",
}


def now() -> str:
    return ""


def save(path: Path, value) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(value if isinstance(value, str) else json.dumps(value, ensure_ascii=False, indent=1), encoding="utf-8")


def load(path: Path, default=None):
    return json.loads(path.read_text(encoding="utf-8-sig")) if path.is_file() else default


def scan_text(text: str, rules: dict) -> list[tuple[str, int]]:
    return [(rule, text.count("\n", 0, m.start()) + 1) for rule, pattern in rules.items() for m in re.finditer(pattern, text)]
