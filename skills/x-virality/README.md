# X Virality Skill

A portable skill for AI agents that teaches them to write X content tuned to the public X For You algorithm bundled in this repository.

The skill is source-grounded: every claim points back to a file in `home-mixer/`, `phoenix/`, `thunder/`, `grox/`, or `candidate-pipeline/`. When the algorithm changes, the skill should change with it, and `tools/verify_refs.py` is the guardrail that checks those citations.

## Files

```text
skills/x-virality/
|-- SKILL.md
|-- checklist.md
|-- ROADMAP.md
|-- README.md
|-- references/
|   |-- algorithm-signals.md
|   |-- scoring-weights.md
|   |-- filters-and-vf.md
|   |-- video-playbook.md
|   |-- photo-playbook.md
|   |-- multimodal-playbook.md
|   |-- distribution/
|   |-- recipes/
|   `-- risk/
`-- tools/
    |-- README.md
    |-- verify_refs.py
    |-- score_simulator.py
    |-- checklist_cli.py
    |-- generate_agents.py
    |-- measurement_loop.py
    `-- tests/
```

## Install

### Codex / OpenAI packaging

Use the repo-level `agents/openai.yaml` as the publication metadata and the folder `skills/x-virality/` as the installable skill payload.

### Manual local install

```bash
cp -R skills/x-virality ~/.codex/skills/
```

### Optional compatibility artifacts

If a runtime still expects repo-root `AGENTS.md` or `tota.skill.json`, regenerate them with:

```bash
python skills/x-virality/tools/generate_agents.py
```

## Scope

This skill is for organic content on X. It does not cover:

- X Ads campaigns, auctions, or bidding
- Bots or automation against ToS
- Off-platform amplification
- Account safety appeals

## Tests

```bash
pip install pytest
python skills/x-virality/tools/verify_refs.py
python skills/x-virality/tools/generate_agents.py --check
pytest skills/x-virality/tools/tests -v
```
