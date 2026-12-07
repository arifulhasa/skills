# Rank First Lab — Cold Mail / Email Campaign Setup (Strategy + SOP + Templates)
Prepared: 2026-12-02 · Owner: Ariful Hasan · Status: DRAFT SETUP — NO EMAIL HAS BEEN OR WILL BE SENT WITHOUT EXPLICIT APPROVAL
Policy basis: `/EMAIL-POLICY.md` §B — cold outbound is one-to-one, human-gated, max 50/day, never through the automation engine.
Source context: NYC Spa & Wellness outbound · 100 → 10 funnel · rank-first-lab-2026-strategy-suite.md

## 1. How this works (one line)
You give me LEADS (CSV or Sheet: business, contact, phone, website, city, niche, source, email if you have it). I verify them, class them, run the cold email sequence after your approval, and you get weekly reports. You never touch DNS, copy, or tracking — it is all set up here.

HARD RULES
- NO outbound without your explicit written approval of: final lead list + final copy + send volume + send date.
- Emails are plain text, one link max, no attachments, no images, no open-tracking pixel (reply-based tracking only).
- Anyone who replies STOP / unsubscribe / angry → suppressed immediately, never emailed again.
- Phones are re-verified before any call. Process guarantees only — we never promise rankings.
- Leak Reports and SEO audits are attached/sent only with your per-batch approval.

## 2. What you provide (lead intake format)
Minimum columns (CSV or paste into the tracker "LEAD INTAKE" tab):
business | contact_name | contact_role | phone | website | city/borough | niche | source | email (optional) | notes

Rules for leads: real businesses only, real verifiable info only. No guessed or scraped-personal data without a lawful basis. If a column is missing, we fill it during verification or drop the lead.

## 3. Lead verification SOP (per lead, in order)
1. DEDUPE — match against tracker + suppression list (phone/domain/email). Duplicate → skip.
2. PHONE — re-verify before any call; wrong number → mark Bad, drop from call queue.
3. WEBSITE CLASS — visit site (verified manually):
   A = no owned website (GBP-only or dead link) → Build opportunity ($9k avg)
   B = broken owned site (HTTP-only, blank, parked) → Build / fix
   C = decent site, leaky funnel (no booking form / no GBP link / slow / no reviews link) → Growth retainer $1.2–1.8k/mo
   D = good enough, skip → do not email cold; revisit in 90 days
4. EMAIL — if missing: find from site/GBP/social. Validate: MX record exists · SMTP handshake OK or risky/catch-all flag · role account? (info@ ok, no personal Gmail scraping).
   Statuses: Verified / Risky (catch-all) / Invalid / Missing. Invalid & Risky stay OUT of sends until re-verified.
5. CONSENT BASIS — log source (public GBP data / referral / form). Cold B2B email to generic business addresses is permitted under CAN-SPAM if truthful + opt-out; still log it.
6. CLASS → OFFER mapping (A→Build, B→Build/fix, C→Growth audit) — auto-fills pitch angle in tracker.
7. SUPPRESSION — anyone unsubscribed/complained/existing client/agency competitor → suppress.
Output per lead: Class A/B/C/D + one-line leak observation + recommended sequence. That is your "SEO Ad/Audit report" per-lead row.

## 4. Sending infrastructure setup (do this BEFORE warmup)
- Sending identity: separate subdomain e.g. mail.rankfirstlab.com or hello.rankfirstlab.com (never the root domain).
- DNS (GoDaddy/Cloudflare/wherever DNS is hosted):
  SPF: v=spf1 include:<provider> -all   (or ~all during warmup)
  DKIM: 2048-bit key from your provider (Google Workspace or listmonk+SES), selector published
  DMARC: v=DMARC1; p=none; rua=mailto:dmarc@rankfirstlab.com  → after 2–4 clean weeks: p=quarantine
- Provider: Google Workspace (simplest) or listmonk + Amazon SES (cheapest at scale, needs more setup).
- From: Ariful Hasan <hello@mail.rankfirstlab.com> · Reply-To: same · WhatsApp in signature: +880 1636-548638
- Footer (mandatory): business name + postal address + "Reply STOP to opt out" (one-click honored instantly).
- Physical mailing address is REQUIRED by CAN-SPAM — use your real one.
- Warmup ramp per mailbox (never skip): Day 1–3: 15/day · Day 4–7: 25/day · Day 8–10: 35/day · Day 11–14: 45/day · Day 15+: 50/day max.
  If you need 100/day send, use 2 mailboxes. Never jump volume.
- No attachments, no images, no URL shorteners, one link max, plain text.

## 5. The sequence (4 touches, painfully short)
Merge fields: {{first}} {{business}} {{city}} {{leak1}} (e.g. "your site forces visitors to call instead of booking")

EMAIL 1 — Day 0 (intro + free Leak Report offer)
Subject: quick question about {{business}}
Hi {{first}} — I looked at {{business}}'s online presence today. {{leak1}}.
We help NYC spas fix exactly this. I put together a free 3-point Leak Report for {{business}} — want me to send it over?
Takes you 2 minutes to read.
— Ariful · Rank First Lab · WhatsApp +880 1636-548638
Reply STOP and I won't email again.

EMAIL 2 — Day 3 (value, no pitch)
Subject: the 3 leaks I usually find
{{first}} — 3 leaks that kill bookings for spas like {{business}}:
1) No online booking on the site/GBP, 2) slow mobile load, 3) reviews with no replies.
Happy to show yours (free, 10 min). Just say yes.
— Ariful

