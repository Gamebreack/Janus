# Janus — repo rules

This repo holds the `session-modes` Agent Skill (which session mode the agent is in, when to ask versus keep working, and how to present choices) and a standard-library validator for it. First release: v0.1.0.

## Hard rules

- No commits, pushes, tags, releases or remote changes without explicit operator authorization. Workers never commit or push. Before committing, run the pre-commit hooks; never use `--no-verify`.
- Maintainers: feature branches merge into a single development branch (`dev`); only `dev` is pushed and PRed to `main`. Outside contributors open the PR from a fork.
- The skill under `skills/session-modes/` stays host-agnostic: no host, harness, agent-type, model or provider names, and no runner or adapter.
- The skill name stays lowercase `session-modes` (Agent Skills naming). The project and repository are called Janus.
- One home per fact: link instead of copying.
- Reference docs stay under 200 lines (`scripts/check-doc-length.sh`).
- Secrets, credentials, personal endpoints, personal or employer names and machine-specific paths never enter the repo.
- When the flow of the skill changes, update `flow-map.md` in the same pull request.

## Required checks

These must pass before merge and before release:

```bash
python3 scripts/validate.py
python3 -m unittest discover -s tests
```

## Planning

If a locally excluded `CONTEXT.md` exists at the root, read it first; local planning files are never committed. Releases: see [CONTRIBUTING.md](CONTRIBUTING.md).
