#!/usr/bin/env python3
"""Compatibility wrapper for the packaged score simulator CLI."""

from __future__ import annotations

from x_virality_tools.score_simulator import console_main


if __name__ == "__main__":
    raise SystemExit(console_main())
