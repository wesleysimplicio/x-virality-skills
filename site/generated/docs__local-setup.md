# Local Setup

## Prerequisites

- Python 3.11 or newer
- Node.js 18 or newer
- Git
- Network access for `npm install` and optional package publication

## Install

```bash
python -m pip install -e .[test]
npm install
```

## Working surfaces

- Skill payload: `skills/x-virality/`
- Python CLIs: `src/x_virality_tools/` and repo-root wrappers in `tools/`
- Visual preview: `site/index.html`
- Mapping docs: `docs/` and `.specs/`

## Validate

```bash
python -m x_virality_tools.verify_refs
python -m x_virality_tools.generate_agents --check
python -m pytest -v
npx playwright test --project=chromium
```

## Expected local outputs

| Output | Location | How to check |
|---|---|---|
| Generated manifests | `AGENTS.md`, `tota.skill.json` | `python -m x_virality_tools.generate_agents --check` |
| Source reference audit | terminal output | `python -m x_virality_tools.verify_refs` |
| Unit/regression suite | `pytest` summary | `python -m pytest -v` |
| Browser smoke artifacts | `playwright-report/`, `test-results/` | `npx playwright test --project=chromium` |

## Evidence

Use the Playwright report plus the preview page screenshot as the default visual evidence for release validation.
