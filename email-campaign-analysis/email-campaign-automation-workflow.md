# Email Campaign Automation — Full Workflow Specification (Production Blueprint)

**Version:** 2026-12-01 · **Audience:** Automation operators / engineering · **Companions:** `email-campaigns-2026-usa-market-and-targeting.md` (strategy + fixed targets), `listmonk-vs-mautic-vs-billionmail-deepdive.md` (install), `self-hosted-email-campaign-platforms-report.md`

> **Execution authority:** this spec configures automation; it does **not** grant sending authority. Live sends require: (1) ESP credentials owned by the business, (2) consent-verified subscriber list, (3) internal seed pilot ≥72h clean, (4) owner sign-off. No bulk/cold sends in this automation system — ever. (Cold outbound is a separate, human-gated motion; see `/EMAIL-POLICY.md` for the precedence rule.)

---

## 1. End-to-end pipeline (single source of truth)

```
                        ┌─────────────────────────── CAPTURE ───────────────────────────┐
 [Site forms] [Trials] ─┤ API/webhook POST /v1/subscribers {email, consent, source}     │
 [Imports (CSV)] ──────▶│ → validate → double opt-in (DOI) → confirmed list             │
                        └───────────────┬──────────────────────────────────────────────┘
                                        ▼
                        ┌─────────────────────────── DECIDE ────────────────────────────┐
                        │ Segmenter (L1–L5) ──▶ Journey orchestrator (Mautic canvas /    │
                        │ listmonk scheduled API campaigns / BillionMail tag flows)      │
                        │  • J1 welcome · J2 onboarding · J3 nurture · J4 conversion     │
                        │  • J5 re-engagement · J6 advocacy                              │
                        └───────────────┬──────────────────────────────────────────────┘
                                        ▼
                        ┌─────────────────────────── SEND ──────────────────────────────┐
                        │ Amazon SES (or Postal on own IP) — DKIM/DMARC-aligned domain  │
                        └───────────────┬──────────────────────────────────────────────┘
                                        ▼
                        ┌─────────────────────────── LISTEN ────────────────────────────┐
                        │ SES SNS topics: Bounce · Complaint · Delivery · Open/Click    │
                        │   → webhook endpoint → idempotency store → actions:            │
                        │     bounce(hard) → suppress · complaint → suppress+flag        │
                        │     delivery/open/click → metrics DB (PostHog/Matomo)          │
                        └───────────────┬──────────────────────────────────────────────┘
                                        ▼
                        ┌─────────────────────────── IMPROVE ───────────────────────────┐
                        │ Weekly scorecard (15-min): delivered, bounce, complaint, CTR,  │
                        │ CTOR, unsub, growth, automation-revenue share — per §3.1       │
                        │ Auto-freeze rule: complaint >0.3% anywhere → halt batch        │
                        └────────────────────────────────────────────────────────────────┘
```

**Invariants:** suppression is checked *at send time* (not enrollment time); every consent event (grant/withdraw) is timestamped and immutable; all journeys idempotently resumable; every email carries one-click `List-Unsubscribe-Post`.

---

## 2. Event & webhook contract (copy into your stack)

**Outbound — journey step execution (example, listmonk via cron/GitHub Actions):**
```http
POST https://<listmonk>/api/campaigns
Authorization: token <api-token>
{
  "name": "2026-12_j4_pricing_v3",
  "subject": "Still deciding? Here's the 3-year math",
  "from_email": "alex@news.example.com",
  "lists": [12 /* segment: pricing_view_72h */],
  "template_id": 34, "status": "scheduled",
  "send_at": "2026-12-03T13:30:00Z"
}
```
**Outbound — transactional fire (J2/J4 via app backend):** `POST /api/tx { subscriber_email, template_id, data: {first_name, plan} }`.

**Inbound — SES SNS → your suppressor (reference payload handling):**
```json
{"Type":"Notification","TopicArn":"arn:aws:sns:us-east-1:123:ses-complaints",
 "Message":"{\"notificationType\":\"Complaint\",\"complaint\":{\"complainedRecipients\":[{\"emailAddress\":\"a@b.com\"}]}}"}
```
```
operator suppress <<'EOF'
{"email":"a@b.com","reason":"complaint","source":"ses-sns","ts":"2026-12-01T15:00:00Z"}
EOF
# → write to suppression store → sync to listmonk/Mautic/BillionMail within 5 min (cron */5)
```
**Idempotency:** store SNS `MessageId`; drop duplicates; retry webhook 3× with backoff; DLQ to ops Slack/email after 3 failures.

