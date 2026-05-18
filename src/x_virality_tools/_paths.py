"""Shared path helpers for the packaged x-virality tools."""

from __future__ import annotations

from pathlib import Path

PACKAGE_DIR = Path(__file__).resolve().parent
SRC_DIR = PACKAGE_DIR.parent
PROJECT_ROOT = SRC_DIR.parent
SKILL_DIR = PROJECT_ROOT / "skills" / "x-virality"
CHECKLIST_PATH = SKILL_DIR / "checklist.md"
AGENTS_PATH = PROJECT_ROOT / "AGENTS.md"
TOTA_SKILL_PATH = PROJECT_ROOT / "tota.skill.json"
