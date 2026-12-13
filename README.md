# AIPE — Simulation Skills

AIPE Simulation Skills is the collection of simulation-tool usage skills of **AI for Power Engineering**:
13 procedural `SKILL.md` workflows that tell an agent how to use circuit, control, CAD, PCB and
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

- 13 skills with maturity and tool-access classification in `skills.json`; procedures live in each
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

| Skill | Maturity | Access | Focus | References |
| --- | --- | --- | --- | ---: |
| [`pe-ansys-electromagnetic-thermal`](./pe-ansys-electromagnetic-thermal/SKILL.md) | usable | commercial | ANSYS Electromagnetic And Thermal Simulation For Power Electronics | 4 |
| [`pe-comsol-electromagnetic-thermal`](./pe-comsol-electromagnetic-thermal/SKILL.md) | usable | commercial | COMSOL Electromagnetic And Thermal Simulation For Power Electronics | 4 |
| [`pe-control-loop-debug`](./pe-control-loop-debug/SKILL.md) | usable | mixed | Power Electronics Control-Loop Simulation And Debugging | 4 |
| [`pe-dsp-fpga-control-debug`](./pe-dsp-fpga-control-debug/SKILL.md) | usable | target-dependent | DSP And FPGA Power Electronics Control Debugging | 4 |
| [`pe-freecad-converter-packaging`](./pe-freecad-converter-packaging/SKILL.md) | scaffold | open_source | Converter Mechanical Packaging with FreeCAD | 1 |
| [`pe-kicad-power-stage-review`](./pe-kicad-power-stage-review/SKILL.md) | scaffold | open_source | Power-Stage PCB Review with KiCad | 1 |
| [`pe-ltspice-power-electronics`](./pe-ltspice-power-electronics/SKILL.md) | usable | free_proprietary | LTspice Power Electronics Simulation | 3 |
| [`pe-ngspice-switching-validation`](./pe-ngspice-switching-validation/SKILL.md) | usable | open_source | Switching Circuit Validation with ngspice | 1 |
| [`pe-open-fea-problem-setup`](./pe-open-fea-problem-setup/SKILL.md) | scaffold | open_source | Open Field-Analysis Problem Setup | 1 |
| [`pe-plecs-power-electronics`](./pe-plecs-power-electronics/SKILL.md) | usable | commercial | PLECS Power Electronics Simulation | 4 |
| [`pe-python-control-analysis`](./pe-python-control-analysis/SKILL.md) | prototype | open_source | Converter Averaged Control Analysis | 1 |
| [`pe-simetrix-simplis-power-electronics`](./pe-simetrix-simplis-power-electronics/SKILL.md) | usable | commercial | SIMetrix/SIMPLIS Power Electronics Simulation | 4 |
| [`pe-simulink-power-electronics`](./pe-simulink-power-electronics/SKILL.md) | usable | commercial | MATLAB/Simulink Power Electronics Simulation | 3 |

## Project Information

- Version: 0.3.1 (`VERSION`)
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
