<a id="townlight_boards-agent-board"></a>

# Townlight Boards Agent Board

## Source of Truth

- Upstream suite spec: `townlight/townlight/docs/CivicSuiteUnifiedSpec.md`, especially the Townlight Boards catalog entry and suite-wide non-negotiables.
- Townlight Boards supports central board registry stubs, term tracking, vacancy tracking, attendance review, and public-records-aware export checklists.
- Staff own every decision.

## Hard Boundaries

- Townlight Boards never appoints members, removes members, publishes official notices, provides legal advice, writes back to meeting systems, or updates a board system of record.
- Townlight Boards v0.2.0 must not call live LLMs or live agenda systems.
- Term tracking, vacancy tracking, attendance review, and records exports must be marked staff-review-required where applicable.
- Townlight Boards depends on Townlight Core; Townlight Core must never depend on Townlight Boards.
- Townlight Boards may reference Townlight Meetings meeting concepts only through released APIs or deterministic sample data in v0.2.0.

## Verification

Run `bash scripts/verify-release.sh` before every push or release.

- Agent-Ready Standard v1.0: run `pytest tests/test_agent_ready.py -q`, `python scripts/check-townlight-core-imports.py`, and `python <forkcommons-.github>/tools/forkcommons-agent-check/agent_check.py verify-manifest install-manifest.json`. Keep `docs/AGENT-API.md`, `docs/llms.txt`, `install-manifest.json`, README, user manual, changelog, and landing page in parity with code.

## CHECK TESTS TWICE RULE (Scott, Dec 10 2026) - every project, every agent, every time

Check every test twice before you run it, dispatch it, or build on it. Every time. No exceptions.
- Check 1: re-read the test against the code it tests. At each step: what process is running, what state exists, what happened just before (stops, restarts, in-memory vs saved state, timing, machine load).
- Check 2: confirm it another way before spending CI time, a long run, or money: a local run, a fixture test, or a written step-by-step trace.
- Only then run it. In your report, say what each check covered.
- Why: bad tests cost Scott time, usage, effort and money (Dec 10 2026: two rounds of hour-long CI exit runs failed only because of test mistakes a careful trace would have caught).
- Put this rule in every brief, handoff and prompt that you give to another agent.
