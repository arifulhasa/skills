# Workflow Runner — Reference Implementation (Simulated)

Zero-dependency Node.js implementation of `../email-campaign-automation-workflow.md`.

**It never sends real email.** All "sends" are recorded and printed. Live sending still
requires: ESP credentials owned by the business · consent-verified list · ≥72h clean seed
pilot · owner sign-off (spec "Execution authority").

## Run

```bash
node workflow.mjs demo        # end-to-end simulated pipeline
node workflow.mjs serve       # HTTP API on 0.0.0.0:8787 (PORT to override)
node workflow.mjs scorecard   # print scorecard from persisted state
node workflow.mjs reset       # wipe state
```

State: `$WORKFLOW_DATA_DIR/state.json` (default `/tmp/rfl-workflow-demo/state.json`).

## What it enforces (per spec)

- **DOI before marketing** — no address is mailed without `confirmedAt` (§3)
- **Suppression checked at send time**, not enrollment time (invariants)
- **SNS idempotency** — duplicate `MessageId` redeliveries are dropped (§2)
- **Auto-freeze** — complaint >0.3% · hard bounce >2% · unsub >0.8% · delivered <97% halts all non-transactional sends (§5)
- **Immutable consent log** — every grant/confirm/suppress event timestamped (§10)
- **J1 Welcome** steps W1–W5 enrolled on DOI confirm (§4, §7)

## HTTP API (spec §2 endpoints)

| Method & path | Purpose |
|---|---|
| `POST /v1/subscribers` | Capture lead `{email, source, consent:true}` → issues DOI token (simulated mail) |
| `GET /v1/confirm?token=` | DOI confirm → enrolls J1 |
| `POST /v1/journeys/run` | Execute due journey steps (`{advanceDays:30}`) |
| `POST /webhooks/ses-sns` | SES bounce/complaint webhook → suppress + auto-freeze evaluation |
| `POST /v1/suppress` | Operator manual suppression `{email, reason}` |
| `GET /v1/scorecard` | Weekly scorecard metrics + freeze state |
| `GET /v1/suppressions` | List suppressed addresses |
| `GET /health` | Liveness + freeze flag |

## Wiring to production

Swap the simulated store/transport for real adapters (Postgres, SES API, SNS signature
verification, listmonk/Mautic sync jobs). Keep the gates — DOI, send-time suppression,
idempotent webhooks, auto-freeze — untouched; they are the safety core of the design.
