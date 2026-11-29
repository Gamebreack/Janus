# Changelog

All notable changes to this project are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html); see CONTRIBUTING.md (Releasing).

## [Unreleased]

## [0.1.0] - 2026-11-29

First release.

### Added
- **The `session-modes` skill:** decides whether a session is interactive or autonomous, when to ask the operator versus keep working through an operator queue (kept short by removing resolved entries), and how to present design or scope choices (three options, or build two and compare).
- **Validator content check `sections`:** the skill's four sections stay in order, and the operator-queue entry template keeps its fields.
- **Repository tooling:** standard-library validator (frontmatter, links and the content check) with tests, pre-commit and push hooks (secret scan, `.env` and home-path guards, doc line limits), and a SHA-pinned CI workflow.
- **Docs:** README with a diagram and a sample, `flow-map.md`, CONTRIBUTING, SECURITY, the MIT LICENSE, and issue and pull request templates.

[Unreleased]: https://github.com/Gamebreack/Janus/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/Gamebreack/Janus/releases/tag/v0.1.0
