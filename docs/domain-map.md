# Domain Map

## Product Context

- Product: X Virality Skills
- Main users: maintainers packaging the skill and AI agents consuming it
- Goal: teach agents how to optimize X content for the public For You ranking logic without losing source traceability

## Core concepts

| Concept | Meaning | Source of truth |
|---|---|---|
| Skill | The reusable prompt/instruction package under `skills/x-virality/` | `skills/x-virality/SKILL.md` |
| Source-grounded reference | A cited algorithm file that must stay resolvable over time | `skills/x-virality/references/` plus source snapshot directories |
| Compatibility manifest | Generated artifacts for runtimes beyond the native skill format | `AGENTS.md`, `tota.skill.json` |
| Validation CLI | Tooling that checks or simulates repository behavior | `src/x_virality_tools/` |
| Release evidence | Test and smoke artifacts required before publishing | `pytest`, Playwright report, GitHub Actions |

## Critical rules

| Rule | Expected behavior | Where implemented | How to test |
|---|---|---|---|
| References must resolve | Every cited path should point to a file or directory in the repo or mapped source snapshot | `x_virality_tools.verify_refs` | `python -m x_virality_tools.verify_refs` |
| Compatibility manifests stay in sync | Repo-root artifacts must reflect `SKILL.md` metadata and file inventory | `x_virality_tools.generate_agents` | `python -m x_virality_tools.generate_agents --check` |
| Tooling stays regression-safe | Scoring, checklist, measurement, and manifest behavior stay stable | `tests/` | `python -m pytest -v` |
| Visual preview stays healthy | README assets and preview page keep rendering | `site/index.html`, `tests/e2e/smoke.spec.ts` | `npx playwright test --project=chromium` |
| Mapping stays current | Operational docs evolve with the repo | `docs/`, `.specs/` | docs review in each release PR |

## Important flows

### Skill consumption

1. A runtime loads `skills/x-virality/SKILL.md`.
2. The agent consults `references/` and source snapshots for evidence-backed guidance.
3. Optional tooling helps with scoring, checklist validation, or post-publication measurement.

### Release validation

1. Update the skill or source snapshot.
2. Regenerate manifests if metadata changed.
3. Run `verify_refs`, `pytest`, and Playwright.
4. Publish with tags once evidence is clean.
