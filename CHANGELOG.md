# Changelog

All notable changes to this project are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html); see CONTRIBUTING.md (Releasing).

## [Unreleased]

### Added
- Repository scaffold.
- The `session-modes` skill: session mode (interactive or autonomous), ask versus continue with an operator queue, and how to present choices.
- Validator content check `sections`: the four sections stay in order and the operator-queue entry keeps its fields, with tests that prove it fails.

### Changed
- README links to the skill instead of copying its rules.
- The skill says to remove resolved operator-queue entries, so the queue stays short.
- The `sections` check reads the queue fields from the fenced entry template only.
- `flow-map.md` stamp points at the commit that contains the skill.
