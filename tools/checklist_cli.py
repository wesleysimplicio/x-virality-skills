#!/usr/bin/env python3
"""Compatibility wrapper for the packaged checklist CLI."""

from __future__ import annotations

from x_virality_tools.checklist_cli import console_main


if __name__ == "__main__":
    raise SystemExit(console_main())
