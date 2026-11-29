# Changelog

All notable changes to this project are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html); see [CONTRIBUTING.md](CONTRIBUTING.md) (Releasing).

## [Unreleased]

## [0.2.0] - 2026-11-29

### Changed
- **Breaking:** the skill is renamed from `session-modes` to `janus` to match the repository (folder `skills/janus/`, invoked as `/janus`). Reinstall or relink it under the new name.

## [0.1.0] - 2026-11-29

First release.

### Added
- **The `session-modes` skill:** decides whether a session is interactive or autonomous, and when to ask the operator versus keep working. Autonomous sessions log open items in a short operator queue (resolved entries are removed). Design or scope choices come as three options, or as two builds compared.
- **Validator content check `sections`:** keeps the skill's four sections in order and the operator-queue entry fields intact.
- **Repository tooling:** standard-library validator (frontmatter, links, content check) with tests; pre-commit and push hooks (secret scan, `.env` and home-path guards, doc line limits); a SHA-pinned CI workflow.
- **Docs:** README with a diagram and a sample entry, `flow-map.md`, CONTRIBUTING and SECURITY, the MIT LICENSE, and issue and pull request templates.

[Unreleased]: https://github.com/Gamebreack/Janus/compare/v0.2.0...HEAD
[0.2.0]: https://github.com/Gamebreack/Janus/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/Gamebreack/Janus/releases/tag/v0.1.0
