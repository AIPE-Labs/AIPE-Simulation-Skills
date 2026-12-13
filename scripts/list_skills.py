#!/usr/bin/env python3
"""Print the skill catalogue (skills.json) as a table: one line per skill.

Standard library only. Run it from anywhere: python path/to/scripts/list_skills.py
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def rows() -> list[tuple[str, str, str, str]]:
    catalogue = json.loads((ROOT / "skills.json").read_text(encoding="utf-8"))
    return [
        (
            skill["id"],
            skill["access"],
            ", ".join(skill["required_tools"]) or "-",
            skill.get("open_alternative") or "-",
        )
        for skill in catalogue["skills"]
    ]


def main() -> int:
    header = ("skill", "access", "tools it names", "open alternative")
    table = [header, *rows()]
    widths = [max(len(row[column]) for row in table) for column in range(len(header))]
    for index, row in enumerate(table):
        print("  ".join(cell.ljust(width) for cell, width in zip(row, widths)).rstrip())
        if index == 0:
            print("  ".join("-" * width for width in widths))
    print(f"\n{len(table) - 1} skills. Open <skill>/SKILL.md in {ROOT} and follow it.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
