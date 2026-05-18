# Architecture Map

## System Shape

- Type: standalone skill repository
- Primary payload: `skills/x-virality/`
- Tooling layer: `src/x_virality_tools/` with repo-root wrappers in `tools/`
- Evidence layer: `site/` plus Playwright smoke coverage
- Mapping layer: `docs/`, `.specs/`, `AGENTS.md`, `agents/openai.yaml`

## Main request path

```text
User asks for X post optimization
-> runtime loads skills/x-virality/SKILL.md
-> agent opens references and optional tooling
-> helper CLIs validate refs, manifests, checklist, or measurement logs
-> release validation runs pytest + Playwright + GitHub Actions
```

## Key directories

- `skills/x-virality/`: skill content, references, assets, roadmap, checklist, tool wrappers
- `src/x_virality_tools/`: packaged implementations for the CLIs
- `tests/`: unit and regression tests for the Python layer
- `site/`: local preview surface for Playwright smoke tests
- `docs/` and `.specs/`: llm-project-mapper operational documentation
- `home-mixer/`, `phoenix/`, `thunder/`, `grox/`, `candidate-pipeline/`: source snapshots cited by the skill

## Validation flow

```text
SKILL.md / references change
-> x-virality-generate-agents regenerates compatibility artifacts
-> x-virality-verify-refs confirms cited paths still resolve
-> pytest validates behavior and regressions
-> Playwright checks the preview surface renders published assets
```

## Deployment and publishing

- GitHub Actions workflow: `.github/workflows/verify-skill.yml`
- Publish metadata: `agents/openai.yaml`
- Compatibility manifests: `AGENTS.md`, `tota.skill.json`
- Release unit: Git tag on the repository
