# Janus — session modes for agents

Janus holds `session-modes`, an optional Agent Skill: it will describe which session mode an agent is in, when to ask and when to keep working, and how to present choices to the operator.

> **Status: stub / work in progress.** The skill's rules are not written yet; `skills/session-modes/SKILL.md` is a placeholder. Nothing here is released.

## What it will do

- **Session mode:** focused and interactive, or nearly autonomous.
- **Ask versus continue:** when to stop and ask, and when to keep working through an operator queue.
- **Presenting choices:** three options, or build two and compare them (with Chimera or an A/B test).

The path through these parts is drawn in [flow-map.md](flow-map.md), with every unwritten part marked as missing.

## Install

Not installable yet. Once written, the skill follows the [Agent Skills](https://agentskills.io) format: a folder with a `SKILL.md`. Put `skills/session-modes/` wherever your host discovers skills.

### With MAO

Planned: [multi-agent-orchestration](https://github.com/Gamebreack/multi-agent-orchestration) (MAO) `mao-setup` will offer the skill as an optional y/N install, like its other optional skills. This is not wired into `mao-setup` yet.

## Repository layout

| Path | What |
|---|---|
| `skills/session-modes/SKILL.md` | the skill (stub) |
| `scripts/validate.py`, `tests/` | standard-library validator and its tests |
| `flow-map.md` | the intended flow, three diagrams |

## Contributing, security, license

[CONTRIBUTING.md](CONTRIBUTING.md) covers checks, hooks, versioning and releases; changes are listed in [CHANGELOG.md](CHANGELOG.md). Report vulnerabilities privately as described in [SECURITY.md](SECURITY.md). Licensed under [MIT](LICENSE).
