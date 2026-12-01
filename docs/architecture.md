# Architecture

The repository is a collection of procedural agent skills that share one [tool policy](tool-policy.md).

## Procedural skills

Thirteen skill folders (`pe-*/`), each with `SKILL.md` (the workflow), `references/` (tool-specific
procedures and checklists, loaded on demand) and `agents/openai.yaml` (UI metadata). `skills.json` is the
sidecar catalogue: access class (`open_source`, `free_proprietary`, `commercial`, `mixed`,
`target-dependent`), maturity, required tools, external-licence flag, open alternative, limitations, inputs
and outputs. `scripts/update_readme.py` and `scripts/validate_skills.py` keep the README, the catalogue and
the version consistent ([development.md](development.md)).

Two skills carry a small runnable example, executed in CI by `tests/test_open_examples.py`:

| Skill | Example | What CI checks |
| --- | --- | --- |
| `pe-python-control-analysis` | `scripts/buck_control.py` (python-control, averaged ideal CCM buck) | DC gain, final value and stable poles over 3 input voltages and 3 loads; rejection of non-physical inputs |
| `pe-ngspice-switching-validation` | `assets/ideal-buck.cir` (ideal switched 48 V buck) | ngspice runs it at 100 ns and 50 ns maximum step; mean output in 23-25 V and within 0.05 V between the two |

Everything else is text for an agent to follow; this repository does not execute it.

## What is not here any more

Versions 0.2.0 and 0.2.1 also contained the Python package `aipe_simulation` with the command `aipe-sim`:
ngspice location and runner, the dual-active-bridge switching-circuit generator, the waveform dataset and
analysis, and the single-phase-shift control baseline. In v0.3.0 it moved, with its tests and documents, to
[AIPE-Electrical-Design](https://github.com/AIPE-Labs/AIPE-Electrical-Design) v0.3.0, where the analytical
model of the same converter lives and the two are checked against each other.

| Up to v0.2.1 here | From AIPE-Electrical-Design v0.3.0 |
| --- | --- |
| `pip install aipe-simulation-skills`, `import aipe_simulation` | `pip install "aipe-electrical[sim]"`, `import aipe_electrical` |
| `aipe-sim doctor`, `aipe-sim dab ...`, `aipe-sim control ...` | `aipe-electrical ngspice doctor`, `aipe-electrical dab-sim ...`, `aipe-electrical dab-control ...` |
| `docs/dab-models.md`, `docs/dab-sps-control-spec.md`, `docs/waveform-dataset.md` | `docs/dab-simulation-models.md`, `docs/dab-control.md`, `docs/waveform-dataset.md` there |

The complete mapping of imports, commands and capability ids is in that repository's `CHANGELOG.md` (0.3.0).
The last revision of this repository that contains the package is the tag `v0.2.1`.
