<a id="townlight_boards"></a>

# Townlight Boards

Townlight Boards is the Townlight module for board and commission roster support, term tracking, vacancy tracking, attendance review, and notice/records export checklists. [A Fork Commons project](https://forkcommons.org/townlight.html#shipping-now).

## Windows 1.13.0.3 current release

Townlight for Windows 1.13.0.3 is the current signed public beta. See the [release notes](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3) and [acceptance record](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.3/ACCEPTANCE-Windows-1.13.0.3.md).

Townlight for Windows 1.13.0.3 is a feature update. It adds the Request pile and draft answers to Townlight Records on Windows: a clerk can bring in public records requests from email files, lists, or a read-only mailbox, count due dates under the Colorado and Massachusetts records laws, and draft, approve, and send answers one request at a time. It adds released-before copies, a requester's private page for requests sent from the town website, and optional local-AI help to find repeat requests (off until an administrator turns it on). Townlight Safety 0.1.1 is included as an unpublished `inspections-preview` candidate: it stores approved public information, training records, and aggregate statistics, excludes criminal-justice information, and is not police records. The city website gets fixes for Parks, 311, email preferences, meeting captions, and public records requests. Security fixes stop the Resident/Public walk-up screen from showing other people's records requests and clear staff data when switching to Resident/Public. Townlight Core is 1.3.0.dev4, Townlight Records 1.8.3, Townlight Meetings 1.0.9, and Townlight Code 1.0.11. No module version changed from 1.13.0.2.

This module is released as part of the Townlight Windows suite. For the current release, see [Townlight Windows 1.13.0.3](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3).

For an existing city, make and verify a backup, close Townlight, run the signed Windows 1.13.0.3 MSI, then reopen Townlight under the same Windows account and existing profile. Townlight for Windows 1.13.0.3 was tested on the exact signed installer: a fresh installation and an upgrade from 1.13.0.2 passed in strict mode, and uninstall kept every city data file unchanged. These tests use synthetic data and a test portal, not real city data.

## Earlier releases

### Windows 1.9.1.1 historical Station recorder release

Windows 1.9.1.1 improved the clerk workflows for Records, Meetings, and Code, added Open Hall icons, and fixed the ten-second Station preview.

[Release and downloads](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.9.1.1) · [Acceptance and limits](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.9.1.1/ACCEPTANCE-Windows-1.9.1.1.md).

## Earlier release: shared meeting imports · Windows 1.8.1.1

Windows 1.8.1.1 added shared meeting imports for 31 source families, with 34 supported source/format pairs. Installed Windows Sandbox checks exercised preview, save and durable readback using public captures and fixtures, plus the documented Townlight handoffs. These checks do not establish automatic discovery on every live portal or a complete retest of every module.

[All 31 sources, formats and handoffs](https://townlight.github.io/manuals/meeting-imports.html) · [Installed acceptance](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.8.1.1/ACCEPTANCE-Windows-1.8.1.1.md).

Windows 1.9.1.1 contained Station 0.4.4, Records 1.8.0.dev4, Townlight Runtime 0.3.3 and Meetings 1.0.6. The release acceptance summary identifies the verified workflows and the builds that produced the evidence.


## In the Windows suite

Maintain board rosters, vacancies, terms, and attendance linked to existing Meetings records. Install the [signed Townlight Windows beta 1.13.0.3](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3) and choose the profile labeled Townlight Inspections candidate (it installs all 23 modules). See the [staff operating guide](https://townlight.github.io/manuals/windows-staff-workflows.html#boards). The package examples below describe the standalone development interface.

Current state: **v0.2.1 board administration foundation plus roster persistence release**. This repo ships a FastAPI package, health/root endpoints, documentation gates, deterministic sample board registry, term review plans, vacancy checklists, attendance summaries, optional database-backed board roster and attendance review records, notice/records export checklist, and accessible public sample UI at `/townlight_boards`, aligned to `townlight-core==1.3.0.dev6`. It does **not** ship live agenda systems, appointment decisions, legal advice, live LLM calls, official notice publication, meeting system write-back, or board system-of-record integrations.

<a id="what-townlight_boards-does"></a>

## What Townlight Boards Does

- Create sample board and commission registry stubs.
- Build term-end reminder plans.
- Assemble vacancy checklists for staff review.
- Summarize attendance without removing or replacing members.
- Persist board roster and attendance review records when `TOWNLIGHT_BOARDS_ROSTER_DB_URL` is configured.
- Produce notice and records export checklists.
- Demonstrate a public board-support UI at `/townlight_boards`.

<a id="what-townlight_boards-does-not-do"></a>

## What Townlight Boards Does Not Do

- It does not appoint, remove, or replace members.
- It does not publish official notices.
- It does not provide legal advice.
- It does not call live LLMs in v0.2.1.
- It does not replace a board system of record.

## API Surface

- `GET /` returns the shipped/planned boundary.
- `GET /health` returns package and Townlight Core versions.
- `GET /townlight_boards` returns the accessible public sample UI.
- `POST /api/v1/townlight_boards/registry` returns a sample board registry stub.
- `GET /api/v1/townlight_boards/registry/{board_id}` retrieves a persisted board roster record when `TOWNLIGHT_BOARDS_ROSTER_DB_URL` is configured.
- `POST /api/v1/townlight_boards/terms` returns term-end reminders.
- `POST /api/v1/townlight_boards/vacancies` returns a vacancy checklist.
- `POST /api/v1/townlight_boards/attendance` returns attendance review flags and an `attendance_id` when persistence is configured.
- `GET /api/v1/townlight_boards/attendance/{attendance_id}` retrieves a persisted attendance review when `TOWNLIGHT_BOARDS_ROSTER_DB_URL` is configured.
- `POST /api/v1/townlight_boards/export` returns a notice and records export checklist.

## Optional Persistence

Set `TOWNLIGHT_BOARDS_ROSTER_DB_URL` to enable local SQLAlchemy-backed board roster and attendance review records:

```bash
export TOWNLIGHT_BOARDS_ROSTER_DB_URL="sqlite+pysqlite:///./townlight_boards.db"
```

Without that variable, Townlight Boards remains deterministic and stateless. Retrieval endpoints return actionable `503` responses that name the required configuration.

## Local Development

```bash
python -m pip install -e ".[dev]"
python -m pytest -q
bash scripts/verify-release.sh
```

## Agent-Ready Standard v1.0

Townlight Boards implements the [ForkCommons Agent-Ready Standard v1.0](https://github.com/forkcommons/.github/blob/main/docs/AGENT-READY-STANDARD.md). The tagged Windows release `townlight-windows-v1.13.0.3` is Level 1 (`install-manifest.json`); unreleased `main` adds Level 3 discovery and operator controls (`docs/AGENT-API.md`).

- Discovery: `GET /robots.txt`, `GET /llms.txt`, `GET /api/v1/public/openapi.json`.
- Public routes: `GET /`, `GET /health`, `GET /townlight_boards`.
- Operator controls (human staff key session only; API-only on unreleased `main`, dedicated UI/CLI pending): `/api/v1/agent/policy`, `/api/v1/agent/tokens`, `DELETE /api/v1/agent/tokens/{id}`, `/api/v1/agent/audit`.
- Delegated agent MCP endpoint: `POST /api/v1/agent/mcp` (default off; scoped `Authorization: Bearer tl_agent_...` tokens; tool `boards_health`).
- Human-only gates: standalone staff API routes `/api/v1/townlight_boards/*`, Agent Access policy/token/audit controls, and API docs (`/openapi.json`, `/docs`, `/redoc`) are blocked for delegated agent Bearer tokens.
- Turning public agent access off also blocks the shared public routes `/` and `/townlight_boards` for human visitors until it is turned back on; `/health` and `/robots.txt` remain available, and staff API routes keep working. Public rate limiting uses one shared per-client bucket across discovery and the public routes (default 60 requests/minute, `TOWNLIGHT_BOARDS_AGENT_RATE_LIMIT_PER_MINUTE`).

The standalone staff API key (`TOWNLIGHT_BOARDS_STAFF_API_KEY`, `X-Townlight-Boards-Role: staff`, `X-Townlight-Boards-Staff-Key`) is also the human operator session for Agent Access controls. See [docs/AGENT-API.md](docs/AGENT-API.md) and [install-manifest.json](install-manifest.json).

## License

Code: Apache-2.0. See [LICENSE](LICENSE).
Documentation is CC BY 4.0.

## Standalone staff API authentication

The standalone `/api/v1/townlight_boards/` endpoints require `X-Townlight-Boards-Role: staff` and `X-Townlight-Boards-Staff-Key: <configured secret>`. Set `TOWNLIGHT_BOARDS_STAFF_API_KEY` in the service environment; never place the secret in URLs or public examples. Missing configuration returns 503; missing, invalid or non-staff credentials return 403. Health and the deterministic sample page remain public. This reuses Core's staff-key contract and is not individual staff-account administration.

The installed Windows suite uses its existing named staff sessions and role checks, rather than this standalone API.
