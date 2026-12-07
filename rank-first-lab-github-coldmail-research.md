# Rank First Lab — GitHub Research: Cold Mail, Client Hunting & Professional Offers (2026-12-03)
Owner: Ariful Hasan · Status: RESEARCH + RECOMMENDATION (setup only — NO tool sends anything without your explicit approval)
Method: live `gh` search of GitHub repos (real stars, fetched READMEs). No fabricated projects. Numbers as of 2026-12-03.

---

## 1. Executive summary — what the best open-source projects agree on

Every top repo for cold outbound converges on the same 7 rules. Our existing kit already does most of them — the gaps are (a) signal-based "why now" personalization, (b) a lead-quality scorecard gate, (c) a weekly inbox keep/cancel loop, (d) a warm-first motion. Section 4 maps each to our setup.

**Universal rules (from 10k+ combined stars):**
1. **ICP before list before copy before send** — orchestrated kickoff, not ad-hoc blasting.
2. **Verify before send** — MX + SMTP, invalid = never sent (we have this: tracker `Email Status` column).
3. **Personalization with a real, sourced observation** — one per email, not template-merge spam.
4. **Approval gate** — top tools stage everything for review; **nothing sends until a human signs off** (Sellbird and Franco both default this way).
5. **Deliverability as a budget** — SPF/DKIM/DMARC, spam rate <1%, warmup ramp, separate subdomain (we have this).
6. **Suppression enforced in code, not by discipline** — STOP = instant suppression (we have this: SUPPRESSION tab).
7. **Warm beats cold** — referrals/partnerships > pure cold; cold is the fallback, not the identity.

---

## 2. Top repos (verified live, sorted by stars)

| ★ | Repo | License / stack | What it is | Fit for us |
|---|---|---|---|---|
| 7,905 | `ethanplusai/sellbird` (formerly Harvey) | AGPL-3.0 · Python 3.11+ · runs inside Claude/Codex | Finds companies + decision makers, verifies emails, writes personal cold email, **stages for your approval**, sends + handles replies | **Adopt (optional)** — best-in-class automation if you want agent-run outbound. Approval-gated by default. AGPL → keep internal use; don't resell as SaaS |
| 1,000+ real campaigns in | `growthenginenowoslawski/coldoutboundskills` | Claude Code skills (not a sender) | 32 skills in 6 tracks: Kickoff orchestrator → ICP onboarding → lead-magnet brainstorm → campaign strategy → copywriting; infra (Zapmail domains, Smartlead warmup, deliverability audit "1% rule"); list building (SCULPT lookalike method, Prospeo, **Google Maps list builder**, list-expander seed→TAM); **list-quality-scorecard — grade any lead CSV on 8 dimensions before upload**; 19 **signal playbooks** (timing triggers) | **Adopt the SKILLS, not the tooling** — the playbooks & scorecard are gold for us; Maps list builder = exactly NYC local SMB motion. Needs Clay/Prospeo keys if you want the API lanes |
| 609 | `GortexAI/franco` | PyYAML · pipx · Python · runs on your Claude/ChatGPT plan | CSV bring-your-own-lists + **approved-copy mode** (sends your approved sequence word-for-word), suppression enforced in code, preview batches per owner, kill switch, Google Workspace recommended | **Adopt now-ish** — matches our approval-gated flow exactly; zero model drift because WE write the copy. Closest fit to "you only drop in leads" |
| 113 | `AbdelftahZowail/Quickly` | Open-source | Self-hosted cold email platform — free Instantly/Smartlead/Lemlist alternative | Later — only if we outgrow Workspace/listmonk; adds DNS/SMTP ops burden |
| 87 | `jemmaissroff/find_github_email` | Python | "The warmest start to a cold email" — find warm paths via GitHub relationships | Niche — useful for agency/partner outreach (finding mutual connections with chamber/accountants), not spa owners |
| 56 | `jacob-dietle/Autonomous-Sales-Inbox-and-CRM-Assistant` | TypeScript | Auto-drafts replies in YOUR playbook's voice | **Adopt (later)** — reply-triage drafts from the OL playbook once reply volume > ~10/wk |
| 45 | `shyftai/GTMOS` | MIT | GTM operating system: ICP→list→copy→send→report, connects Apollo/Instantly/Attio | Reject for now — overlaps our manual SOP; revisit if team grows |
| 25 | `The-Pocket/PocketFlow-Tutorial-Cold-Email-Personalization` | Tutorial | Opener personalization generator pattern | Steal the PATTERN (1 sourced observation → 1 line), not the repo |
| 142 | `codebasics/project-genai-cold-email-generator` | LLM demo | Cold email generator w/ Llama3.1 | Teaching material only — DO NOT batch-generate; generic = domain death |
| 25 | `andersmyrmel/cold-cli` | Agent-first CLI | Sequence engine | Duplicate of Franco's job; skip |

