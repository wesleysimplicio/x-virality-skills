from __future__ import annotations

from pathlib import Path
import subprocess
import sys
import shutil


REPO_ROOT = Path(__file__).resolve().parent.parent


def test_root_readme_embeds_generated_images():
    readme = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    assert "skills/x-virality/assets/x-virality-hero.png" in readme
    assert "skills/x-virality/assets/x-virality-pipeline.png" in readme


def test_skill_readme_embeds_generated_images():
    readme = (REPO_ROOT / "skills" / "x-virality" / "README.md").read_text(encoding="utf-8")
    assert "assets/x-virality-hero.png" in readme
    assert "assets/x-virality-pipeline.png" in readme


def test_no_legacy_claude_skill_copy_remains():
    assert not (REPO_ROOT / ".claude" / "skills" / "x-virality" / "SKILL.md").exists()


def test_generate_agents_wrapper_explains_repo_requirement_when_skill_is_copied(tmp_path: Path):
    copied_skill = tmp_path / "x-virality"
    shutil.copytree(REPO_ROOT / "skills" / "x-virality", copied_skill)
    result = subprocess.run(
        [sys.executable, "-S", str(copied_skill / "tools" / "generate_agents.py"), "--check"],
        text=True,
        capture_output=True,
        check=False,
    )
    assert result.returncode == 2
    assert "full x-virality-skills repository" in result.stdout


def test_verify_refs_wrapper_explains_repo_requirement_when_skill_is_copied(tmp_path: Path):
    copied_skill = tmp_path / "x-virality"
    shutil.copytree(REPO_ROOT / "skills" / "x-virality", copied_skill)
    result = subprocess.run(
        [sys.executable, "-S", str(copied_skill / "tools" / "verify_refs.py")],
        text=True,
        capture_output=True,
        check=False,
    )
    assert result.returncode == 2
    assert "installed x-virality-skills package" in result.stdout
