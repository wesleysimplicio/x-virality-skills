# Tools

Five scripts plus pytest suites. They are packaged to work from the standalone `skills/x-virality/` layout.

## `verify_refs.py`

Walks every `.md` in the skill folder, extracts paths cited inside backticks, and asserts each one resolves to a real file in this repo.

```bash
python skills/x-virality/tools/verify_refs.py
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
python skills/x-virality/tools/generate_agents.py
python skills/x-virality/tools/generate_agents.py --check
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
pip install pytest
pytest skills/x-virality/tools/tests -v
```
