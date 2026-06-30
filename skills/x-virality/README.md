# X Virality Skill

A portable skill for AI agents that teaches them to write X content tuned to the public X For You algorithm bundled in this repository.

The skill is source-grounded: every claim points back to a file in `home-mixer/`, `phoenix/`, `thunder/`, `grox/`, or `candidate-pipeline/`. When the algorithm changes, the skill should change with it, and `tools/verify_refs.py` is the guardrail that checks those citations.

![X Virality hero](assets/x-virality-hero.png)

![X Virality pipeline](assets/x-virality-pipeline.png)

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
    `-- measurement_loop.py
```

## Install

### Codex / OpenAI packaging

Use the repo-level `agents/openai.yaml` as the publication metadata and the folder `skills/x-virality/` as the installable skill payload.

### Manual local install

```bash
cp -R skills/x-virality ~/.codex/skills/
```

### Optional compatibility artifacts

If a runtime still expects repo-root `AGENTS.md` or `tota.skill.json`, regenerate them from the full repository checkout or from an installed `x-virality-skills` package:

```bash
python -m x_virality_tools.generate_agents
```

## Scope

This skill is for organic content on X. It does not cover:

- X Ads campaigns, auctions, or bidding
- Bots or automation against ToS
- Off-platform amplification
- Account safety appeals

## Optional evidence packets

For higher-confidence drafts, bring a small evidence packet before using the skill. The packet can come from owned analytics, customer notes, or an approved OpenClaw/TweetClaw export of public X posts.

Use evidence packets to ground:

- audience language
- public post URLs or IDs
- observed engagement counts
- repeated objections or questions
- screenshots, clips, or examples the user is allowed to reuse

Keep source evidence read-only. This skill can score, rewrite, and plan content, but it should not post, schedule, reply, like, follow, or mutate an X account.

## Tests

```bash
python -m pip install -e .[test]
python -m x_virality_tools.verify_refs
python -m x_virality_tools.generate_agents --check
python -m pytest -v
```

## Tooling note

Copying only `skills/x-virality/` is enough to use the skill with an agent runtime.
Source-grounded verification and compatibility artifact generation are repository-level release checks and require the full `x-virality-skills` checkout or the installed Python package.
