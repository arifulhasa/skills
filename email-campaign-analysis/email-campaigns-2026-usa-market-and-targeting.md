# Email Campaigns 2026 — USA Market Intelligence & US Targeting Strategy

**Prepared:** 2026-12-01 (UTC) · **Audience:** Automation / Marketing team · **Sources:** cited inline + Part VI · **Companion files (repo):** `self-hosted-email-campaign-platforms-report.md`, `listmonk-vs-mautic-vs-billionmail-deepdive.md`, `self-hosted-email-campaign-dashboard.html`

> **Read this first — what "run automatically" means here.** This document fixes the strategy, goals and automation blueprints. **No campaign has been or will be sent by the analyst.** Live sending requires your ESP credentials, a consent-verified list, and the go-live gate in Part IV. Pilots must start on internal/seed addresses. Nothing in this document authorizes bulk or cold email. (Cold outbound is governed separately by `/EMAIL-POLICY.md`.)

---

## Executive Summary — the 2026 USA picture in six numbers

| # | Signal (2026) | Source |
|---|---|---|
| 1 | US email volume **9.7B messages/day**; email used by **92% of US internet users** (~246M people; 25–44 cohort = 95.2%) | demandsage / Statista / Yaguara |
| 2 | Email marketing market **USD 13.72B (2026) → USD 22.93B (2031), CAGR 10.82%**; email marketing software ~**USD 1.9–2.2B** growing ~10–12% | Mordor Intelligence / Fortune Business Insights / Research & Markets |
| 3 | North America = **33.9%** of email marketing software revenue (~USD 0.64B of 1.91B); B2B = **53.5%** of the 2026 market; SMEs = **57.9%** of buyers | Fortune BI / Mordor |
| 4 | ROI **USD 36–42 per USD 1** (retail/ecomm USD 45; top decile USD 70+; optimized US programs ~USD 76) vs paid search ~USD 2, social ~USD 2.8, display ~USD 1.35 | Litmus / DMA / Omnisend / Digital Applied |
| 5 | **Automation = 2% of sends but 37–41% of email revenue**; automated flows see 42–52% open / 4.5–6.5% CTR vs blasts 25–35% / 1.5–2.5% | Omnisend / saasscored |
| 6 | **87% of marketers** run AI in recurring email workflows (2026, Q1); AI personalization ≈ **+41% revenue**, AI subject lines ≈ **+26% opens** | Stripo research / Vig / Demandsage |

**The operative conclusion:** in the USA, email is not a "nice channel" — it is the highest-ROI owned channel, and 2026 economics reward **automation + segmentation + AI personalization on consented lists**, not bigger blast volume. The winning play for a US-focused program in Dec 2026 is: fix deliverability → segment → automate six lifecycle journeys → measure on CTR/conversions (not MPP-inflated opens) → iterate weekly.

---

## Part I — USA Market Research 2026

### 1.1 Market size, growth and forecast

