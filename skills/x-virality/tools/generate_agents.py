#!/usr/bin/env python3
"""Compatibility wrapper for generate_agents in the standalone skill payload."""

from __future__ import annotations

import sys
from pathlib import Path


def _load_console_main():
    try:
        from x_virality_tools.generate_agents import console_main
        return console_main
    except ModuleNotFoundError:
        pass

    here = Path(__file__).resolve()
    for parent in here.parents:
        candidate = parent / "src"
        if (candidate / "x_virality_tools" / "generate_agents.py").exists():
            sys.path.insert(0, str(candidate))
            from x_virality_tools.generate_agents import console_main
            return console_main
    return None


def main() -> int:
    console_main = _load_console_main()
    if console_main is None:
        print(
            "generate_agents.py requires the full x-virality-skills repository "
            "or an installed x-virality-skills package.\n"
            "Copying only skills/x-virality/ is enough to use the skill itself, "
            "but repo-level compatibility artifacts are generated only from the "
            "complete repository checkout."
        )
        return 2
    return console_main()


if __name__ == "__main__":
    raise SystemExit(main())
