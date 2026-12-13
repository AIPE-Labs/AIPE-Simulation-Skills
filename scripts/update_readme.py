#!/usr/bin/env python3
"""Generate README.md from skill metadata and the repository version.

The README follows the AIPE README template (Features / Installation / Usage /
Project Information / Documentation) with one generated section, the skill
catalogue, built from ``*/SKILL.md`` and ``skills.json``. The version is read
from the ``VERSION`` file so the README cannot drift from the release.
"""

from __future__ import annotations

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
VERSION_FILE = ROOT / "VERSION"

PLANNED_SKILLS: list[dict[str, str]] = []


def parse_frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        raise ValueError(f"Missing frontmatter: {path}")

    data: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip().strip('"')
    return data


def first_heading(path: Path) -> str:
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return path.parent.name


def repository_version() -> str:
    """Return the version in the ``VERSION`` file (one line, ``MAJOR.MINOR.PATCH``)."""
    version = VERSION_FILE.read_text(encoding="utf-8").strip()
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        raise ValueError(f"VERSION must hold MAJOR.MINOR.PATCH, got {version!r}")
    return version


def skill_rows() -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    policy = {s['id']: s for s in json.loads((ROOT / 'skills.json').read_text(encoding="utf-8"))['skills']}
    for skill_md in sorted(ROOT.glob("*/SKILL.md")):
        if skill_md.parts[-2].startswith("."):
            continue
        meta = parse_frontmatter(skill_md)
        references = sorted((skill_md.parent / "references").glob("*.md"))
        agents = skill_md.parent / "agents" / "openai.yaml"
        rows.append(
            {
                "folder": skill_md.parent.name,
                "name": meta.get("name", skill_md.parent.name),
                "title": first_heading(skill_md),
                "description": meta.get("description", ""),
                "references": str(len(references)),
                "status": policy[skill_md.parent.name]['maturity'] if agents.exists() else "draft",
                "access": policy[skill_md.parent.name]['access'],
            }
        )
    return rows


def generate() -> str:
    rows = skill_rows()
    version = repository_version()

    active_table = "\n".join(
        [
            "| Skill | Maturity | Access | Focus | References |",
            "| --- | --- | --- | --- | ---: |",
            *[
                f"| [`{row['name']}`](./{row['folder']}/SKILL.md) | {row['status']} | {row['access']} | {row['title']} | {row['references']} |"
                for row in rows
            ],
        ]
    )

    planned_section = ""
    if PLANNED_SKILLS:
        planned_table = "\n".join(
            [
                "| Planned Skill | Status | Focus |",
                "| --- | --- | --- |",
                *[
                    f"| `{item['name']}` | {item['status']} | {item['focus']} |"
                    for item in PLANNED_SKILLS
                ],
            ]
        )
        planned_section = f"\n### Planned skills\n\n{planned_table}\n"

    return f"""# AIPE — Simulation Skills

AIPE Simulation Skills is the collection of simulation-tool usage skills of **AI for Power Engineering**:
{len(rows)} procedural `SKILL.md` workflows that tell an agent how to use circuit, control, CAD, PCB and
field-analysis tools on a power-electronics problem. Open-source tools (ngspice, python-control, FreeCAD,
KiCad, Gmsh/Elmer) are the default path; LTspice, PLECS, MATLAB/Simulink, SIMetrix/SIMPLIS, ANSYS and COMSOL
remain optional, externally licensed integrations. Contracts come from AIPE-Core; the manifest is indexed by
AIPE-Registry.

**Where the code went.** Up to v0.2.1 this repository also contained the Python package `aipe_simulation`
(executed ngspice simulation of the dual active bridge, waveform analysis, control design; command
`aipe-sim`). From v0.3.0 that code lives in
[AIPE-Electrical-Design](https://github.com/AIPE-Labs/AIPE-Electrical-Design) v0.3.0 as part of
`aipe_electrical` (`pip install "aipe-electrical[sim]"`, command `aipe-electrical`), next to the analytical
model it is checked against. Its changelog maps every old import and command to the new one. The last
version of this repository with the package is the tag `v0.2.1`.

## Features

- {len(rows)} skills with maturity and tool-access classification in `skills.json`; procedures live in each
  skill's `references/`. A skill is a written procedure for an agent, not a program
- Two small runnable examples that belong to skills and are executed in CI: an averaged buck loop with
  python-control (`pe-python-control-analysis`) and an ideal switched buck netlist for ngspice
  (`pe-ngspice-switching-validation`)
- Deterministic README generation and skill validation enforced in CI

## Installation

Nothing to install for the skills themselves: they are Markdown. The two examples need Python 3.10 or
newer with `pe-python-control-analysis/requirements.txt`, and ngspice on `PATH` for the netlist
(`sudo apt-get install ngspice` on Ubuntu). No vendor software, device model or library is bundled: a skill
that names LTspice, PLECS, MATLAB/Simulink, SIMetrix/SIMPLIS, ANSYS or COMSOL needs your own installation
and licence of that tool.

```sh
python -m pip install -r pe-python-control-analysis/requirements.txt
```

## Usage

To use a skill in Codex, copy its folder into your skills directory and invoke it by name, for example
`Use $pe-ngspice-switching-validation to check this switching netlist`; see
[docs/development.md](docs/development.md).

```sh
python pe-python-control-analysis/scripts/buck_control.py --output buck-result.json
python scripts/list_skills.py                     # the thirteen skills as a table
python scripts/validate_skills.py                 # skill folders, skills.json, README freshness, version
python -m unittest discover -s tests -v           # the ngspice example is skipped when ngspice is absent
```

## Skill catalogue

{active_table}
{planned_section}
## Project Information

- Version: {version} (`VERSION`)
- Status: Alpha (`aipe.yaml` maturity `usable`). CAD, PCB and FEA skills are scaffolds, MCP connectors are
  evaluated only, the proprietary-tool skills have not been executed by this repository, and no hardware
  validation is claimed
- Developer: Fulong Li
- Organisation: Spirit Connect / AIPE Labs
- License: MIT ([LICENSE](LICENSE)). Third-party tools and vendor device models keep their own licences and
  are not part of this repository
- Repository: <https://github.com/AIPE-Labs/AIPE-Simulation-Skills> · [Changelog](CHANGELOG.md)

## Documentation

- [Using and adding skills, conventions, README regeneration, CI and releases](docs/development.md)
- [Architecture: skill layout and what this repository does not contain](docs/architecture.md)
- [Validation record: what has been executed, where, and how to repeat it](docs/validation.md)
- [Tool policy and capability matrix](docs/tool-policy.md) · [Core mapping](docs/core-mapping.md) ·
  [Review of November 2026: open problems and proposals](docs/review-2026-11.md)
- [Skill metadata](skills.json) · [Capability manifest](aipe.yaml)
"""


def main() -> None:
    README.write_text(generate(), encoding="utf-8")


if __name__ == "__main__":
    main()
