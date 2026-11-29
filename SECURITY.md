# Security policy

## At a glance

| Question | Answer |
|---|---|
| Which versions get fixes? | the latest minor release only (see below) |
| Where do I report? | privately, via [Security → Report a vulnerability](https://github.com/Gamebreack/Janus/security/advisories/new); never in a public issue |
| When will I hear back? | an acknowledgement within 7 days |
| How is it fixed? | a patch release, credited in the changelog unless you ask otherwise |

## Supported versions

| Version | Supported |
|---|---|
| 0.1.x | yes |

## How to report

1. Open a private report on [Gamebreack/Janus](https://github.com/Gamebreack/Janus/security/advisories/new): **Security → Report a vulnerability**.
2. Include the skill version, the host you ran it in, the inputs that trigger the problem (with secrets and private paths redacted), and what happened.
3. Wait for the acknowledgement, due within 7 days. The fix ships as a patch release.

> Do not describe a security problem in a public issue or pull request.

## What counts

Janus (the `session-modes` skill) is instructions, not code. It runs only through the agent and harness that load it, so a security issue is wording that leads a compliant agent to an unsafe action.

| Counts: report privately | Does not count: use the normal channel |
|---|---|
| Guidance that makes the agent print secrets or private paths | An ordinary bug with no security effect: use the [bug issue](.github/ISSUE_TEMPLATE/bug.md) |
| Guidance that makes the agent act beyond its approved scope | A suggestion: use the [idea issue](.github/ISSUE_TEMPLATE/idea.md) |
| Guidance that makes the agent skip an approval step | A host, harness or model behaving badly: see [Out of scope](#out-of-scope) |
| Guidance that makes the agent claim a result without evidence | |

`scripts/validate.py` runs `git ls-files` read-only in the repository and reads Markdown; it executes no content from the skill.

## Out of scope

Vulnerabilities in a host, harness or model. Report those to the relevant vendor.
