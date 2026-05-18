#!/usr/bin/env python3
"""Verify every source path cited in the x-virality skill still exists."""

from __future__ import annotations

import re
import sys
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

from ._paths import PROJECT_ROOT, SKILL_DIR

SOURCE_PATH_RE = re.compile(
    r"`([A-Za-z0-9_./-]+?(?:\.(?:rs|py|md|toml|json|npz|lock))|"
    r"[A-Za-z0-9_./-]+?/)(?:::[A-Za-z0-9_]+)?`"
)
IGNORE_TOKENS = {
    "crate::params",
    "params.rs",
    "params",
    "AGENTS.md",
    "tota.skill.json",
    "make verify-skill-refs",
}
SKIP_FILES = {"ROADMAP.md"}
SOURCE_REPO_ROOT = PROJECT_ROOT.parent / "source-repo"


@dataclass(frozen=True)
class Reference:
    skill_file: Path
    cited_path: str
    line_no: int


def extract_references(skill_file: Path) -> list[Reference]:
    refs: list[Reference] = []
    text = skill_file.read_text(encoding="utf-8")
    for line_no, line in enumerate(text.splitlines(), start=1):
        for match in SOURCE_PATH_RE.finditer(line):
            cited = match.group(1)
            if cited in IGNORE_TOKENS:
                continue
            normalised = cited.rstrip("/")
            if not normalised:
                continue
            refs.append(
                Reference(
                    skill_file=skill_file,
                    cited_path=normalised,
                    line_no=line_no,
                )
            )
    return refs


def find_skill_markdown(skill_dir: Path) -> list[Path]:
    return sorted(path for path in skill_dir.rglob("*.md") if path.name not in SKIP_FILES)


def repo_root(start: Path) -> Path:
    markers = (".git", "pyproject.toml", "AGENTS.md", "tota.skill.json")
    current = start.resolve()
    while current != current.parent:
        if any((current / marker).exists() for marker in markers):
            return current
        current = current.parent
    if PROJECT_ROOT.exists():
        return PROJECT_ROOT
    raise RuntimeError(f"Could not find repo root from {start}")


@lru_cache(maxsize=None)
def _basename_index(root: Path) -> dict[str, list[Path]]:
    index: dict[str, list[Path]] = {}
    for path in root.rglob("*"):
        if path.is_file() and "/.git/" not in str(path):
            index.setdefault(path.name, []).append(path)
    return index


def _candidate_roots(root: Path) -> list[Path]:
    roots = [root]
    if SOURCE_REPO_ROOT.exists():
        roots.append(SOURCE_REPO_ROOT)
    return roots


def resolve(ref: Reference, root: Path, skill_dir: Path | None = None) -> Path | None:
    for base_root in _candidate_roots(root):
        repo_target = base_root / ref.cited_path
        if repo_target.exists():
            return repo_target

    file_relative = ref.skill_file.parent / ref.cited_path
    if file_relative.exists():
        return file_relative

    if skill_dir is not None:
        skill_relative = skill_dir / ref.cited_path
        if skill_relative.exists():
            return skill_relative

    if "/" not in ref.cited_path:
        for base_root in _candidate_roots(root):
            matches = _basename_index(base_root).get(ref.cited_path, [])
            if matches:
                return matches[0]
    return None


def verify(skill_dir: Path) -> tuple[int, list[tuple[Reference, str]]]:
    root = repo_root(skill_dir)
    refs: list[Reference] = []
    failures: list[tuple[Reference, str]] = []
    for markdown in find_skill_markdown(skill_dir):
        refs.extend(extract_references(markdown))
    for ref in refs:
        if resolve(ref, root, skill_dir=skill_dir) is None:
            failures.append((ref, "path does not exist"))
    return len(refs), failures


def main(argv: list[str]) -> int:
    skill_dir = SKILL_DIR if not argv else Path(argv[0]).resolve()
    checked, failures = verify(skill_dir)
    if failures:
        print(f"verify_refs: {len(failures)} broken reference(s) out of {checked} checked\n")
        for ref, reason in failures:
            rel = ref.skill_file.relative_to(repo_root(skill_dir))
            print(f"  {rel}:{ref.line_no}  -> `{ref.cited_path}`  ({reason})")
        return 1
    print(f"verify_refs: OK ({checked} references checked)")
    return 0


def console_main() -> int:
    """CLI entry point for setuptools scripts."""
    return main(sys.argv[1:])


if __name__ == "__main__":
    raise SystemExit(console_main())
