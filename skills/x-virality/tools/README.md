# Tools

Five scripts plus pytest suites.

The skill payload itself can be copied and used on its own, but the release-oriented tooling is split into two modes:

- `checklist_cli.py`, `score_simulator.py`, and `measurement_loop.py` are useful from the skill payload itself.
- `verify_refs.py` and `generate_agents.py` require the full `x-virality-skills` repository checkout or an installed `x-virality-skills` package, because they depend on the bundled source snapshot and repo-root artifacts.

## `verify_refs.py`

Walks every `.md` in the skill folder, extracts paths cited inside backticks, and asserts each one resolves to a real file in this repo.

```bash
python -m x_virality_tools.verify_refs
```

## `score_simulator.py`

Python re-implementation of the structure of `home-mixer/scorers/ranking_scorer.rs::compute_weighted_score` plus diversity decay and OON multipliers. It is a heuristic explainer, not a Phoenix clone.

## `checklist_cli.py`

Interactive walker for `checklist.md`.

```bash
python skills/x-virality/tools/checklist_cli.py
python skills/x-virality/tools/checklist_cli.py --non-interactive --auto-pass
python skills/x-virality/tools/checklist_cli.py --json
```

## `generate_agents.py`

Regenerates optional compatibility artifacts at repo root:

- `AGENTS.md`
- `tota.skill.json`

```bash
python -m x_virality_tools.generate_agents
python -m x_virality_tools.generate_agents --check
```

## `measurement_loop.py`

Records predicted vs actual engagement per post and aggregates drift over time.

```bash
python skills/x-virality/tools/measurement_loop.py record --post-id 123 --predictions pred.json --actuals actual.json
python skills/x-virality/tools/measurement_loop.py summary
python skills/x-virality/tools/measurement_loop.py summary --json
```

Logs persist to `skills/x-virality/measurements/<post_id>.json`.

## Tests

```bash
python -m pip install -e .[test]
python -m pytest -v
```
