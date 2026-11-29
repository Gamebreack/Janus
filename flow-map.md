# Flow map — from an agent session to the operator

The path through the `session-modes` skill as its [README](README.md) describes it, from A (agent in a session) to B (operator). The README is the only source, and it lists the parts without an order. The order is not defined until the skill is written, so each part below is joined only to A and B and no stages are chained.

Renders on GitHub and claude.ai; VS Code needs a Mermaid extension.

> **Status:** draft — not reviewed (no fresh reviewer available when written; not rendered). Only the skill stub exists (`skills/session-modes/SKILL.md`: frontmatter and a placeholder body), so every stage is missing. Nothing else is committed yet.
> Lines: solid = exists · red dashed or red band = missing · dotted = optional or read-only · "no code yet" (or "not described") box = missing stage · grey = outside the target · light grey dashed box = side path

## 1. What happens

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"system-ui, -apple-system, Segoe UI, sans-serif","fontSize":"15px","primaryTextColor":"#1b221e","lineColor":"#8a968f","clusterBkg":"transparent","clusterBorder":"#b7c0ba","titleColor":"#5d6962","edgeLabelBackground":"#ffffff"},"flowchart":{"curve":"basis","nodeSpacing":22,"rankSpacing":30,"padding":14,"htmlLabels":true,"subGraphTitleMargin":{"top":6,"bottom":14}}}}%%
flowchart TD
    A["<b>Agent in a session</b><br/>working with an operator"]
    B["<b>Operator</b><br/>answers or reads results"]

    subgraph F1["Named in the README · order not defined yet"]
        S1["<b>Session mode</b><br/>no code yet"]
        S2["<b>Ask versus continue</b><br/>no code yet"]
        S3["<b>Presenting choices</b><br/>no code yet"]
    end

    %% 0: missing
    A -->|"in"| S1
    %% 1: missing
    A -->|"in"| S2
    %% 2: missing
    A -->|"in"| S3
    %% 3: missing
    S1 -->|"out"| B
    %% 4: missing
    S2 -->|"out"| B
    %% 5: missing
    S3 -->|"out"| B

    classDef ext fill:#e7eae8,stroke:#8a968f,color:#1b221e
    classDef p1 fill:#dbe8f6,stroke:#4a7fb5,color:#1b221e
    class A,B ext
    class S1,S2,S3 p1
    linkStyle 0,1,2,3,4,5 stroke:#c0392b,stroke-width:2.5px,stroke-dasharray:6 4
```

| Stage | In one line |
|---|---|
| Session mode | focused, or nearly autonomous. **No code yet.** |
| Ask versus continue | when to ask, when to keep working. **No code yet.** |
| Presenting choices | three options, or build two, compare. **No code yet.** |

## 2. Who talks to whom

The skill is meant to instruct the agent; the agent, not the skill, writes and sends the message. Colors here only tell who is who.

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"system-ui, -apple-system, Segoe UI, sans-serif","fontSize":"15px","primaryTextColor":"#1b221e","lineColor":"#8a968f","edgeLabelBackground":"#ffffff"},"flowchart":{"curve":"basis","nodeSpacing":36,"rankSpacing":44,"padding":14,"htmlLabels":true}}}%%
flowchart TD
    SK["<b>session-modes</b><br/>stub skill"]
    AG["<b>Agent</b><br/>any host that loads skills"]
    RD["<b>Operator</b><br/>the user"]

    %% 0: missing
    SK -->|"rules"| AG
    %% 1: missing
    AG -->|"questions, options"| RD

    classDef ext fill:#e7eae8,stroke:#8a968f,color:#1b221e
    classDef front fill:#ffffff,stroke:#3d4a43,color:#1b221e,stroke-width:1.5px
    classDef ours fill:#ffffff,stroke:#1b221e,color:#1b221e,stroke-width:2px
    class AG ext
    class RD front
    class SK ours
    linkStyle 0,1 stroke:#c0392b,stroke-width:2.5px,stroke-dasharray:6 4
```

## 3. The life of one session

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"system-ui, -apple-system, Segoe UI, sans-serif","fontSize":"15px","actorBkg":"#e7eae8","actorBorder":"#8a968f","actorTextColor":"#1b221e","actorLineColor":"#c3cbc6","signalColor":"#5d6962","signalTextColor":"#1b221e","sequenceNumberColor":"#ffffff","noteBkgColor":"#f1f3f1","noteBorderColor":"#b7c0ba","noteTextColor":"#1b221e"},"sequence":{"mirrorActors":false,"messageMargin":24,"boxMargin":8,"actorMargin":40,"messageFontSize":15,"actorFontSize":15,"noteFontSize":14}}}%%
sequenceDiagram
    autonumber
    participant SK as session-modes
    participant AG as Agent
    participant RD as Operator
    rect rgba(192, 57, 43, 0.10)
        SK-)AG: rules (missing · stub only)
        AG->>AG: settles the session mode
        AG->>RD: asks, or keeps working through the queue
        AG->>RD: presents three options, or builds two and compares
    end
```

All steps are missing: only the stub exists.

## Where it lives

| Stage | Path |
|---|---|
| All stages | `skills/session-modes/SKILL.md` (stub) |
| Checks | `scripts/validate.py`, `tests/` |

When the flow changes, the map changes in the same PR.

Updated 2026-11-29 · Janus main (no commits yet)
