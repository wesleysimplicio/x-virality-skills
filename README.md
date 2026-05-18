# X Virality Skills

Standalone repository for the `x-virality` skill.

It packages the skill itself, the source-grounded references it cites from the public X For You algorithm, Python tooling for validation and manifests, `llm-project-mapper` operational docs, and a small visual preview used by Playwright smoke tests.

![X Virality hero](skills/x-virality/assets/x-virality-hero.png)

## What this repo does

- Publishes `skills/x-virality/` as a portable skill for Codex, Claude Code, and compatible agent runtimes.
- Preserves a local snapshot of the algorithm files cited by the skill so `verify_refs` can protect against documentation drift.
- Ships helper CLIs for scoring, checklist reviews, manifest generation, measurement loops, and reference verification.
- Includes project-mapping docs from `llm-project-mapper` under [`docs/`](docs/) and [`.specs/`](.specs/).

![X Virality pipeline](skills/x-virality/assets/x-virality-pipeline.png)

## Repository layout

```text
x-virality-skills/
|-- agents/openai.yaml
|-- skills/x-virality/
|   |-- SKILL.md
|   |-- README.md
|   |-- references/
|   |-- assets/
|   `-- tools/
|-- src/x_virality_tools/
|-- tests/
|-- site/
|-- docs/
|-- .specs/
|-- home-mixer/
|-- thunder/
|-- phoenix/
|-- grox/
`-- candidate-pipeline/
```

## Install

### Skill install

Copy the skill into a local skill directory:

```bash
cp -R skills/x-virality ~/.codex/skills/
```

### Python tooling

Install the packaged CLIs locally:

```bash
python -m pip install -e .[test]
```

### Preview and browser smoke tests

```bash
npm install
```

## Validation

```bash
python -m x_virality_tools.verify_refs
python -m x_virality_tools.generate_agents --check
python -m pytest -v
npx playwright test --project=chromium
```

You can also open the local preview at [site/index.html](site/index.html).

## Packaging metadata

- [agents/openai.yaml](agents/openai.yaml): OpenAI/Codex publication metadata.
- [AGENTS.md](AGENTS.md): generated compatibility instructions for agent CLIs.
- [tota.skill.json](tota.skill.json): generated compatibility manifest for generic skill consumers.

## Mapping docs

The repo includes `llm-project-mapper` scaffolding and project maps. The most useful entry points are:

- [docs/local-setup.md](docs/local-setup.md)
- [docs/architecture-map.md](docs/architecture-map.md)
- [docs/domain-map.md](docs/domain-map.md)

## Release checklist

1. Run the validation commands above.
2. Regenerate manifests if `SKILL.md` or metadata changed.
3. Review the preview page and Playwright artifacts.
4. Tag and publish the repository.