**Reference lists (bookmark, don't install):** `ishandutta2007/Awesome-Cold-Email-Infrastructure` · `cold-outreach-ops/awesome-cold-email-deliverability-infrastructure-2026` · `arnold222a/awesome-cold-email` — infra shopping lists + deliverability deep-dives.

**Verdict for Rank First Lab:** adopt **Franco (approved-copy mode) + Cold Outbound Skills (playbooks/scorecard) + our existing listmonk/SES plan**. Sellbird = upgrade path when you want AI-sourced prospecting at scale (with the same approval gate).

---

## 3. The research playbook — best strategies, extracted

### 3.1 Kickoff order (never skip)
`ICP → lead magnet → campaign strategy → copy → infra → list → scorecard → PREVIEW → approved send → track → iterate`
Cold Outbound Skills ships this as `/cold-email-kickoff`. Our equivalent: strategy doc → Leak Report (lead magnet) → OL playbook → DNS → tracker → **scorecard gate (missing today — see 4.2)** → preview batch → **your approval** → send.

### 3.2 Lead magnet that actually converts
Best-practice convergence: the magnet must be **about THEIR business, specific, free, and fast**. Ours = the **3-point Leak Report** (GBP/booking/speed) — perfectly aligned; keep it. Add: **$500 paid Leak Report** for Class A (filters tire-kickers, funds research).

### 3.3 Signal-based personalization (the missing piece in most cold mail)
From coldoutboundskills' 19 signal playbooks — apply 1–2 per lead, each sourced and verifiable:
- **New listing / recent rebrand / new website launch** → "saw you just launched — 3 things to fix before you pay for traffic"
- **Review velocity spike** (salon/spa getting mentioned) → "your reviews jumped this month — let's make the calls match"
- **Hiring receptionist/front-desk** → "front-desk hire = booking flow will break at scale — let's fix it first"
- **No booking widget** (the universal NYC spa leak) → our default personal line
- **Competitor-engagers** → weakest for local SMBs; skip
- **Maps ranking drop** → Leak Report with before/after GBP screenshots
One signal = one line. Two max. Never more.

### 3.4 List quality scorecard (8 dimensions — grade before ANY upload)
1. ICP fit 2. Real business (not a PO box) 3. Website class A–D 4. Email status (Verified only for batch 1) 5. Phone verified 6. Dedupe vs tracker/suppression 7. Personalization signal exists 8. Consent basis logged
**Rule: any lead scoring < 6/8 stays OUT of the batch.** (We have columns for 1–7 in the tracker; add the score in Notes.)

### 3.5 Deliverability discipline (2026 consensus)
SPF + DKIM + DMARC (p=none → quarantine after 2–4 clean weeks) · separate subdomain · warmup ramp (15→25→35→45→50/day) · **spam complaint <1%** (we hold <0.1%) · bounce <2% · one-click unsub for bulk · plain text, one link, no images · weekly **inbox lifecycle loop** (keep/cancel/promote domains — burned ≠ reused) · list-unsubscribe header.

### 3.6 Warm-first motion (the actual growth hack)
Every referral math: 1 retained referral beats ~100 cold sends. Day-60 OL-5 (15% year-1 fee or cash) + partnerships (accountants/chambers/designers recommending us) + leave-behind referral cards. **Cold gets you in the door; warm gets you the contract.**

### 3.7 Professional offer letters (from playbook + repos)
Approved-copy mode (Franco) = our OL-1..OL-6 stays verbatim; personalization via merge fields only; **approved once, reused word-for-word** — consistency IS professionalism. Sequence: OL-1 (24h post-audit) → OL-4 (day-7 file-close) → OL-5 (day-60 referral) / OL-3 (retainer) / OL-2 (build). One CTA, one link, postal address, STOP line.

---

## 4. What to change / adopt in the Rank First Lab kit (concrete)

| # | Action | Owner | Cost |
|---|---|---|---|
| 4.1 | Keep Franco-style approved-copy flow — our current SOP already matches; add a **preview batch** step: first 5 leads as a test-send to YOURSELF, then your "send batch #1" | You + me | $0 |
| 4.2 | Add **list-quality scorecard** column read at send-time: batch proceeds only if ≥90% of rows ≥6/8 | Me | $0 |
| 4.3 | Add **signal column** (S for signal) in LEAD INTAKE — every sent email carries 1 sourced line (e.g., "no online booking", "GBP 4.9★ but zero call button") | Me | $0 |
| 4.4 | Weekly **inbox lifecycle** check (Friday): bounce/complaint per mailbox; burned → rotate, never reuse | You + me | $0 |
| 4.5 | Optional install: Franco via `pipx install franco` for agent-run approved sequences once batch #1 proves out; Sellbird only if we want full auto-sourced prospecting | Later | $0 (your Claude plan) |
| 4.6 | Keep listmonk + SES plan for scale; Quickly only if Workspace limits bite | Later | $0–5/mo |
| 4.7 | **Referral/partnership push in week 2** of any campaign — chamber/accountant/designer outreach with OL-5 economics | Me | $0 |

---

## 5. Honest caveats
- Stars ≠ quality. AGPL on Sellbird = internal use only. Tools don't make compliance go away (CAN-SPAM/TCPA/NY rules still apply) — see Red Lines tab.
- No tool produces the "95%" — **the back-half system does**: show-rate ≥90–95%, day-3 visible win, day-14 results review ask, 95% onboarding SOP (Offer Letter Playbook §6).
- GitHub scrapers (GitHub emails) only for warm partner paths; never for scraping personal data at scale.
- Any automation that sends MUST keep the approval gate. No exceptions, ever.

## 6. Next step (yours)
Drop the lead CSV → I score + class + personalize (signal per row) → preview batch → **you approve → send.** If you want, I can also install/evaluate Franco on the workspace for the approved-copy run — say the word and I'll spec it first, install only after you confirm.