---

## 3. Suppression & consent sync (spec)

- **Single suppression table** (even if tools keep local copies): `email, reason(unsub|bounce|complaint|manual), source, ts`.
- **Sync directions:** SES→suppressor (5 min), suppressor→tools (daily full + on-write delta), tools→suppressor (nightly reconciliation report; diff >0.1% pages ops).
- **DOI enforcement:** no address enters a marketing segment without `confirmed_at` set. Imports without consent proof land in a quarantine list, never in sends.
- **Unsubscribe UX:** one-click, no login, sub-1s confirmation page; honors within minutes (target) — statutory max 10 business days (CAN-SPAM).

---

## 4. Journey definitions (J1–J6) — execution-ready

| ID | Trigger | Steps (delay) | Exit success | Exit fail |
|---|---|---|---|---|
| J1 Welcome | DOI confirmed | D0 magnet+promise → D1 quick win → D3 story → D7 tour CTA → D14 preference ask | clicks ≥2 | silent 30d → J5 |
| J2 Onboarding | trial start / signup | D0 activation path → D3 "stuck?" nudge → D7 use-case → D10 countdown → D14 offer | activation event | churn risk score >0.7 → sales |
| J3 Nurture | weekly slot | value 60 / product 30 / ask 10; two TZ waves; L3 filter | CTR ≥2% | unsub → suppression |
| J4 Conversion | pricing view +72h / cart abandon +1h | +1h reminder → +24h social proof → +72h offer; D2C: dynamic cart | purchase | no action 7d → J3 |
| J5 Re-engage | last open >45d | D45 recap → D60 survey → D75 offer → D90 sunset | click | no click → suppress 180d |
| J6 Advocacy | NPS≥9 / 90d retained / 3rd order | review ask → referral kit → case study offer | referral fired | — |

**Mautic canvas mapping:** segments L3+ = campaign sources; actions `Send Email`, decisions `Clicks link?` branch to J4; points threshold ≥75 → notify sales (webhook).
**listmonk mapping:** J1/J3/J5 = scheduled campaigns on auto-refreshed filter lists (`opened_within` filters); J2/J4/J6 emit via your app with `/api/tx`.

---

## 5. Monitoring, alerts, auto-freeze

| Signal | Source | Warn | Freeze (auto) | Auto-response |
|---|---|---|---|---|
| Hard bounce | SES / Postal | >1.5% | **>2%** | pause batch; purge 180d-dead; page ops |
| Complaints | SES | >0.08% | **>0.3%** | freeze all non-transactional; RCA in 24h |
| Delivered | SES | <98% | <97% | check DNS/quota/reputation; halt sends |
| Unsub per send | listmonk/Mautic | >0.4% | **>0.8%** | cut cadence 50%; segment review |
| DOI confirm rate | forms | <45% | — | subject/copy A/B; check mail-tester |
| Journey drop-off | BI | step pass <70% | — | swap content; split traffic |
| Suppression sync lag | reconciler | >30 min | — | scale cron; alert channel |

Alerts route: email + Slack `#mktg-ops`. Freeze override requires owner written approval.

---

## 6. Operator runbooks (summary — full versions live in deep-dive doc)

- **Bounce spike** → freeze, purge, re-warm at 50% volume.
- **Gmail spam folder** → engaged-only sends (≤1k/day), DMARC quarantine→reject, content diet (text:image ≥60/40, strip link shorteners), 2–4 weeks.
- **Mautic stuck journey** → `bin/console mautic:campaigns:trigger -vvv`, check cron log, `rm -rf var/cache/*`, confirm `messenger:consume email` supervised.
- **listmonk migration mismatch** → `./listmonk --upgrade` (idempotent); restore Postgres snapshot if corrupt.
- **Port 25 blocked (own MTA)** → relay via SES; open ticket with host; re-test `telnet <mx> 25`.

