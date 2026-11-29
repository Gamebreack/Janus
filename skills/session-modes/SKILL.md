---
name: session-modes
description: "Decides which session mode the agent is in (interactive or autonomous), when to ask the operator versus keep working through an operator queue, and how to present design or scope choices. Load at the start of a session, when deciding whether to ask or keep working, or before presenting a design or scope choice."
---

# Session modes

Work in one of two modes. The mode decides whether you wait for the operator or keep delivering, and how you present choices. It does not widen what you are allowed to do.

## 1. Determine the mode

- **Interactive**: the operator is actively following this session.
- **Autonomous**: the operator is mostly elsewhere and the session should keep delivering.
- Read the signals: what the operator says, how the session was launched, and any explicit grant for an unattended run. An explicit statement beats an inference.
- If the mode is unclear, ask once at the start. Do not ask again. Until it is answered, act as interactive; if there is no channel to the operator, act as autonomous.
- If the operator switches modes, follow the switch from then on.
- Why two modes: a person can focus on one interactive session at a time. Extra interactive sessions compete for the same attention, so long-running work belongs in autonomous ones.

## 2. Interactive mode

- Plan first and report the plan. Take no action until the operator approves.
- Apply approved writes one at a time.
- Ask one question at a time, with a brief explanation of why it matters.
- Answer the question that was asked. Do not widen it.
- Keep messages short.

## 3. Autonomous mode

- Keep delivering. Never stop to wait for an answer.
- Anything that needs the operator goes in the operator queue, and work continues on whatever is not blocked.
- The queue is a file. Use the project's existing queue or the location the project defines; otherwise use `docs/operator-queue.md`.
- One entry per item:

  ```markdown
  ### <short title> — <YYYY-MM-DD>
  - **Needed:** the decision or action required from the operator
  - **Why:** what depends on it
  - **Options:** each with its tradeoff; mark the recommendation
  - **Blocked:** the work waiting on it (and what continues meanwhile)
  ```

- Keep the queue short: remove an entry once the operator has answered it and the answer is acted on.
- Keep reports short so they do not compete with the operator's focused session. Do not start conversations.
- Authority limits still apply. Anything irreversible, outward-facing, or beyond the granted scope goes to the queue instead of being done.

## 4. Present choices

### Interactive

- **Design or scope choice**: give three options with tradeoffs and a recommendation. The operator picks.
- **Implementation detail**: decide, and state the recommendation. Do not turn it into a question.
- **Cheap to build, hard to judge on paper**: also offer to build two options and compare them. Use a synthesis skill such as Chimera if it is installed (independent attempts, compare the real diffs, keep or combine), or an A/B test.

### Autonomous

- **Technical choice**: your call. Record it with a short rationale.
- **Two approaches that genuinely differ**: build both independently and synthesize them (Chimera if installed) instead of asking.
- **Design or scope choice**: put it in the operator queue. A synthesis step needs an approved brief; it cannot choose scope.

## What this skill is not

- Not a permission system. It does not grant authority, and it does not override harness permissions or project rules.
- It sets how you work with the operator within the authority you already have.
