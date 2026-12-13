# Changelog

## 0.3.1 — 2026-12-13

Manifest and one helper script; the thirteen skills are unchanged.

- `aipe.yaml` declares how to start (`quickstart`) and what the collection is for (`tasks`), so the AIPE
  Registry index no longer shows this repository as "missing: install, self_test". There is no package to
  install: the start is a shallow clone of the release tag, the self-test is `scripts/validate_skills.py`
  run from that clone, and the first command lists the skills.
- New `scripts/list_skills.py`: prints `skills.json` as a table (skill, access, tools it names, open
  alternative). Standard library only.
- `aipe.yaml` states what the self-test does not show: it checks that skill folders, `skills.json`, README
  and version agree; it runs no simulation tool and says nothing about engineering correctness.

## 0.3.0 — 2026-12-01

This repository goes back to what its name says: usage skills for simulation tools. The Python package
`aipe_simulation` (executed ngspice simulation of the dual active bridge, waveform analysis, control design)
moved to [AIPE-Electrical-Design](https://github.com/AIPE-Labs/AIPE-Electrical-Design) v0.3.0, where the
analytical model of the same converter lives and the two are now checked against each other. The code was
taken from this repository's tag `v0.2.1` (commit `493b64a`), which remains the last revision containing it.

- Removed: `src/aipe_simulation/`, `pyproject.toml` (distribution `aipe-simulation-skills`, command
  `aipe-sim`), the package tests and their fixture, `docs/dab-models.md`, `docs/dab-sps-control-spec.md`,
  `docs/waveform-dataset.md`, and the `Package tests` workflow. All of them continue in
  AIPE-Electrical-Design; its `CHANGELOG.md` (0.3.0) maps every import, command and capability id.
  In short: `import aipe_simulation...` becomes `import aipe_electrical...` after
  `pip install "aipe-electrical[sim]"`, and `aipe-sim doctor | dab ... | control ...` becomes
  `aipe-electrical ngspice doctor | dab-sim ... | dab-control ...`.
- Kept: the thirteen skills, `skills.json`, the two skill examples (`pe-python-control-analysis` buck loop,
  `pe-ngspice-switching-validation` buck netlist) with `tests/test_open_examples.py` and
  `tests/test_metadata.py`. CI still installs python-control and ngspice for them and fails on a skip.
- `aipe.yaml`: the capability ids `switching-circuit-simulation`, `averaged-control-analysis`,
  `dab-switching-circuit-generation`, `waveform-analysis-engine` and `solver-tool-qualification` are no longer
  declared here; `aipe.electrical-design` declares them. The simulation and control skills are declared as
  `circuit-simulation-tool-usage` and `control-analysis-tool-usage`. `mechanical-packaging`,
  `pcb-power-stage-review`, `field-analysis-problem-setup` and `digital-control-debugging` are unchanged.
- The three skills that referred to the package (`pe-ngspice-switching-validation`,
  `pe-python-control-analysis`, `pe-dsp-fpga-control-debug`) now point to AIPE-Electrical-Design with the new
  commands.
- The version lives in the file `VERSION` (there is no Python distribution any more).
  `scripts/validate_skills.py` also checks that the changelog has a section for it and that nothing in the
  repository still refers to the moved package outside the files that record this history.
- `.github/workflows/release.yml`: after `Skills Validation` succeeds on `main`, creates the tag `v<version>`
  and a GitHub Release from this changelog's section when the tag does not exist yet.

## 0.2.1 — 2026-11-27

First tagged release, published from the AIPE-Labs organisation. Version 0.2.0 was never tagged; results
recorded with it (for example in AIPE-Workflows) carry `0.2.0` in their provenance. For the same
specification 0.2.1 generates a byte-identical netlist and the Python API is unchanged.

- Licence: MIT (`LICENSE`, `pyproject.toml`, `aipe.yaml`). The repository previously declared no licence.
- Metadata and links point to `AIPE-Labs`; the Engineering State schema reference uses the AIPE-Core
  v0.1.0 identifier under `https://raw.githubusercontent.com/AIPE-Labs/AIPE-Core/v0.1.0/schemas/`.
- Reproducibility: the Level 2 (behavioural) DAB run that AIPE-Workflows relies on is now executed in CI
  with the Ubuntu ngspice package and compared with the result recorded on Windows with ngspice 47
  (`tests/test_dab_level2_ngspice.py`, `docs/validation.md`).
- The layout of `waveforms.h5` is documented (`docs/waveform-dataset.md`) and pinned by a test. The format
  itself (`aipe-waveform-dataset/0.1`) is unchanged.
- CLI: `aipe-sim dab run --analytic-start` starts from the analytic periodic series current, so the
  default 10 kW example is a valid steady state in 24 cycles. Without it the default circuit needs about
  130 cycles, and the README command used to report `not_steady_state`.
- CLI, behaviour change: `aipe-sim dab run` now exits with 2 when the solver completes but the result is
  not a valid periodic steady state (previously 0). 0 still means valid, 1 still means the solver failed.
  `run_dab` and the rest of the Python API are unaffected.
- Python 3.13 added to the CI matrix.
- Documentation corrected where it claimed more or less than the evidence: Level 2 total loss (132 W, not
  136 W), reproduction commands, the validation record, and a plain statement that the proprietary-tool
  skills are written procedures that bundle and execute nothing. `docs/review-2026-11.md` lists the open
  problems that were not fixed in this release.

## 0.2.0 — 2026-10-21 (not tagged)

- `aipe_simulation` package: ngspice location, qualification and batch runner, raw-file parser, DAB
  circuit specification and netlist generator (Level 1 ideal, Level 2 behavioural), waveform dataset and
  analysis engine, host-side single-phase-shift control baseline, `aipe-sim` CLI.

## 0.1.0 — 2026-10-07 (not tagged)

- Thirteen agent skills with `skills.json`, tool policy and capability manifest.
