# Rank First Lab — 100 Verified Prospects → 10 Client Onboards
**US SMB outbound · December 2026 · Founder: Ariful Hasan · Companion: `rank-first-lab-sales-playbook.md`, `email-campaign-automation-workflow.md`**
**Tracker tab:** SMB Outreach & Pipeline Tracker → new tab **“Goal 100→10”** (live funnel model, quota mix, verification SOP).

> **Honesty note:** this runbook does **not** contain 100 real businesses — inventing them would poison the pipeline. It contains (a) the exact quotas and geography to *build* the list, (b) the zero-fabrication verification protocol, (c) the math to 10 onboards, (d) the runnable scorer (`workflow-runner/prospects.mjs`) that verifies and prioritizes whatever CSV you feed it. The 3 rows currently in `Prospects` are marked **SAMPLE** and must be deleted before the real list loads.

---

## 1. Goal & definitions
- **Verified prospect** = passes all 10 checks in §3 (syntax + MX + mailbox + phone + live GBP + decision-maker + not suppressed + audit grade + leak estimate + consent basis). Anything less is “sourced”, not “verified”.
- **Client onboarded** = signed Pilot ($2,500) **or** Website build ($9,000) **or** Growth retainer ($1.5–3.5k/mo). Counting active pilots is honest — a signed pilot is a client, deliverable pending.
- **Red lines:** complaint >0.3% → freeze outbound · hard bounce >2% → clean list · never promise rankings (process guarantees only) · CAN-SPAM footer (postal address + unsubscribe) in every email.

## 2. Where the 100 come from (quota mix)
| Industry | Rows | Sourcing |
|---|---|---|
| HVAC / plumbing / roofing | 25 | Google Maps page 2–3, <4.6★ or stale reviews, “near me” weak pack |
| Dental / ortho | 20 | GBP with <25 reviews, no online booking, slow site |
| Med spa / aesthetics | 10 | Instagram-active, site without click-to-call/booking |
| Home services (general) | 15 | electrician, handyman, landscaping, pest |
| Restaurants | 10 | Maps p2–3 + no reservation/order links wiring |
| Real estate | 10 | agent sites (IDX bloat, no schema, thin copy) |
| E-commerce / SaaS | 10 | technical SEO + authority gaps |

Geography: **TX 30** (Austin 15 · DFW 10 · Houston 5) · **FL 20** (Tampa 10 · Miami 5 · Orlando 5) · **AZ 15** (Phoenix 10 · Glendale 5) · **GA 10** (Atlanta) · **Other 25** (CO/NV/NC/TN). Sources: Maps p2–3 scrape (BrightLocal/GMB), LinkedIn Sales Nav free tier, referral asks after every audit, GBP Q&A mining. Budget: $0–150 (tool trials); **not** paid list-buys — they fail verification at rates >40% and risk CAN-SPAM/GDPR exposure.

## 3. Verification protocol (a prospect enters the funnel only after all 10 pass)
1. Email syntax regex → 2. Domain MX exists (runner automates: `node workflow-runner/prospects.mjs list.csv`) → 3. Mailbox exists (NeverBounce/ZeroBounce/SMTP ping; catch-alls get flagged, not trusted blindly) → 4. Phone reachable & matches GBP → 5. GBP live, categories/hours/photos audited → 6. Decision-maker named (LinkedIn/About page) → 7. Not on suppression list (check against `workflow-runner` suppression store + prior unsubs) → 8. 12-point audit grade A–F assigned → 9. Leak $/mo estimated → 10. Consent basis noted (public business info; US postal address + unsubscribe in send).
**Failing any check → status “HOLD”/“REJECT”, never “verified”.** MX-unresolvable or role-accounts go to manual review, not the send list.

## 4. Prioritization model
`score = (leak$/1000) × (1 + grade_weight{A=0,B=1,C=2,D=3,F=4}) + mappack_weight{No=2,Partial=1,Yes=0} × 5`
Bad grades with big leaks rank first — they have the most to gain and the clearest pitch. Work top-of-queue; A/B-grade rows still get audited but expect smaller deals.

## 5. The math to 10 (live in tracker tab “Goal 100→10”)
Model (playbook benchmarks): 100 verified → **60 audits** (60%) → **24 calls** (40%) → **8 pilots** (35% call→pilot) → **5 retainers** (60%) + **2 website builds** = **7 strict onboards**. The gap to 10 is closed by:

| Scenario | Retainers | Websites | Active pilots | Total | How |
|---|---|---|---|---|---|
| Conservative | 5 | 2 | 3 | 10 | floor rates + referral kicker ($250 credit per signed retainer) |
| Base | 6 | 2 | 2 | 10 | 35% call→pilot; 1–2 case studies published by day 30 |
| Stretch | 8 | 2 | 0 | 10 | referral loop fires; 2 inbound leads/wk from organic + LinkedIn teardowns |

If week-2 data shows audit→call <30%, fix the leak report/opener **before** scaling volume — not the price. If call→pilot <25%, swap the free leak #1 deliverable, not the offer.

## 6. 30-day operating plan
- **W1 (Dec 1–7):** build list → 25 verifications/day → delete SAMPLE rows → load verified CSV → run `prospects.mjs` → priority queue v1.
- **W2 (Dec 8–14):** 30-min audit ×60 → Market Leak Report per A/B/C → send leak #1 free with “want me to fix this one?” CTA.
- **W3 (Dec 15–21):** walkthroughs → close pilots → minimum 24 calls; 50 cold emails/wk steady-state; 3 LinkedIn teardowns/wk.
- **W4 (Dec 22–31):** deliver pilots → collect 2 video testimonials → convert pilots→retainers → case study v1 → referral ask to all onboarded → review funnel vs §5; fix the weakest conversion, not the goal.

## 7. Weekly scorecard (every Monday, 15 min)
Prospects verified (Δ), audits done, audit→call %, call→pilot %, pilot→retainer %, open pipeline $, leak $ flagged, complaint/bounce rates (must stay <0.1% / <2%), pilots active → **clients onboarded vs goal of 10**. Tracker Scorecard tab auto-calculates from Prospects; Goal tab holds the model.

## 8. Data hygiene & compliance
Store only business-contact data + audit artifacts; no personal mailboxes; no scraped private data; honor opt-outs within 24h (suppress immediately); annual re-verification; offboard lists after goal window or consent lapse. EU/UK/CA recipients: GDPR/UK GDPR/CASL/CPRA notice at first touch or drop them from this campaign.

*Bottom line: 100 verified → ~7 strict onboards on floor benchmarks; 10 requires the referral/case-study assist — both are scheduled in W4. The tracker formulas show the gap live; when it reads ≤0, you won.*