EMAIL 3 — Day 7 (social proof, still soft)
Subject: what a full booking calendar looks like
{{first}} — one of our NYC spa clients went from zero GBP calls to steady inbound after fixing these. No contracts — if the audit shows nothing worth fixing, you owe us nothing.
Want your free Leak Report?
— Ariful

EMAIL 4 — Day 14 (breakup)
Subject: closing the loop
{{first}} — I won't keep bothering you. If timing is bad, just reply "later" and I'll check in next month. Otherwise, wish you full calendars.
— Ariful

Personalize {{leak1}} per lead before every send — generic blasts are how domains die.

## 6. Sending rules
- Max 50/day/mailbox, Tue–Thu 9–11am ET best for B2B.
- One mailbox per 15 prospects/day during warmup; scale only per ramp.
- Tracking: replies only. No pixel, no link tracking in E1 (hurts deliverability).
- Any bounce → remove address immediately. Spam complaint → suppress domain + address permanently.
- Never CC/BCC prospects. Never buy lists.

## 7. Metrics & targets (wired to the Campaign Dashboard + Targets & Goals tab)
Targets (2026): 100 verified leads → 60 Leak Reports → 24 calls → 8 pilots → 5 retainers + 2 builds = 7 floor (+3 referral = 10 clients).
Per-100 benchmarks we aim at: open ≥ 45% (plain text, good subject) · reply ≥ 8% · call booked ≥ 3–6 per 100 E1 · bounce < 2% · complaint < 0.1% · unsubscribe < 0.3%.
Funnel ratios (dashboard): audit→call ≥ 40% · call→pilot ≥ 25–35% · pilot→retainer ≥ 60% · CAC ≤ $600.
If any red line trips (bounce ≥ 2%, complaints ≥ 0.1%): STOP sending, fix list/DNS, report to you same day.

## 8. What you get every week (reports, all pre-built)
1. LEAD VERIFICATION REPORT — per batch: verified/risky/invalid counts, class split (A/B/C/D), top leaks found.
2. CAMPAIGN PERFORMANCE (Monday) — sent, opens, replies, calls booked, Leak Reports delivered, pilots, retainers, cost per acquisition, vs targets.
3. SEO / LEAK AUDIT REPORT — the client-facing report (template: "Rank First Lab — Market Leak Report (Template)" + 5 prepared Leak Reports for shortlisted Class A/B/C leads).
4. BOUNCE & COMPLAINT REPORT — deliverability health.
5. ROI ROLL-UP — cash vs $315k–$350k Year-1 target, CAC vs $600, MRR path vs milestone ladder.
All linked from the dashboard (Links & Contact tab) and updated weekly — no manual chasing.

## 9. Compliance notes (US)
- CAN-SPAM: truthful From/Subject, real physical postal address, clear opt-out honored immediately, no deceptive headers. (FTC: https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business)
- Gmail/Yahoo sender requirements (Feb 2024+): SPF+DKIM+DMARC (p=none minimum), one-click unsubscribe for 5k+/day senders, complaint rate < 0.3% (we hold < 0.1%).
- TCPA applies to CALLS/SMS/ROBOTEXTS — cold calls should be manual, scripted, and against the verified phone list only; no auto-dialers, no robocalls, no SMS without prior express consent.
- State privacy laws (NY SHIELD etc.): store lead data in your Google account only; no exporting; breach → notify immediately.
- This is informational, not legal advice — for full compliance review, consult a US attorney.

## 10. Launch checklist (go-live gate)
[ ] Lead CSV imported into tracker LEAD INTAKE tab, all rows verified
[ ] Suppression list imported
[ ] DNS: SPF pass · DKIM pass · DMARC published (check mxtoolbox / Google Admin)
[ ] Mailbox warmed per ramp OR existing aged mailbox confirmed healthy
[ ] Footer with postal address + STOP line verified by test send to yourself
[ ] Copy approved by you (E1–E4) — we personalize {{leak1}} per lead
[ ] Volume approved (max 50/day) + send date/time window
[ ] Unsubscribe/STOP handling tested (reply STOP → suppressed instantly)
[ ] Approval message received: "send batch #1" — nothing goes out before this
[ ] Weekly report cadence confirmed (Monday 10:00 ET)

## 11. Assets & links
- 2026 Strategy Suite: https://docs.google.com/document/d/1ytS099Y1u-BJ9vkVzeZgM_ffXXriGguV-d99yNB7lCc/edit
- 100→10 Runbook: https://docs.google.com/document/d/1-QOYgQkDLX3giYqXHUeTw_joT_ZDPkidrMNs_AWAOvM/edit
- Campaign Dashboard: https://docs.google.com/spreadsheets/d/1sg_8EpgQD_hgxaP3N9qLEM9QdsDa-51b9xSCsql7XcY/edit
- Cold Mail Campaign Tracker: (see tracker link in dashboard Links & Contact)
- Leak Report Template: https://docs.google.com/document/d/1mNf8ec56UGfkoe9mYZRA_kwB7O_GuNullUX9caP9sVY/edit
- Leak Reports (5 prepared, Class A/B/C shortlist): Gem & Rose · Seven Beauty Spa · Laser Focus NY · Get Well Soon Spa · Bikini Bar and Spa — DO NOT send without approval
- Contact/CTA: WhatsApp +880 1636-548638

NEXT STEP FROM YOU: drop the lead list (CSV/Sheet) here or upload to the tracker. I verify + class it + draft the batch + hold for your approval. Zero emails leave without your "send".
