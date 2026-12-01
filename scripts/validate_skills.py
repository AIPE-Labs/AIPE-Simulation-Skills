#!/usr/bin/env python3
"""Validate skill folders, the catalogue, README freshness, the version and stale references."""

from __future__ import annotations

import re
import json
import sys
from pathlib import Path

import update_readme


ROOT = Path(__file__).resolve().parents[1]


def validate_catalogue(data: dict) -> list[str]:
    errors = []
    expected = {p.parent.name for p in ROOT.glob('*/SKILL.md')}
    ids = [s['id'] for s in data['skills']]
    if len(ids) != len(set(ids)) or set(ids) != expected:
        errors.append('skills.json must cover every skill exactly once')
    for skill in data['skills']:
        if skill['path'] != skill['id'] + '/SKILL.md':
            errors.append('Skill path does not match ID: ' + skill['id'])
        if skill['access'] not in {'commercial', 'free_proprietary', 'open_source', 'mixed', 'target-dependent'}:
            errors.append('Unknown accessibility: ' + skill['id'])
        if skill['access'] == 'commercial' and not skill['external_licence_required']:
            errors.append('Commercial skill requires external licence: ' + skill['id'])
        if skill['open_alternative'] and skill['open_alternative'] not in expected:
            errors.append('Unknown open alternative: ' + skill['id'])
        if not skill['limitations'] or not skill['optional_at_collection_level']:
            errors.append('Missing limitations or mandatory collection variant: ' + skill['id'])
    return errors


def parse_frontmatter(path: Path) -> dict[str, str]:
    return update_readme.parse_frontmatter(path)


def validate_skill(skill_md: Path) -> list[str]:
    errors: list[str] = []
    folder = skill_md.parent
    meta = parse_frontmatter(skill_md)
    name = meta.get("name", "")
    description = meta.get("description", "")

    if not name:
        errors.append(f"{skill_md}: missing frontmatter name")
    if name and name != folder.name:
        errors.append(f"{skill_md}: name '{name}' does not match folder '{folder.name}'")
    if len(description) < 60:
        errors.append(f"{skill_md}: description is too short for reliable skill triggering")

    agents = folder / "agents" / "openai.yaml"
    if not agents.exists():
        errors.append(f"{folder}: missing agents/openai.yaml")
    else:
        agents_text = agents.read_text(encoding="utf-8")
        if f"${name}" not in agents_text:
            errors.append(f"{agents}: default_prompt should mention ${name}")
        for field in ("display_name:", "short_description:", "default_prompt:"):
            if field not in agents_text:
                errors.append(f"{agents}: missing {field}")

    text = skill_md.read_text(encoding="utf-8")
    for ref in sorted(set(re.findall(r"`(references/[^`]+\.md)`", text))):
        ref_path = folder / ref
        if not ref_path.exists():
            errors.append(f"{skill_md}: referenced file does not exist: {ref}")

    return errors


# The Python package moved to AIPE-Electrical-Design in v0.3.0. Outside the files that record that history,
# nothing may still present it as part of this repository.
REMOVED_PACKAGE_PATTERN = re.compile(r"aipe_simulation|aipe-sim\b|aipe-simulation-skills\b")
HISTORY_FILES = {"CHANGELOG.md", "README.md", "docs/validation.md", "docs/review-2026-11.md", "docs/architecture.md",
                 "scripts/validate_skills.py", "scripts/update_readme.py", "tests/test_metadata.py"}


def validate_version() -> list[str]:
    version = update_readme.repository_version()
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    if not re.search(rf"^## {re.escape(version)}(\s|$)", changelog, re.MULTILINE):
        return [f"CHANGELOG.md has no section for version {version} (VERSION)"]
    return []


def validate_no_removed_package_references() -> list[str]:
    errors = []
    for path in sorted(ROOT.rglob("*")):
        relative = path.relative_to(ROOT).as_posix()
        if not path.is_file() or relative.startswith(".git/") or "__pycache__" in relative or relative in HISTORY_FILES:
            continue
        if path.suffix not in {".md", ".py", ".json", ".yaml", ".yml", ".toml", ".txt", ".cir", ".cfg"}:
            continue
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if REMOVED_PACKAGE_PATTERN.search(line):
                errors.append(f"{relative}:{number}: refers to the package that moved to AIPE-Electrical-Design")
    for gone in ("src", "pyproject.toml"):
        if (ROOT / gone).exists():
            errors.append(f"{gone} must not exist: this repository ships no Python package since v0.3.0")
    return errors


def main() -> int:
    errors: list[str] = []
    errors.extend(validate_version())
    errors.extend(validate_no_removed_package_references())
    skill_files = sorted(ROOT.glob("*/SKILL.md"))
    errors.extend(validate_catalogue(json.loads((ROOT / 'skills.json').read_text())))
    if not skill_files:
        errors.append("No skills found. Expected at least one */SKILL.md file.")

    for skill_md in skill_files:
        errors.extend(validate_skill(skill_md))

    expected_readme = update_readme.generate()
    current_readme = (ROOT / "README.md").read_text(encoding="utf-8")
    if current_readme != expected_readme:
        errors.append("README.md is stale. Run: python3 scripts/update_readme.py")

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1

    print(f"Validated {len(skill_files)} skills and README.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
