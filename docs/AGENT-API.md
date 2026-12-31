# Townlight Boards Agent API & Discovery Guide

Townlight Boards implements the [ForkCommons Agent-Ready Standard v1.0](https://github.com/forkcommons/.github/blob/main/docs/AGENT-READY-STANDARD.md).

- **Tagged Windows release `townlight-windows-v1.13.0.3` (`1.13.0.3`):** Level 1. `install-manifest.json` describes the signed `Townlight-Windows-x64-1.13.0.3.msi`, its `SHA256SUMS-Windows-1.13.0.3.txt`, silent installation, headless bootstrap, and the `/health` probe. The Windows 1.13.0.3 MSI ships Townlight Boards 0.2.1 with Townlight Core 1.3.0.dev4.
- **Unreleased `main` (Townlight Boards 0.2.1 + Townlight Core 1.3.0.dev6):** Level 3. Adds runtime discovery endpoints (`/robots.txt`, `/llms.txt`, `/api/v1/public/openapi.json`), operator-managed public-agent policy and rate limits, scoped delegated Bearer tokens, the `POST /api/v1/agent/mcp` JSON-RPC endpoint, and the persisted agent audit log.

> **Operator control surface status on unreleased `main`:** The Level 3 operator controls are exposed as authenticated staff API routes (`/api/v1/agent/policy`, `/api/v1/agent/tokens`, `DELETE /api/v1/agent/tokens/{id}`, `/api/v1/agent/audit`) secured by the existing Townlight Boards standalone staff key (`X-Townlight-Boards-Role: staff` plus `X-Townlight-Boards-Staff-Key: <configured secret>`, set via `TOWNLIGHT_BOARDS_STAFF_API_KEY`). A dedicated Agent Access UI panel or CLI command is pending; the API routes are the complete control surface today.

## Default Operator Policy

| Control | Default | Environment Variable | Invalid/Typo Behavior |
| :--- | :--- | :--- | :--- |
| Public live-agent read access (`ai-input`) | **ON** (`true`) | `TOWNLIGHT_BOARDS_PUBLIC_AGENTS_ENABLED` | Fails closed to `false` (warning logged) |
| AI model training crawlers (`ai-train`) | **OFF** (`false`) | `TOWNLIGHT_BOARDS_AI_TRAINING_ALLOWED` | Fails closed to `false` (warning logged) |
| Delegated operator agents (Bearer + MCP) | **OFF** (`false`) | `TOWNLIGHT_BOARDS_DELEGATED_AGENTS_ENABLED` | Fails closed to `false` (warning logged) |
| Public/MCP rate limit (per client IP or token/min) | `60` (`1..=600`) | `TOWNLIGHT_BOARDS_AGENT_RATE_LIMIT_PER_MINUTE` | Falls back to `60` (warning logged) |
| Agent Access sidecar path | Platform default (see below) | `TOWNLIGHT_BOARDS_AGENT_ACCESS_PATH` | Overrides profile/testing defaults |

The sidecar path resolves in this order: `TOWNLIGHT_BOARDS_AGENT_ACCESS_PATH`, `TOWNLIGHT_PROFILE_ROOT/agent-access/townlight-boards.json`, a per-process temporary file when `TOWNLIGHT_BOARDS_TESTING=1`, `%LOCALAPPDATA%\CivicSuite\agent-access\townlight-boards.json` on Windows, and `~/.local/state/townlight/agent-access/townlight-boards.json` on Linux/macOS. The directory that holds the sidecar must be writable by the service account; if the sidecar file cannot be created, the application fails to start. A corrupt sidecar is quarantined (`*.corrupt.<timestamp>`) and fails closed (`public_agents_enabled=false`, `delegated_agents_enabled=false`, `ai_training_allowed=false`).

## Runtime Discovery Endpoints (unreleased `main`)

| Method & Path | Purpose |
| :--- | :--- |
| `GET /health` | JSON liveness probe (`{"status":"ok","service":"townlight_boards","version":"0.2.1","townlight_core_version":"1.3.0.dev6"}`); always available |
| `GET /robots.txt` | Crawler rules with `Content-Signal` matching active policy and `Allow` before `Disallow`; always available |
| `GET /llms.txt` | Plain-Markdown overview, public routes, operator controls, and human-only gates (`403 public_agents_disabled` when off) |
| `GET /api/v1/public/openapi.json` | Filtered OpenAPI 3.1 schema containing only public GET routes, with security schemes and requirements stripped (`403` when off) |

## Public Read-Only Routes (enforced by public-agent policy and rate limit)

| Method & Path | Purpose |
| :--- | :--- |
| `GET /health` | Dependency/version health JSON (exempt from the public rate limit and OFF switch) |
| `GET /` | Runtime status JSON |
| `GET /townlight_boards` | Resident-facing board administration support HTML |

All standalone staff API routes under `/api/v1/townlight_boards/*` (`POST /api/v1/townlight_boards/registry`, `GET /api/v1/townlight_boards/registry/{board_id}`, `POST /api/v1/townlight_boards/terms`, `POST /api/v1/townlight_boards/vacancies`, `POST /api/v1/townlight_boards/attendance`, `GET /api/v1/townlight_boards/attendance/{attendance_id}`, `POST /api/v1/townlight_boards/export`) require the standalone staff key (`X-Townlight-Boards-Role: staff` plus `X-Townlight-Boards-Staff-Key`) and are excluded from the public OpenAPI schema, `/llms.txt`, `/robots.txt` allow rules, public-agent OFF switch, and public rate limit. They are blocked for delegated agent Bearer tokens by the human-only gate.

All public reads and discovery share one per-client sliding-window rate limit (`TOWNLIGHT_BOARDS_AGENT_RATE_LIMIT_PER_MINUTE`, default `60` per minute) across `/llms.txt`, `/api/v1/public/openapi.json`, `/`, and `/townlight_boards`. Exceeding it returns HTTP `429 Too Many Requests` with a `Retry-After` header and `{"error":{"code":"public_rate_limited",...}}`. `/health` and `/robots.txt` are exempt from the public rate limit.

Turning public agent access off (`public_agents_enabled=false`) returns HTTP `403` with `{"error":{"code":"public_agents_disabled",...}}` on `/`, `/townlight_boards`, `/llms.txt`, and `/api/v1/public/openapi.json`. Because `/` and `/townlight_boards` are shared public routes, this also blocks human visitors on those routes until public access is turned back on; `/health`, `/robots.txt`, and staff API routes remain available.

## Level 3 Delegated Agent Access (Operator-Controlled, Default Off)

1. An authenticated human staff operator enables delegated access with `PUT /api/v1/agent/policy` (`{"delegated_agents_enabled": true}`).
2. The operator mints a scoped token with `POST /api/v1/agent/tokens` (`{"name": "..." , "scopes": ["read"]}`, optional `ttl_seconds`). The plaintext `tl_agent_<id>.<secret>` token is returned once; only its SHA-256 hash is persisted.
3. The agent calls `POST /api/v1/agent/mcp` with `Authorization: Bearer tl_agent_...` using JSON-RPC 2.0 (`initialize`, `notifications/initialized`, `ping`, `tools/list`, `tools/call`).

Available MCP tools (all require the `read` scope):

| Tool | Description |
| :--- | :--- |
| `boards_health` | Return Townlight Boards health status and version. |

Every authenticated MCP call is recorded in the bounded persisted audit log (`GET /api/v1/agent/audit`) with `token_id`, `token_name`, `method`, `path_or_tool`, `outcome`, and `status_code`. `ping` calls update in-memory counters only and never evict tool-read audit entries. Revoking a token with `DELETE /api/v1/agent/tokens/{id}` immediately rejects further calls with `401 agent_token_revoked`.

## Human-Only Gates

The following routes are blocked for delegated `tl_agent_...` Bearer tokens with `403` (`This operation requires a human operator session.`), even when delegated access is enabled:

- Board registry, term, vacancy, attendance, and records-export staff API routes (`/api/v1/townlight_boards/*`)
- Agent Access policy, token, and audit administration (`/api/v1/agent/policy`, `/api/v1/agent/tokens`, `/api/v1/agent/audit`)
- API docs (`/openapi.json`, `/docs`, `/redoc`); agent tokens blocked

Discovery/health paths (`/health`, `/robots.txt`, `/llms.txt`, `/api/v1/public/openapi.json`), public routes (`/`, `/townlight_boards`), and the MCP endpoint `/api/v1/agent/mcp` remain reachable with an agent Bearer token.

## Verifying Locally

```bash
python <forkcommons-.github>/tools/forkcommons-agent-check/agent_check.py verify-manifest install-manifest.json
python <forkcommons-.github>/tools/forkcommons-agent-check/agent_check.py verify-live http://127.0.0.1:8000 --require-level 2 --public-openapi-path /api/v1/public/openapi.json
```
