from pathlib import Path

import pytest

from friday_mcp_server.skill_store import SkillError, SkillStore


VALID_SKILL = """---
id: terminal-helper
name: Terminal Helper
version: 1.0.0
description: Execute and inspect terminal tasks.
capabilities:
  - shell
  - inspection
min_server_version: 0.1.0
---
Use shell tools carefully and summarize the outcome.
"""


def test_install_and_get_skill(tmp_path: Path):
    store = SkillStore(tmp_path)

    record = store.install_skill_from_markdown(
        VALID_SKILL,
        source="unit-test",
        source_type="generated",
        activate=True,
    )

    assert record["id"] == "terminal-helper"
    fetched = store.get_skill("terminal-helper")
    assert fetched["active"] is True
    assert "Use shell tools carefully" in fetched["content"]


def test_reinstall_creates_backup(tmp_path: Path):
    store = SkillStore(tmp_path)
    store.install_skill_from_markdown(
        VALID_SKILL,
        source="first-pass",
        source_type="generated",
        activate=True,
    )

    updated = VALID_SKILL.replace("1.0.0", "1.1.0", 1)
    record = store.install_skill_from_markdown(
        updated,
        source="second-pass",
        source_type="generated",
        activate=True,
    )

    assert record["backup_path"]
    assert Path(record["backup_path"]).exists()


def test_incompatible_skill_is_rejected(tmp_path: Path):
    store = SkillStore(tmp_path)
    incompatible = VALID_SKILL.replace("0.1.0", "9.9.9", 1)

    with pytest.raises(SkillError):
        store.validate_skill_markdown(incompatible)
