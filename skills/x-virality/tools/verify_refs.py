#!/usr/bin/env python3
"""Compatibility wrapper for verify_refs in the standalone skill payload."""

from __future__ import annotations

import sys
from pathlib import Path


def _load_console_main():
    try:
        from x_virality_tools.verify_refs import console_main
        return console_main
    except ModuleNotFoundError:
        pass

    here = Path(__file__).resolve()
    for parent in here.parents:
        candidate = parent / "src"
        if (candidate / "x_virality_tools" / "verify_refs.py").exists():
            sys.path.insert(0, str(candidate))
            from x_virality_tools.verify_refs import console_main
            return console_main
    return None


def main() -> int:
    console_main = _load_console_main()
    if console_main is None:
        print(
            "verify_refs.py requires the full x-virality-skills repository or an "
            "installed x-virality-skills package because source-grounded "
            "verification depends on the bundled algorithm snapshot.\n"
            "Copying only skills/x-virality/ is enough to use the skill, but not "
            "to audit repo-level citations."
        )
        return 2
    return console_main()


if __name__ == "__main__":
    raise SystemExit(main())
