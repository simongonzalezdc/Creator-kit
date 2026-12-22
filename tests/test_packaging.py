"""The package form: the root shims, the console scripts and the skill that ships in the package."""

from __future__ import annotations

import importlib.resources
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent


def test_root_shims_reexport_the_package() -> None:
    import creator_kit
    import creator_kit.cli
    import creator_kit.mcp
    import creator_kit_cli
    import creator_kit_mcp

    assert creator_kit.__version__ == "0.1.0"
    assert creator_kit_cli.main is creator_kit.cli.main
    assert creator_kit_cli.project_brief is creator_kit.core.project_brief
    assert creator_kit_cli.content_plan is creator_kit.core.content_plan
    assert creator_kit_cli.asset_checklist is creator_kit.core.asset_checklist
    assert creator_kit_mcp.main is creator_kit.mcp.main
    assert creator_kit_mcp.handle_message is creator_kit.mcp.handle_message
    assert creator_kit_mcp.handle_tool_call is creator_kit.mcp.handle_tool_call
    assert creator_kit_mcp.TOOLS is creator_kit.mcp.TOOLS


def test_python_dash_m_creator_kit_exit_2_without_a_command() -> None:
    proc = subprocess.run(
        [sys.executable, "-m", "creator_kit"], cwd=ROOT, capture_output=True, text=True
    )
    assert proc.returncode == 2
    assert "usage:" in proc.stderr


def test_skill_ships_in_the_package_byte_identical() -> None:
    shipped_root = importlib.resources.files("creator_kit.skills").joinpath("creator-kit")
    for relative in ("SKILL.md", "agents/openai.yaml"):
        shipped = shipped_root.joinpath(relative).read_bytes()
        assert shipped == (ROOT / "skills" / "creator-kit" / relative).read_bytes(), relative


def test_console_scripts_point_at_the_package() -> None:
    tomllib = pytest.importorskip("tomllib")
    data = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    assert data["project"]["scripts"] == {
        "creator-kit": "creator_kit.cli:main",
        "creator-kit-mcp": "creator_kit.mcp:main",
    }
    assert data["tool"]["setuptools"]["packages"] == ["creator_kit", "creator_kit.skills"]


def test_brief_names_the_installed_commands() -> None:
    from creator_kit.core import project_brief

    surfaces = project_brief()["surfaces"]
    assert surfaces["cli"].startswith("creator-kit")
    assert surfaces["mcp"].startswith("creator-kit-mcp")
    assert surfaces["skill"].startswith("skills/creator-kit/SKILL.md")