---

## 7. Welcome Series v1 — full copy (English, brand-neutral — adapt `{{ }}`)

**M0 — DOI (transactional, not marketing):** Subject `Confirm your subscription to {{brand}}` · Preheader `One tap — 2 seconds.` · Body: 2 sentences + single **Confirm** button + "If you didn't sign up, ignore this email." · TTL 48h.

**W1 — Day 0 · Deliver the magnet:** Subject `{{first_name}}, your {{magnet}} is inside` · Preheader `Plus the 3 US benchmarks that matter.` · Body: 1 line welcome → direct link to {{magnet}} → "What you'll get from us: one useful email per week. No fluff." → sign-off from a named human. CTA: open {{magnet}}.

**W2 — Day 1 · Quick win:** Subject `The 5-minute {{quick_win_topic}} play` · Preheader `Steal this. It works.` · Body: numbered 3-step micro-play → result in <5 minutes → "Hit reply and tell me how it went" (replies boost reputation + surface intent). CTA: do the 5-minute play.

**W3 — Day 3 · Story / proof:** Subject `How {{similar_us_company}} fixed {{problem}}` · Preheader `Numbers included.` · Body: 120-word mini case (US context, one hard number, one lesson) → link to full teardown. CTA: read the teardown.

**W4 — Day 7 · Product bridge:** Subject `See {{product}} in 6 minutes, not 60` · Preheader `Recorded walkthrough — no form wall.` · Body: what the walkthrough shows (timestamps), one objection pre-empted, one outcome stat. CTA: watch walkthrough.

**W5 — Day 14 · Preference + soft offer:** Subject `Want more or less of this?` · Preheader `Set your preferences in one tap.` · Body: frequency options (weekly / monthly / pause 30d) + one relevant offer (pilot, audit, trial) → unsubscribe reassurance line: "Leaving is easy too — one click, no guilt-trip." CTA: preferences / offer.

**QA checklist per email:** CAS footer w/ address · working one-click unsub · plain-text part · dark-mode render check · link + UTM test · spam-score ≥9 (mail-tester) · seed inbox placement in Gmail/Outlook/Apple/Yahoo.

---

## 8. Cadence & RACI

| Recurring | Cadence | R | A | C | I |
|---|---|---|---|---|---|
| Scorecard review (§3.1) | Weekly Mon | Ops | Owner | Marketing | Sales |
| Template/deploy window | Tue | Ops | Owner | Design | — |
| Data hygiene + reconciliation | Fri | Ops | Owner | — | — |
| Deliverability deep-dive | Monthly | Ops | Owner | Vendor rep | Board |
| Journey audit | Bi-weekly | Ops | Owner | Product | Sales |
| Compliance re-check (footer/DOI/DSR) | Quarterly | Legal ops | Owner | Counsel | All |

---

## 9. 14-day implementation checklist

Day 1–2: SES domain + auth; bounce/complaint SNS → webhook; suppressor schema live. Day 3: list import (quarantine → DOI); reconcile vs previous unsubs. Day 4: templates W1–W5 rendered + seed-tested. Day 5: J1 live to ≤500 engaged US contacts; 72h watch. Day 6–7: metrics wire-up (UTMs, PostHog); baseline scorecard. Day 8: J3 newsletter v1. Day 9–10: J4 triggers if cart/pricing events exist. Day 11: J5 sunset sweep. Day 12: full review; complaint/bounce audit. Day 13: fix list; doc update. Day 14: owner go/no-go for full-list automation + FY27 budget ask.

---

## 10. Security & data minimization

- Store only: email, consent (ts/source/IP/DOI token), lifecycle stage, engagement aggregates. No payment data, no raw message bodies beyond retention needs.
- Secrets: SES keys in manager (not git); rotate quarterly; API tokens least-privilege.
- Access: named operator accounts; MFA; audit log of sends/exports; offboarding revokes ≤24h.
- DPA with SES (covers US/EU residency options); EU/UK recipients → GDPR lawful-basis memo; CA → CPRA notice at collection.

*This blueprint automates judgment, not consent. The moment metrics degrade below §5 thresholds, the system freezes itself by design — humans decide resumption.*
