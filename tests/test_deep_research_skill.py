"""Regression tests for the deep-research skill and companion documentation."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_deep_research_skill_excludes_retired_interject():
    """skills/deep-research/SKILL.md must not invoke retired interject_search
    or list retired interject as a companion."""
    skill = (ROOT / "skills" / "deep-research" / "SKILL.md").read_text(encoding="utf-8")

    assert not re.search(r"\binterject_search\b", skill, re.IGNORECASE)
    assert not re.search(r"^\|\s*interject\s*\|", skill, re.MULTILINE | re.IGNORECASE)
    assert not re.search(r"\binterject\b", skill, re.IGNORECASE)
    assert "web_search_exa" in skill
    assert "WebSearch" in skill
    assert "export.arxiv.org/api/query" in skill


def test_plugin_docs_exclude_retired_interject():
    """Active plugin docs must not list retired interject as a search dependency."""
    for rel in ("AGENTS.md", "CLAUDE.md", "README.md"):
        text = (ROOT / rel).read_text(encoding="utf-8")
        assert not re.search(r"\binterject(?:_search)?\b", text, re.IGNORECASE), (
            f"{rel} still references retired interject"
        )
