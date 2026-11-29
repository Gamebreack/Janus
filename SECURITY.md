# Security policy

## Supported versions

| Version | Supported |
|---|---|
| 0.1.x | yes |

Only the latest minor release receives fixes.

## Reporting a vulnerability

Report privately through GitHub: **Security → Report a vulnerability** on [Gamebreack/Janus](https://github.com/Gamebreack/Janus/security/advisories/new). Do not open a public issue for a security problem.

Include the skill version, the host you ran it in, the inputs that trigger the problem (with secrets and private paths redacted), and what happened. You will get an acknowledgement within 7 days. Fixes ship as a patch release, credited in the changelog unless you ask otherwise.

## What counts

Janus is instructions, not code: it runs only through the agent and harness that load it. A security issue here is wording that leads a compliant agent to an unsafe action, for example guidance that makes it print secrets or private paths, act beyond its approved scope, skip an approval step, or claim a result without evidence.

`scripts/validate.py` runs `git ls-files` read-only in the repository and reads Markdown; it executes no content from the skill.

## Out of scope

Vulnerabilities in a host, harness or model. Report those to the relevant vendor.
