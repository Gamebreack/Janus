# Janus — session modes for agents

Janus holds `session-modes`, an optional Agent Skill: it says which session mode an agent is in, when to ask and when to keep working, and how to present choices to the operator.

> **Status: skill written, not released.** `skills/session-modes/SKILL.md` holds the rules. It has not been tagged or released, and it is not wired into `mao-setup` yet.

## What it does

It covers three things: which session mode the agent is in (interactive or autonomous), when to ask the operator versus keep working through an operator queue, and how to present design or scope choices. The rules live in one place, [`skills/session-modes/SKILL.md`](skills/session-modes/SKILL.md); the path through them is drawn in [flow-map.md](flow-map.md).

## Install

The skill follows the [Agent Skills](https://agentskills.io) format: a folder with a `SKILL.md`. Install it by hand: copy `skills/session-modes/` into the skills folder your host discovers skills from.

### With MAO

Planned: [multi-agent-orchestration](https://github.com/Gamebreack/multi-agent-orchestration) (MAO) `mao-setup` will offer the skill as an optional y/N install, like its other optional skills. This is not wired into `mao-setup` yet, so use the manual copy above.

## Repository layout

| Path | What |
|---|---|
| `skills/session-modes/SKILL.md` | the skill |
| `scripts/validate.py`, `tests/` | standard-library validator and its tests |
| `flow-map.md` | the flow, three diagrams |

## Contributing, security, license

[CONTRIBUTING.md](CONTRIBUTING.md) covers checks, hooks, versioning and releases; changes are listed in [CHANGELOG.md](CHANGELOG.md). Report vulnerabilities privately as described in [SECURITY.md](SECURITY.md). Licensed under [MIT](LICENSE).