| Scope | 2026 size | 2030/2031/2035 view | CAGR | Source |
|---|---|---|---|---|
| Email marketing (services+software, global) | USD 13.72B | USD 22.93B by 2031 | 10.82% | Mordor Intelligence |
| Email marketing software (global) | USD 1.91B | USD 4.27B by 2034 | 10.6% | Fortune Business Insights |
| Email marketing software (global, alt est.) | USD 2.19B (Feb 2026 pub.) | USD 3.47B by 2030 | 12.2% | Research and Markets |
| Email market (broader, all verticals) | USD 14.0B | USD 37.3B by 2035 | 11.4% | Market Research Future |
| **North America email marketing software** | **USD 0.64B (33.9% share, #1 region)** | expanding double-digit | ~11% | Fortune Business Insights |
| **USA email marketing software** | **~USD 0.387B** | — | — | Fortune Business Insights |

**Growth drivers 2026→2031:** (i) SMEs adopting no-code automation at 11.03% CAGR (outpacing enterprises); (ii) cloud/API-first deployment at 11.08% CAGR; (iii) AI personalization lifting per-send value; (iv) e-commerce scaling email as a fixed share of GMV; (v) deliverability/authentication compliance hardening post Gmail/Yahoo 2024 sender rules; (vi) marketing budgets flat at **7.8% of revenue** (≈18% below 2022) → scrutiny favors provable email ROI.

### 1.2 Competitive landscape — who sells to US buyers

| Tier | Vendor (owner) | Position |
|---|---|---|
| SaaS leaders | Klaviyo, Intuit (Mailchimp), HubSpot, ActiveCampaign, Salesforce Marketing Cloud, Constant Contact | Klaviyo = B2C/ecomm default; HubSpot/ActiveCampaign = B2B/journey default; Salesforce = enterprise; Intuit Mailchimp = SMB breadth |
| Challengers | Brevo, Omnisend, GetResponse, Campaign Monitor | Value + bundled SMS; strong US midmarket |
| **Self-hosted / open-source** | **listmonk, Mautic, BillionMail, Postal (engine), phpList** | <1% of revenue, ~hundreds of thousands of installs; wins on cost (≈90% cheaper at 50k subs vs Mailchimp), data ownership, white-label |

Strategic takeaway for a US program: you can **rent SaaS** (~USD 0.02–0.05/subscriber/mo at scale) or **own the stack** (listmonk/Mautic/BillionMail + SES ≈ **USD 10–120/mo** at 50k subs). At US labor rates, owning wins past ~25–50k subscribers — and keeps consent data in your control (CPRA-friendly).

### 1.3 US usage fundamentals (who you can reach, where, when)

- Email penetration in USA: **91.8–92%** of internet users; ~**246M** adult email users. Cohort penetration: 15–24 = 93.4% · **25–44 = 95.2%** · 45–64 = 91.1% · gender ≈ 91.1% M / 92.5% F. [Yaguara/Statista]
- Provider split (US): **Gmail ~43–45%**, Yahoo ~42M users, Outlook ~34M — **design and seed-test primarily for Gmail** (mobile-first rendering, Promotions tab, Postmaster reputation). [Yaguara; WPDevShed]
- **~55–62% of opens happen on mobile**; US professionals check email 15+ times/day (ZeroBounce); 78% check before work → **send into the morning peak** (7:30–10:00 recipient local time).
- Daily US flow: **9.7B messages/day** — inbox competition is absolute; relevance and consent are the only moats.

### 1.4 2026 benchmarks — USA-relevant table (all industries unless noted)

| Metric (2026) | All-industry avg | Top 10% | Red line | Source |
|---|---|---|---|---|
| Open rate (non-MPP methodology) | **20.7–25%** | 44% | trend <15% | Brevo; misar.blog |
| Open rate (MPP-inclusive) | **33.9–44%** | 59.9% | — (not decision-grade) | Brevo; saasscored |
| Click-through rate | **2.0–2.6%** | 5%+ | <1% = creative/offer failure | saasscored; WebFX (2.44%); misar.blog |
| Click-to-open (CTOR) | **10–15%** (GetResponse 11.95%, CM 10.5%) | — | <8% | 20minutemarketing |
| Unsubscribe rate | **0.2–0.5%** (Brevo MA 0.46%; US small-biz panel 0.1–0.22%) | 0.05% | **>0.5% warn / >0.8% act** | Brevo; 20minutemarketing |
| Bounce rate | ~2–2.5% hard+soft; hard <2% | — | >2% = stop & purge | WebFX; Brevo |
| Spam complaints | — | — | **>0.1% warn / >0.3% emergency** | Google/Yahoo rules |
| Delivered rate | **>98%** | — | — | Google/Yahoo bulk-sender |

**By US-relevant vertical (Brevo 2026; open / CTR / unsub):** Government 34.2% / 3.5% / 0.20 · Nonprofit 27.0% / 3.1% / 0.30 · Insurance 25.5% / 2.4% / 0.35 · Financial services 21.3% / 1.9% / 0.34 · Professional services 22.7% / 2.2% / 0.39 · Education 22.3% / 2.4% / 0.37 · Media 21.3% / 3.0% / 0.31 · Healthcare 19.5% / 2.1% / 0.47 · Tech/IT-software 20.7% / 1.9% / 0.44 · Real estate 20.3% / 2.3% / 0.52 · Retail 16.7% / 2.3% / 0.48 · Ecommerce 15.5% / 2.2% / 0.46.

**B2B vs B2C (2026):** B2B open 36–39% / CTR 2.4–3.2% / unsub 0.15–0.25% · B2C open 40–44% / CTR 1.5–2.1% / unsub 0.25–0.45% (MPP-inflated opens; CTR is the honest discriminator).

### 1.5 The automation economics — why "run automatically" is the right instinct

- **Automated flows: 42–52% open, 4.5–6.5% CTR** vs one-off blasts 25–35% / 1.5–2.5%. [saasscored]
- **~2% of sends generate 37–41% of email revenue** (Omnisend/Vig); average automated email ≈ **$1.94 revenue/recipient**, top flows ≈ **$7.79**.
- **Segmentation: +14.31% opens, +100.95% CTR, up to +760% revenue** vs non-segmented. [Campaign Monitor / CodeCrew 2026]
- **AI personalization: ≈+41% revenue**; AI subject lines ≈ **+26% opens**; 87% of marketers use AI in recurring email workflows (Q1 2026). [Stripo; Axis; StackedReview]
- Implication for fixed goals (Part III): **shift ≥30% of program revenue into automated journeys within 2 quarters** — this is the single largest lever in the US market.

### 1.6 2026 trend radar (US)

1. **Open rate is dead for decisions** — Apple MPP; optimize CTR/CTOR/conversions. 2. **Zero/first-party data** replaces 3p cookies; preference centers are standard. 3. **Deliverability is a product** — Gmail/Yahoo auth + one-click unsub (RFC 8058) are table stakes; Postmaster Tools mandatory. 4. **AI drafts, humans approve** — brand safety + spam-folder risk means human-in-loop for anything promotional. 5. **Accessibility** — ADA-conscious design (alt text, contrast, semantic HTML) reduces legal exposure and lifts inboxing. 6. **Email + SMS + push orchestration** — 2026 winners run journey logic across channels (Mautic/Dittofeed-class), not email-only. 7. **Privacy litigation** — CCPA/CPRA enforcement and US state-by-state privacy acts make consent records non-optional.

### 1.7 US regulatory guardrails (summary — not legal advice)

| Regime | Core requirement | Practical rule |
|---|---|---|
| **CAN-SPAM Act (FTC)** | Accurate From/Reply-To; non-deceptive subject; **physical postal address**; **honor opt-out ≤ 10 business days** (aim instant); identify as ad if commercial | Every campaign: footer address + working one-click unsubscribe; suppress before next send |
| **Gmail/Yahoo bulk-sender rules (2024–2026)** | SPF+DKIM+DMARC aligned; one-click List-Unsubscribe-Post; complaint rate <0.3% (aim <0.1%); valid forward/reverse DNS | Auth all sending domains; monitor Postmaster weekly |
| **CCPA/CPRA (California) + state privacy laws** (VA, CO, CT, UT…) | Right to know/delete/opt-out of sale/share; consent contracts for processors | Keep consent timestamp/source; honor DSR requests ≤45 days |
| **TCPA** | Applies to SMS/calls, **not email** — but the same quiet-hour/consent discipline is best practice | Separate consent flows for SMS |

Penalties for CAN-SPAM violations run **five figures per violating email** (inflation-adjusted annually; >USD 50,000 per email in recent FTC cycles). Enforcement is complaint-driven: your complaint rate is your legal-risk meter.

### 1.8 Regional & timing map (continental US)

| Block | Time zone alignment | Notes |
|---|---|---|
| **Eastern** (NY, FL, GA, MA, PA) | ET — largest single send block (~45% of US economy) | 7:30–10:00 ET window; Tue–Thu strongest |
| **Central** (TX, IL, OH, MI) | CT | 7:30–10:00 CT; strong B2B engagement; Houston/Dallas ecomm outsized |
| **Mountain** (AZ/no-DST, CO) | MT | smaller; often grouped into PT sends for simplicity |
| **Pacific** (CA, WA, OR, NV) | PT | 30–60 min after ET wave; CA = privacy strictest (CPRA) — consent hygiene first |

Practical rule: **two-wave sends** (ET+CT, then MT+PT) or send at 10:00 ET and let PT morning readers catch it. Never blast all four at 6:00 UTC — you'll hit PT at 11pm.

---

## Part II — US Targeting Strategy

### 2.1 ICP and sizing model (template + worked example)

Define **TAM → SAM → SOM** explicitly before any send:

- **TAM**: US businesses/consumers matching category × reachable via email. Example (B2B SaaS for e-commerce ops): ~1.2M US Shopify/DTC stores ≈ TAM.
- **SAM**: those with a workable email capture point (content, trial, demo) ≈ 300k.
- **SOM (12m)**: capturable with current content+budget ≈ 8,000 subscribers (2.7% of SAM).
- **Value check**: SOM × avg flow revenue × margin ≥ program cost. If not, shrink ICP or shift vertical — not volume.

### 2.2 Segmentation architecture (build in this order)

| Layer | Segments | Tooling | Impact |
|---|---|---|---|
| **L1 Consent & health** | US double-opt-in only; bounce <2%; complaint <0.1%; no purchased data | listmonk lists / Mautic DNC / Postal suppressions | Deliverability floor |
| **L2 Lifecycle** | Visitor→Lead→Trial/MQL→Active→At-risk→Churned→Win-back | Mautic stages / Dittofeed journeys / tags | Message relevance |
| **L3 Engagement** | Hot (≤30d) · Warm (≤90d) · Cold (≤365d) · Dormant | listmonk filters / segments | Send prioritization |
| **L4 Firmographic/behavioral (B2B)** | Industry · headcount · stack · role (founder/growth/RevOps) · intent (pricing-view, docs-binge) | Mautic scoring + custom fields | +100% CTR class lift |
| **L5 RFM (B2C/ecomm)** | Champions · Loyal · At-risk · Can't-lose-them · Hibernating | RFM scoring / mautic points / Parcelvoy events | Revenue concentration |

### 2.3 Persona × message matrix (US B2B example)

| Persona | Trigger | Hook (subject angle) | Primary CTA | Success metric |
|---|---|---|---|---|
| DTC founder (Shopify, <US$5M) | Abandoned cart / pricing view | "The 3 flows that pay for Klaviyo-class email in 90 days" | 15-min flow audit | Reply rate, demo |
| Growth marketer (Series A–C) | Downloaded benchmark report | "2026 US email benchmarks: where your CTR sits" | Benchmark comparison | CTOR → trial |
| RevOps / systems lead | API docs visit ≥2× | "Self-host your lifecycle email (listmonk + SES) in one afternoon" | Technical webinar | Activation |
| Ecomm ops (multi-store) | Viewed migration checklist | "Move off per-subscriber pricing: per-email economics" | Migration consult | SQO |

**Copy rules:** ≤50-char subjects, one job per email, specific numbers ("CTR 2.1% → 3.4%"), no caps-spam tokens, preheader = second subject, From = named human at brand domain.

### 2.4 Send-time & cadence (USA)

- **B2B**: Tue–Thu 07:30–10:00 recipient-local; 1–2 sends/wk max.
- **B2C/ecomm**: Tue/Thu + Sunday evening (17:00–20:00); 2–4 sends/wk scaled to engagement; never >1/day cold.
- **Triggered (journey) sends**: fire immediately on event — timing optimum by definition.
- Use **two time-zone waves**; suppress hot segments from receiving batch during active journey enrolment (Mautic: campaign priority; listmonk: exclude active-journey lists).

### 2.5 Offer/content ladder

**TOFU** (benchmark reports, US-specific teardowns, calculators) → capture + DOI. **MOFU** (use-case webinars, template kits, teardown of their stack) → MQL. **BOFU** (ROI model, pilot migration audit, 14-day concierge onboarding) → SQL/demo. **Post-sale** (onboarding, QBRs, advocacy/referral) — referral asks placed at milestone moments lift LTV ~15–25%.

---

## Part III — Fixed 2026 Targets (OKR set) — "fixed and run"

> Framing note: today is 2026-12-01. Targets below **lock FY2026 benchmark levels** and bind the **Dec 2026 → Q1 2027 execution sprint**. One scorecard, updated weekly; no moving goalposts mid-quarter.

### 3.1 North star & fixed scorecard

**North star:** *Attributed email revenue per 1,000 active subscribers per month* — target **≥ USD 250 (B2B: ≥ USD 400)** by end of Q1 2027, from a realistic baseline (measure in week 1–2 of the sprint; if below USD 80, fix foundations before scaling sends).

| KPI (fixed target) | Floor (red) | Target (green) | Stretch (top-decile) |
|---|---|---|---|
| Delivered rate | <97% | **>98%** | >99% |
| Hard bounce | >2% | **<1.5%** | <0.5% |
| Spam complaints | >0.3% stop | **<0.1%** | <0.05% |
| Open rate (trend only) | <15% | **≥22%** (B2C ≥25%) | ≥30% |
| CTR | <1.5% | **≥2.6%** | ≥4% |
| CTOR | <8% | **≥12%** | ≥15% |
| Unsubscribe | >0.5% | **<0.3%** | <0.15% |
| List growth rate | <1%/mo | **≥3%/mo** | ≥5%/mo |
| Automated share of email revenue | <15% | **≥30%** | ≥40% |
| Email-attributed pipeline (B2B) | — | **≥35% of pipeline** | ≥50% |
| ROI per USD 1 (blended) | <$10 | **≥$36** | ≥$45 |
| Time-to-first-automation (from list live) | >30d | **≤14 days** | ≤7 days |

### 3.2 Quarter-by-quarter OKRs (Dec 2026 → Mar 2027)

**Q1 (Dec 2026) — Foundations.** O1: Deliverability: SPF/DKIM/DMARC pass ≥99%, Postmaster reputation "Medium+". O2: Import & cleanse; suppress legacy unsubs; DOI verified end-to-end. O3: Welcome + onboarding journeys live; seed tests ≥9/10 mail-tester. → *Exit gate: 1 pilot batch to internal seeds with zero spam-folder landings.*

**Q2 (Jan 2027) — Automation core.** O1: 4 of 6 journeys live (welcome, onboarding, re-engagement, cart/browse). O2: CTR ≥2.6% on engaged cohort; complaints <0.1% sustained 4 weeks. O3: UTM→BI attribution dashboard shipped. → *Exit gate: ≥$50 attributed revenue per 1k subs in automation.*

**Q3 (Feb 2027) — Segment & scale.** O1: L4/L5 segmentation shipped; RFM scoring in production. O2: Automated share of email revenue ≥25%; list +6% in 60 days from referral loop. O3: 2 multivariate-tested subject frames banked for reuse. → *Exit gate: CTOR ≥12% on segmented sends.*

**Q4 (Mar 2027) — Prove ROI.** O1: Blended ROI ≥$36:$1 audited across all sends. O2: Automated share ≥30%; unsub <0.3%. O3: FY2027 program plan + budget approved. → *Exit gate: board-ready ROI report.*

### 3.3 Guardrails (non-negotiable)

1. Never upload a list without explicit retention/consent documentation. 2. One-click unsubscribe honored <24h (target instant). 3. Suppression sync verified after **every** import (spot-check 10). 4. No resend to non-openers in the same week (send-depth rule). 5. Legal footer: physical address + clear unsubscribe + privacy link on **every** email. 6. Any complaint >0.3% → automatic program freeze until root cause is written up.

---

## Part IV — Automation Run Plan ("fixed and run")

> **Execution authority:** only the business owner(s) and designated operator may flip campaigns live. The analyst supplies configuration, copy, and runbooks — **not consent, not credentials, not sends.** Pilots start with internal seed lists; external sends only after the §3.2 exit gates are met.

### 4.1 The six journeys to automate (US-tuned)

**J1 Welcome (US: DOI confirmation → day 0/1/3/7/14).** DOI confirm email (transactional rail). Day 0: magnet + brand promise. Day 1: quick win (flagship use-case). Day 3: social proof (US customer story). Day 7: product tour CTA. Day 14: preference-center ask + soft offer. *Exit: engaged → J2/J3; silent → J5.*

**J2 Onboarding / activation.** Day 0 activation path per persona; Day 3 "did you complete X?" nudge; Day 7 use-case deep-dive; Day 10 trial-countdown (if trial); Day 14 conversion offer. *KPIs: activation rate, time-to-first-value, trial→paid.*

**J3 Newsletter / nurture (weekly).** 60/30/10 value/product/ask; two time-zone waves; segments L3+; RSS→send optional (listmonk/TinyLetter-class or Mautic RSS feeds).

**J4 Conversion triggers.** Pricing-page view +48–72h → comparison email → case study → offer; cart abandonment +1h/+24h/+72h (ecomm: dynamic content with cart contents; Mautic: focus items / Dittofeed: cart events); high-intent docs pattern → "talk to a human" plain-text email (outperforms templates for B2B).

**J5 Re-engagement / win-back.** 45d lapse → best-content recap; 90d → survey ("what would bring you back?"); 180d → final offer → **sunset** (suppression). US compliance note: sunset is your CPRA erasure-adjacent hygiene — keep the suppression log.

**J6 Advocacy.** Post-milestone (NPS ≥9, 90-day retention, repeat purchase) → review/referral/case-study ask; referral incentive email with unique tracking param.

### 4.2 Tool wiring checklists (self-hosted stack)

**listmonk + Amazon SES (or Postal) — recommended minimum viable stack**
- [ ] SES: verify domain; DKIM (Easy DKIM 2048) + mail-from subdomain; request production access; SNS bounce/complaint topic → webhook → listmonk bounce handler.
- [ ] listmonk: lists = L1/L3 segments; attributes for consent; campaigns via API from CI (templates in git); suppression = dedicated `suppressed` list excluded from all sends; bounce webhook tested with `ses-simulator` addresses.
- [ ] Journeys: listmonk has no native journey engine → compose J1/J3/J5 via scheduled API campaigns + segments; for J2/J4/J6 use an event hook (your app → `POST /api/tx`) or pair with Mautic.

**Mautic — recommended full-journey stack**
- [ ] Cron every minute: `mautic:segments:update`, `mautic:campaigns:rebuild`, `mautic:campaigns:trigger`; `mautic:email:fetch`; supervised `messenger:consume email` for volume.
- [ ] SES transport; queue mode; DOI form on landing page; tracking JS installed; campaign canvas for J1/J2/J4/J5; points = L5 intent; DNC for unsubs.

**BillionMail — all-in-one budget stack**
- [ ] `bash install.sh`; `bm default` creds rotated; `bm show-record` → paste SPF/DKIM/DMARC; SSL; warm-up calendar §4.4 of the deep-dive doc; tag-based journeys (basic); RoundCube for reply handling; weekly volume ramp caps.

### 4.3 Weekly autonomous ops runbook (Monday, 15 minutes)

1. **Deliverability tile** — delivered%, hard bounce, complaint (SES dashboard + Postmaster). Any red → freeze non-journey sends. 2. **Engagement tile** — CTR/CTOR by segment; kill/replenish underperforming templates. 3. **Journey tile** — completion rates, drop-offs per step; fix branch with <5% pass rate. 4. **List health tile** — adds vs sunsets; growth %; DOI confirmation rate (>50% healthy). 5. **Revenue tile** — attributed revenue per 1k subs; automation share trend. 6. 10-minute log: decisions + owner + date. (Template in repo Notion/Drive if adopted.)

### 4.4 Launch calendar (Dec 2026 → Feb 2027)

| Week | Milestone | Owner |
|---|---|---|
| Dec 1–7 | SES + DNS auth; seed list; migrate/clean list; dashboards | Ops + this plan |
| Dec 8–14 | Templates (MJML) + DOI flow; internal test sends; mail-tester ≥9 | Design + Ops |
| Dec 15–21 | **Pilot:** J1 to internal+friendly cohort (≤500); watch 72h | Ops |
| Dec 28–Jan 4 | Holiday freeze (US) — no major launches | — |
| Jan 5–11 | J1 full DIY rollout to engaged cohort; J3 weekly cadence starts | Ops |
| Jan 12–25 | J4 cart/pricing triggers (if ecomm/SaaS); attribution audit | Ops + Product |
| Jan 26–Feb 8 | J5 re-engagement; sunset cold cohort; segment refresh | Ops |
| Feb 9–22 | Quarter review vs §3.1 scorecard; FY27 budget ask | Lead |

### 4.5 Copy & compliance kit (paste-ready)

- Footer: `{Brand} · {Physical address} · You're on this list because {consent source}. Unsubscribe: {one-click link} · Privacy: {url}`
- DOI subject: `Confirm your subscription: {Brand}` · preheader `One tap — takes 2 seconds.`
- Unsub confirmation page copy: confirm instantly (no login wall); optional "pause instead of leave?" (max 2 options — friction violates the spirit of CAN-SPAM).
- Complaint auto-response: none (replying to complaints is rarely effective); suppression is automatic.

### 4.6 Measurement stack

UTM: `utm_source=email&utm_medium=newsletter|journey&utm_campaign=YYYY-MM_journey-step`. Conversion pixels server-side preferred (iOS blocks client pixels). Self-hosted BI: PostHog/Matomo → weekly scorecard §3.1; monthly cohort retention of engaged cohorts.

---

## Part V — Illustrative 12-month P&L (US SMB, 50k list, B2B SaaS $99/mo product)

| Line | Monthly | Annual | Notes |
|---|---|---|---|
| Stack (listmonk+SES+VPS+PostHog) | $45–120 | ~$800–1,400 | vs Mailchimp ≈ $900–1,300/mo |
| Operator time (0.2 FTE) | $800–1,400 | — | the real cost; schedule runbook |
| Sends | ~250k/mo | 3M | 5 sends/wk engaged-weighted |
| Revenue (assuming $80/1k subs baseline → $250 target by Mar) | $4,000 → $12,500 | ~$95k | see §3.1 north star |
| **ROAS vs stack cost** | **~$40–$275 per $1** | — | even conservative math beats paid search |

Scale-up lever: every +10pts of CTOR ≈ +18–25% click revenue at flat complaints (industry math).

## Part VI — Sources (accessed 2026-12-01)

1. Mordor Intelligence — Email Marketing Market 2026–2031 (13.72B, 10.82% CAGR): https://www.mordorintelligence.com/industry-reports/email-marketing-market
2. Fortune Business Insights — Email Marketing Software Market 2026 (1.91B, NA 33.9%, USA ~0.387B, B2B 53.48%): https://www.fortunebusinessinsights.com/email-marketing-software-market-103100
3. Research and Markets — Email Marketing Software Market Report 2026 (2.19B → 3.47B, 12.2% CAGR, Feb 2026): https://www.researchandmarkets.com/reports/5989837/email-marketing-software-market-report
4. Market Research Future via SMB In Action — Email Market 14.0B 2026 → 37.3B 2035: https://www.smbinaction.com/article/919955593-email-market-forecasted-to-surpass-usd-37-3-billion-with-11-4-cagr-by-2035
5. Brevo — Email Marketing Benchmarks 2026 (open 20.73% / MPP 33.87%; unsub 0.46%; industry table): https://www.brevo.com/blog/email-marketing-benchmarks/
6. WebFX — 2026 Email Marketing Benchmarks by Industry (CTR 2.44%): https://www.webfx.com/blog/marketing/email-marketing-benchmarks/
7. saasscored — Email Marketing Benchmarks 2026 (B2B/B2C; automated 4.5–6.5% CTR): https://saasscored.com/blog/email-marketing-benchmarks-2026
8. Demandsage / Yaguara — US email volume 9.7B/day; US users ~246M (92%); cohort splits; Statista: https://www.demandsage.com/how-many-emails-are-sent-per-day/ · https://www.yaguara.co/how-many-emails-are-sent-per-day/
9. Litmus / Digital Applied / Growthcentr — ROI $36–42:1; budgets 7.8% of revenue: https://www.growthcentr.com/marketing-roi-statistics/ · https://codecrew.us/blog/email-marketing-stats-you-need-to-know-the-ultimate-list/
10. Stripo — 2026 Email Statistics (87% AI adoption, 62% mobile): https://research.stripo.email/email-marketing-statistics-2026
11. Axis Intelligence / StackedReview / Snov.io — AI personalization +41% revenue; 2% sends → 37–41% revenue: https://axis-intelligence.com/email-marketing-statistics/ · https://stackedreview.com/email-marketing-statistics/ · https://snov.io/blog/email-marketing-statistics/
12. FTC CAN-SPAM compliance guide; Google/Yahoo bulk-sender FAQs; CA CPPA (CPRA) — regulator texts, referenced as legal basis (verify current figures).

**Methodology & caveats:** figures from different vendors disagree on opens (MPP); we quote CTR/CTOR for decisions. Market sizes vary by report scope (services vs software) — flagged per row. Stars/install data for self-hosted tools as of 2026-12-01 (see companion report). This document is not legal or financial advice — have US counsel review consent flows for your specific program (esp. CA/VA/CO audiences). ROI multiples are directional, not guarantees; your list quality decides your curve.
