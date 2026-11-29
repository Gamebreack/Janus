# Janus — one focused session, the rest keep delivering

[![Latest release](https://img.shields.io/github/v/release/Gamebreack/Janus)](https://github.com/Gamebreack/Janus/releases)
[![License: MIT](https://img.shields.io/github/license/Gamebreack/Janus)](LICENSE)
[![Validate](https://github.com/Gamebreack/Janus/actions/workflows/validate.yml/badge.svg)](https://github.com/Gamebreack/Janus/actions/workflows/validate.yml)

Janus holds `session-modes`, an optional Agent Skill for two familiar failures: the agent that keeps interrupting you, and the agent that runs off without asking. It has the agent work in one of two modes. In interactive mode it plans, waits and asks one question at a time. In autonomous mode it keeps going and leaves anything that needs you in a short queue. That lets you focus on one session while others deliver unattended.

> **Status:** v0.1.0 is the first release.

## What you get

- **Attention where it counts**: one session gets your focus; long-running work goes to sessions that do not wait for you.
- **Fewer interruptions**: unattended sessions park what needs a decision instead of stalling on it, and carry on with everything else.
- **Fewer surprises**: attended sessions plan first and ask before acting.
- **Easy-to-judge choices**: design and scope decisions arrive as clear options with a recommendation, not open-ended questions.
- **No new authority**: the skill changes how the agent works with you, never what it is allowed to do.
- **Portable**: plain Markdown instructions. No runner, no required host, model or service.

## How it works

The agent first works out which mode it is in, then handles questions and choices accordingly. Full flow, checked against the skill: [flow-map.md](flow-map.md). Exact behavior: [SKILL.md](skills/session-modes/SKILL.md).

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"system-ui, -apple-system, Segoe UI, sans-serif","fontSize":"15px","primaryTextColor":"#1b221e","lineColor":"#8a968f","clusterBkg":"transparent","clusterBorder":"#b7c0ba","titleColor":"#5d6962","edgeLabelBackground":"#ffffff"},"flowchart":{"curve":"basis","nodeSpacing":22,"rankSpacing":30,"padding":14,"htmlLabels":true}}}%%
flowchart LR
    M["<b>Determine mode</b><br/>signals, or ask once"]
    I["<b>Interactive</b><br/>plan, wait for approval"]
    A["<b>Autonomous</b><br/>keep delivering"]
    Q1["<b>One question</b><br/>at a time"]
    Q2["<b>Operator queue</b><br/>file of open items"]
    C1["<b>Three options</b><br/>with a recommendation"]
    C2["<b>Build two, compare</b><br/>real results"]

    M --> I
    M --> A
    I --> Q1
    A --> Q2
    Q1 --> C1
    Q2 --> C2
    Q1 -.-> C2

    classDef p1 fill:#dbe8f6,stroke:#4a7fb5,color:#1b221e
    classDef p2 fill:#fbefd2,stroke:#c3962c,color:#1b221e
    classDef p3 fill:#d8eee2,stroke:#3f8f68,color:#1b221e
    classDef p4 fill:#e7def4,stroke:#7a5aa6,color:#1b221e
    class M p1
    class I,Q1 p2
    class A,Q2 p3
    class C1,C2 p4
    linkStyle 6 stroke:#8a968f,stroke-width:1.5px,stroke-dasharray:2 3
```

## Example

A sample operator-queue entry, as an unattended session might leave it. The content is invented; the exact format lives in the skill, under [Autonomous mode](skills/session-modes/SKILL.md#3-autonomous-mode).

```markdown
### Choose the report layout — 2026-01-15
- **Needed:** pick how the weekly report is grouped
- **Why:** the export step depends on the layout
- **Options:** by team (simple, hides cross-team work); by project (clearer, needs a project field) — recommended
- **Blocked:** export formatting (tests and data loading continue meanwhile)
```

## Install

The skill follows the [Agent Skills](https://agentskills.io) format: a folder with a `SKILL.md`. Copy `skills/session-modes/` into the skills folder your host discovers skills from, or give `SKILL.md` to an agent directly.

```bash
git clone https://github.com/Gamebreack/Janus.git
# then copy or symlink Janus/skills/session-modes into your host's skills directory
```

### With MAO

[multi-agent-orchestration](https://github.com/Gamebreack/multi-agent-orchestration) (MAO) `mao-setup` offers the skill as an optional y/N install once [PR #17](https://github.com/Gamebreack/multi-agent-orchestration/pull/17) there is merged. Until then, copy it by hand as above.

## Works well with

It pairs with the optional `progress-display` ([Abacus](https://github.com/Gamebreack/Abacus)) and `item-report` ([Herald](https://github.com/Gamebreack/Herald)) skills, and with [Chimera](https://github.com/Gamebreack/Chimera) for building two approaches and synthesizing them. None of them is required.

## Repository layout

| Path | What |
|---|---|
| `skills/session-modes/SKILL.md` | the skill |
| `scripts/validate.py`, `tests/` | standard-library validator and its tests |
| `flow-map.md` | the flow, three diagrams |

## Contributing, security, license

[CONTRIBUTING.md](CONTRIBUTING.md) covers checks, hooks, versioning and releases; changes are listed in [CHANGELOG.md](CHANGELOG.md). Report vulnerabilities privately as described in [SECURITY.md](SECURITY.md). Licensed under [MIT](LICENSE).
