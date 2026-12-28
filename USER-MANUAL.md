<a id="townlight_boards-user-manual"></a>

# Townlight Boards User Manual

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


## For Non-Technical Users

Townlight Boards helps city staff keep board and commission rosters, member terms, vacancy workflows, attendance review notes, meeting records, public notice context, and export manifests organized. It can create a sample board registry stub, build term reminders, assemble vacancy checklists, summarize attendance review, and assemble a notice/records export checklist.

## In the Windows suite

Maintain board rosters, vacancies, terms, and attendance linked to existing Meetings records. Install the [signed Townlight Windows beta 1.13.0.3](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3) and choose the profile labeled Townlight Inspections candidate (it installs all 23 modules). See the [staff operating guide](https://townlight.github.io/manuals/windows-staff-workflows.html#boards). The package examples below describe the standalone development interface.

Current state: `0.2.1` board administration foundation plus roster persistence release. Townlight Boards can optionally save board roster and attendance review records when IT configures `TOWNLIGHT_BOARDS_ROSTER_DB_URL`. Townlight Boards does not appoint members, remove members, publish official notices, provide legal advice, call live LLMs, write back to meeting systems, or update a board system of record. Staff own every decision.

## For IT and Technical Staff

Townlight Boards is a FastAPI Python package pinned to `townlight-core==1.3.0.dev4`. The current runtime exposes:

- `GET /`
- `GET /health`
- `GET /townlight_boards`
- `POST /api/v1/townlight_boards/registry`
- `GET /api/v1/townlight_boards/registry/{board_id}`
- `POST /api/v1/townlight_boards/terms`
- `POST /api/v1/townlight_boards/vacancies`
- `POST /api/v1/townlight_boards/attendance`
- `GET /api/v1/townlight_boards/attendance/{attendance_id}`
- `POST /api/v1/townlight_boards/export`

Run:

```bash
python -m pip install -e ".[dev]"
python -m pytest -q
bash scripts/verify-release.sh
```

Set `TOWNLIGHT_BOARDS_ROSTER_DB_URL` to enable local SQLAlchemy-backed board roster and attendance review records. If the variable is not set, Townlight Boards keeps deterministic stateless behavior and retrieval endpoints return actionable configuration guidance.

## Architecture

```mermaid
flowchart LR
  Staff["Clerk / board liaison / commission staff"] --> BoardsApp["Townlight Boards"]
  BoardsApp --> Core["Townlight Core 1.3.0.dev4"]
  BoardsApp -. planned handoff .-> Meetings["Townlight Meetings 1.0.9"]
  BoardsApp --> Export["Notice and records export checklist"]
```

Townlight Boards depends on Townlight Core. Townlight Core does not depend on Townlight Boards. Townlight Boards v0.2.1 uses deterministic sample board and commission data plus optional local roster persistence; live agenda systems, appointment decisions, legal advice, official notice publication, meeting system write-back, and production board-system integrations are future work.

## Upgrading standalone PostgreSQL data

Stop the old service and back up its PostgreSQL database. In the same database,
verify that the old schema exists and the new schema does not. Ask the database
owner to rename the existing application schema to the new name in one
transaction, then start the upgraded service and check that existing records
are present. The operation keeps the tables and data in the same database.
SQLite files require no schema rename.


## Standalone staff API authentication

The standalone `/api/v1/townlight_boards/` endpoints require `X-Townlight-Boards-Role: staff` and `X-Townlight-Boards-Staff-Key: <configured secret>`. Set `TOWNLIGHT_BOARDS_STAFF_API_KEY` in the service environment; never place the secret in URLs or public examples. Missing configuration returns 503; missing, invalid or non-staff credentials return 403. Health and the deterministic sample page remain public. This reuses Core's staff-key contract and is not individual staff-account administration.

The installed Windows suite uses its existing named staff sessions and role checks, rather than this standalone API.
