# Changelog

## [Unreleased]

### Added

- ForkCommons Agent-Ready Standard v1.0 rollout: runtime discovery endpoints (`/robots.txt`, `/llms.txt`, `/api/v1/public/openapi.json`), operator-managed public-agent policy and shared rate limit, scoped delegated Bearer tokens, `POST /api/v1/agent/mcp` JSON-RPC endpoint with `boards_health` tool, persisted audit log, human-only gate for staff/write/control routes, `install-manifest.json`, `docs/AGENT-API.md`, `docs/llms.txt`, and `tests/test_agent_ready.py`.
- Updated pinned Townlight Core to `1.3.0.dev6` and CI workflows to the matching Core commit.
- Updated README, user manual, landing page, and documentation gates for Agent-Ready parity.
- Pinned GitHub Actions workflow references to commit SHAs and added trailing-newline (`%0A`) and root-path regression coverage for public policy, rate limiting, and MCP routing.

## 0.2.1 - Windows maintenance

License note: versions already released keep the license they shipped with (AGPL-3.0-only); new versions are Apache-2.0 for code and CC BY 4.0 for documents.

Include current staff authorization and package metadata corrections in the Windows maintenance composition.

## 0.2.0

- Renamed the distribution to `townlight-boards` and the import package to `townlight_boards`.
- Aligned with the Townlight Core version used by the Windows suite.


All notable changes to CivicBoards will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [0.1.1] - 2026-04-28

### Added

- Optional SQLAlchemy-backed board roster and attendance review records via `CIVICBOARDS_ROSTER_DB_URL`.
- Board roster and attendance review retrieval endpoints for persisted records.

### Changed

- Aligned CivicBoards to `civiccore==0.3.0`.
- Updated current-facing docs, release gate, CI wheel install, health/version tests, and browser QA evidence for the v0.1.1 compatibility release.

## [0.1.0] - 2026-04-27

### Added

- FastAPI package/runtime foundation pinned to `civiccore==0.2.0`.
- board registry helper using deterministic sample data.
- term tracking helper with staff-verification boundary.
- vacancy tracking helper with review-required boundary.
- attendance review helper.
- Public-records export checklist for board records.
- Accessible public sample UI at `/civicboards` with browser QA coverage.
- Release gate: tests, docs, placeholder import guard, Ruff, and build artifact checks.

### Not Shipped

- live agenda systems, official appointment decision decisions, legal advice, live LLM calls, meeting system write-back, and board system-of-record integrations.
