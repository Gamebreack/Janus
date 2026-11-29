# Flow map — from an agent session to the operator

The path through the `session-modes` skill, from A (agent in a session) to B (operator). Source: `skills/session-modes/SKILL.md` (sections 1–4) and the [README](README.md). The agent applies the rules; the skill itself sends nothing.

Renders on GitHub and claude.ai; VS Code needs a Mermaid extension.

> **Status:** reviewed by a fresh agent; not rendered. Every stage below exists in `skills/session-modes/SKILL.md`. First release: v0.1.0. `mao-setup` offers it as an optional skill once that change lands in MAO; until then, installing it is a manual copy.
> Lines: solid = exists · red dashed or red band = missing · dotted = optional or read-only · "no code yet" (or "not described") box = missing stage · grey = outside the target · light grey dashed box = side path

## 1. What happens

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"system-ui, -apple-system, Segoe UI, sans-serif","fontSize":"15px","primaryTextColor":"#1b221e","lineColor":"#8a968f","clusterBkg":"transparent","clusterBorder":"#b7c0ba","titleColor":"#5d6962","edgeLabelBackground":"#ffffff"},"flowchart":{"curve":"basis","nodeSpacing":22,"rankSpacing":30,"padding":14,"htmlLabels":true,"subGraphTitleMargin":{"top":6,"bottom":14}}}}%%
flowchart TD
    A["<b>Agent in a session</b><br/>working with an operator"]
    B["<b>Operator</b><br/>approves, answers, reads the queue"]

    subgraph F1["Phase 1 · Mode"]
        S1["<b>Determine the mode</b><br/>signals; ask once if unclear"]
    end

    subgraph F2["Phase 2 · Work"]
        S2["<b>Interactive</b><br/>plan, wait for approval"]
        S3["<b>Autonomous</b><br/>keep delivering, never wait"]
        Q["<b>Operator queue</b><br/>file with dated entries"]
    end

    subgraph F3["Phase 3 · Choices"]
        C1["<b>Interactive choice</b><br/>3 options, operator picks"]
        C2["<b>Autonomous choice</b><br/>agent decides, or queues"]
        C3["<b>Build two, compare</b><br/>Chimera or A/B test"]
    end

    A -->|"start"| S1
    S1 -->|"operator follows"| S2
    S1 -->|"operator away"| S3
    S3 -->|"needs operator"| Q
    S2 -->|"design or scope"| C1
    S3 -->|"choice"| C2
    C1 -.->|"if cheap to build"| C3
    C2 -->|"approaches differ"| C3
    C2 -->|"design or scope"| Q
    C1 -->|"options"| B
    S2 -->|"plan, one question"| B
    Q -->|"read later"| B
    C3 -->|"result"| B

    classDef ext fill:#e7eae8,stroke:#8a968f,color:#1b221e
    classDef p1 fill:#dbe8f6,stroke:#4a7fb5,color:#1b221e
    classDef p2 fill:#fbefd2,stroke:#c3962c,color:#1b221e
    classDef p3 fill:#d8eee2,stroke:#3f8f68,color:#1b221e
    class A,B ext
    class S1 p1
    class S2,S3,Q p2
    class C1,C2,C3 p3
```

| Phase | In one line |
|---|---|
| Mode | Interactive or autonomous, from what the operator says, how the session started, or an explicit grant. Ask once if unclear; follow any switch. |
| Work | Interactive: plan, wait for approval, one write and one question at a time. Autonomous: keep delivering and queue anything needing the operator; irreversible, outward-facing or out-of-scope work is queued, not done. |
| Choices | Interactive: three options plus a recommendation. Autonomous: technical choices are the agent's, scope choices are queued. Two genuinely different approaches: build both and synthesize. |

## 2. Who talks to whom

The skill instructs the agent; the agent, not the skill, writes to the operator or the queue file. Colors here only tell who is who.

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"system-ui, -apple-system, Segoe UI, sans-serif","fontSize":"15px","primaryTextColor":"#1b221e","lineColor":"#8a968f","edgeLabelBackground":"#ffffff"},"flowchart":{"curve":"basis","nodeSpacing":36,"rankSpacing":44,"padding":14,"htmlLabels":true}}}%%
flowchart TD
    SK["<b>session-modes</b><br/>the skill"]
    AG["<b>Agent</b><br/>any host that loads skills"]
    RD["<b>Operator</b><br/>the user"]
    QF["<b>Operator queue</b><br/>project file"]
    SY["<b>Chimera</b><br/>optional synthesis skill"]

    SK -->|"rules"| AG
    AG -->|"questions, options"| RD
    AG -->|"entries"| QF
    QF -.->|"read later"| RD
    AG -.->|"two attempts"| SY

    classDef ext fill:#e7eae8,stroke:#8a968f,color:#1b221e
    classDef front fill:#ffffff,stroke:#3d4a43,color:#1b221e,stroke-width:1.5px
    classDef ours fill:#ffffff,stroke:#1b221e,color:#1b221e,stroke-width:2px
    class AG,SY,QF ext
    class RD front
    class SK ours
```

## 3. The life of one session

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"system-ui, -apple-system, Segoe UI, sans-serif","fontSize":"15px","actorBkg":"#e7eae8","actorBorder":"#8a968f","actorTextColor":"#1b221e","actorLineColor":"#c3cbc6","signalColor":"#5d6962","signalTextColor":"#1b221e","sequenceNumberColor":"#ffffff","noteBkgColor":"#f1f3f1","noteBorderColor":"#b7c0ba","noteTextColor":"#1b221e"},"sequence":{"mirrorActors":false,"messageMargin":24,"boxMargin":8,"actorMargin":40,"messageFontSize":15,"actorFontSize":15,"noteFontSize":14}}}%%
sequenceDiagram
    autonumber
    participant SK as session-modes
    participant AG as Agent
    participant RD as Operator
    participant QF as Operator queue
    SK-)AG: rules
    AG->>AG: settles the mode from the signals
    opt mode unclear
        AG->>RD: asks once
    end
    alt interactive
        AG->>RD: plan and one question at a time
        RD->>AG: approves
        AG->>AG: applies one write at a time
    else autonomous
        AG->>QF: writes an entry for anything blocked
        AG->>AG: keeps working on the rest
    end
    AG->>RD: three options (interactive) or a short report
```

## Where it lives

| Phase | Path |
|---|---|
| Mode, Work, Choices | `skills/session-modes/SKILL.md` |
| Checks | `scripts/validate.py`, `tests/` |

When the flow changes, the map changes in the same PR.

Updated 2026-11-29 · Janus main 59816c6
