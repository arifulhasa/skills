# Email Policy — single source of truth
**Status:** authoritative · supersedes contradictory phrasing in any other document
**Created:** 2026-12-06 · **Owner:** Ariful Hasan

---

## Why this file exists

The repo contained two documents that contradicted each other:

| Document | Says |
|---|---|
| `email-campaign-analysis/email-campaign-automation-workflow.md` §header | "No bulk/cold sends — **ever**." |
| `email-campaign-analysis/email-campaigns-2026-usa-market-and-targeting.md` §header | "Nothing in this document authorizes bulk or cold email." |
| `rank-first-lab-cold-mail-setup.md`, `-finance-niche-campaign.md`, `-professional-offer-letters.md` | Plans a cold outbound sequence: CSV → verify → 4 touches → weekly report. |

Both halves were written honestly, for different audiences, and neither noticed the
other. That is exactly the kind of ambiguity that gets an agency into legal trouble.
This file resolves it once.

---

## The rule

**There are two separate systems. Never conflate them.**

### A. Automation / lifecycle email — consent-based only

Newsletters, journeys J1–J6, onboarding, re-engagement, advocacy.

- **Requires** double opt-in. No confirmed consent record → no send.
- **No cold, no bulk, ever.** This is what the automation spec meant and it stands.
- Sends through the ESP (SES/Postal/listmonk) on the owned domain.
- Governed by `email-campaign-automation-workflow.md`.

### B. Cold outbound — one-to-one, human-gated, never automated

Prospecting to a business you have identified as having a specific, observable problem.

- **Permitted**, under CAN-SPAM, to a *business* address, when the message is truthful,
  identifies the sender, carries a real postal address, and honours opt-out instantly.
- **Never** through the automation engine. Never a journey. Never a broadcast.
- **Maximum 50/day per mailbox**, warmed 15→50 over 14 days.
- Every message individually written; `{{leak1}}` must be an observed, checkable fact.
- One link maximum, no attachments, no tracking pixels.
- Any reply of STOP / unsubscribe / annoyance → suppressed permanently, same day.
- Governed by `rank-first-lab-cold-mail-setup.md`.

---

## What was actually wrong

It was not that cold email was banned and then planned. It was that **the word
"bulk" was being used to mean two different things**:

- "bulk" = a broadcast to a purchased or unconsented list → **banned, correctly**
- "cold" = a small volume of individually written outreach to identifiable businesses → **permitted, gated**

A 50/day hand-written sequence is not a bulk campaign. A 5,000-address blast is.
The line is **individual authorship and consent**, not the word used to describe it.

---

## Hard prohibitions (no exceptions, no approvals can override)

1. Never email an address from a purchased, rented, scraped-for-resale, or traded list.
2. Never send through the automation engine to a non-opted-in address.
3. Never automate the cold sequence's *sending* — draft automation is fine, send authority is human.
4. Never email someone who has opted out, complained, or asked you to stop — any channel.
5. Never promise rankings, revenue, or booking volume.
6. Never omit the postal address or the opt-out line.
7. Never send from the root domain — cold outbound uses a sending subdomain.
8. Never exceed 50/day/mailbox on cold outbound, regardless of how good the list is.

---

## Precedence

If any document in this repo appears to conflict with this file, **this file wins.**
Documents that say "no cold email, ever" should be read as "no automated/bulk cold
email, ever" — that is their intended meaning and this file makes it explicit.

Amendments to this policy require a dated entry below and the owner's written approval.

| Date | Change | By |
|---|---|---|
| 2026-12-06 | Created. Resolves the automation-spec vs cold-setup contradiction. | Ariful Hasan |
