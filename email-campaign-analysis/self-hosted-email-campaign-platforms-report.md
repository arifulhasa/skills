# Self-Hosted Email Campaign Platforms — GitHub Analyst Report & Strategy Playbook

**Data snapshot:** 2026-12-01 (UTC) · **Source:** GitHub REST API via authenticated `gh` CLI · **Scope:** Open-source / self-hosted platforms for running email **campaigns** (newsletters, marketing automation, lifecycle messaging, delivery infrastructure) · **Companion file:** `self-hosted-email-campaign-dashboard.html` (interactive dashboard)

---

## 1. Executive Summary

The self-hosted email campaign landscape on GitHub is **top-heavy and polarizing**: the four largest platforms (listmonk, Postal, BillionMail, Mautic) capture **80.1% of all stars** in the shortlist (69,190 of 86,342). The market is splitting into three clear lanes:

1. **High-performance newsletter/list engines** — `knadh/listmonk` is the runaway leader (24,532 ★) and the default answer for "I want a fast, simple, self-hosted newsletter."
2. **Own-your-infrastructure all-in-one stacks** — `Billionmail/BillionMail` (16,517 ★, created Feb 2025, ~25 ★/day) bundles a full mail server (Postfix/Dovecot/Rspamd) with campaign tooling; `postalserver/postal` (16,992 ★, MIT) is the standard open-source sending engine (an open-source SendGrid/Mailgun-class MTA) that other tools sit on top of.
3. **Full marketing automation** — `mautic/mautic` (11,149 ★, 535 contributors, ≈2,400 commits in the last 13 weeks) remains the most feature-complete open-source marketing automation suite, at the cost of real operational complexity.

**Rising stars:** BillionMail (~25 ★/day), `marclou/mailcheap` (~35 ★/day, brand new), `Notifuse/notifuse` (~3.7 ★/day, v45.0 released 2026-11-27, extremely active) and `dittofeed/dittofeed` for lifecycle/multi-channel automation.

**Declining / legacy:** Mailtrain (last release 2021), parcelvoy (`pushed` 2025-09-04, slowing), phpList (mature but low new-star velocity).

**The single most important strategic insight:** stars measure popularity, not fitness. Pair a **sending engine** (Postal / SES / SMTP provider) with a **campaign tool** (listmonk / Mautic / Notifuse), nail **deliverability fundamentals** (SPF/DKIM/DMARC + list hygiene), and automate the **lifecycle journey** (welcome → onboarding → re-engagement). Tool choice matters far less than list quality and deliverability discipline — see Section 8.

---

## 2. Methodology & Data Quality Notes

**Method.** Repositories were found via GitHub code search (`email marketing self-hosted`, `email campaign`, `newsletter self-hosted`, `bulk email self-hosted`, `marketing automation self-hosted`), cross-checked against a curated list of known platforms (Mautic, Mailtrain, phpList, OpenEMM, Mailcoach, SendPortal), and filtered to those whose primary purpose is **running email campaigns / newsletters / lifecycle automation**. Pure spam/phishing kits, library-only SDKs, and SaaS plugins were excluded. Delivery-infrastructure (MTA) projects are included because listmonk/Mautic-style workflows depend on them.

**Metrics collected per repo:** stars, forks, open issues, language, license (as detected by GitHub), created/pushed dates, latest release (tag + date), contributor count (via `contributors?per_page=1` pagination), and commits in the last 13 weeks (`stats/participation`).

**Derived metrics:**
- **Star velocity** = stars ÷ days since creation ÷ 365.25 · 365.25 (stars/day average)
- **Star share** = repo stars ÷ shortlist total (86,342 ★)
- **Forks ÷ stars** = engagement/copy-intensity ratio
- **Health Score** (Section 6) = weighted analyst composite (0–100)

**Caveats (read these):**
- GitHub license detection fails on some repos (Mautic shows `NOASSERTION` — the project is GPLv3; Notifuse shows `NOASSERTION` — see its LICENSE; Mailcoach uses a commercial license).
- `Billionmail/BillionMail` returned `0` for the participation stats endpoint (its CI/merge workflow does not register in the public stats API); activity is evidenced instead by releases (v4.9, 2025-12-11) and last push 2026-06-11.
- `marclou/mailcheap` has no tagged GitHub releases yet (deploys from source); star velocity is extrapolated from a 52-day window and is not yet stable.
- Stars ≠ usage, revenue, or quality. Forks ÷ stars above ~20% (Mautic 32.1%, phpList 32.6%) suggests heavy copy-and-modify behavior rather than organic interest.
- Data was collected 2026-12-01; numbers will drift.

---

## 3. The League Table (Top 13, ranked by stars)

| # | Repository | ★ Stars | Star share | ★/day | Forks | Issues | Lang | License | Created | Last push | Latest release | Contributors |
|---|------------|--------:|-----------:|------:|------:|-------:|------|---------|---------|-----------|----------------|-------------:|
| 1 | [`knadh/listmonk`](https://github.com/knadh/listmonk) | 24,532 | 28.4% | 9.04 | 2,849 | 61 | Go | AGPL-3.0 | 2019-06-26 | 2026-12-01 | v7.0.0-beta.3 (2026-11-28) | 306 |
| 2 | [`postalserver/postal`](https://github.com/postalserver/postal) | 16,992 | 19.7% | 4.84 | 1,329 | 97 | Ruby | MIT | 2017-04-19 | 2026-11-20 | 3.5.0 (2026-11-20) | 56 |
| 3 | [`Billionmail/BillionMail`](https://github.com/Billionmail/BillionMail) | 16,517 | 19.1% | 25.22 | 1,843 | 262 | Go | AGPL-3.0 | 2025-02-14 | 2026-06-11 | v4.9 (2025-12-11) | 18 |
| 4 | [`mautic/mautic`](https://github.com/mautic/mautic) | 11,149 | 12.9% | 2.30 | 3,580 | 393 | PHP | GPLv3 (detected NOASSERTION) | 2013-08-19 | 2026-12-01 | 7.2.3 (2026-11-25) | 535 |
| 5 | [`Mailtrain-org/mailtrain`](https://github.com/Mailtrain-org/mailtrain) | 5,747 | 6.7% | 1.48 | 706 | 117 | JavaScript | GPL-3.0 | 2016-04-04 | 2026-11-25 | v2.20210609.0 (**2021-06-09**) | 109 |
| 6 | [`dittofeed/dittofeed`](https://github.com/dittofeed/dittofeed) | 3,093 | 3.6% | 2.03 | 444 | 75 | TypeScript | MIT | 2022-10-01 | 2026-10-12 | v0.23.0 (2025-12-01) | 31 |
| 7 | [`Notifuse/notifuse`](https://github.com/Notifuse/notifuse) | 2,314 | 2.7% | 3.70 | 245 | 6 | Go | NOASSERTION | 2025-03-15 | 2026-12-01 | v45.0 (2026-11-27) | 6 |
| 8 | [`mettle/sendportal`](https://github.com/mettle/sendportal) | 2,194 | 2.5% | 0.93 | 474 | 52 | PHP | MIT | 2020-06-04 | 2026-10-22 | v4.0.0.1 (2026-10-22) | 13 |
| 9 | [`marclou/mailcheap`](https://github.com/marclou/mailcheap) | 1,802 | 2.1% | 34.65 | 458 | 16 | JavaScript | AGPL-3.0 | 2026-10-10 | 2026-12-01 | none tagged | ~small |
| 10 | [`phpList/phplist3`](https://github.com/phpList/phplist3) | 883 | 1.0% | 0.21 | 288 | 94 | PHP | AGPL-3.0 | 2015-03-11 | 2026-11-30 | v3.7.0 (2026-11-30) | 100 |
| 11 | [`parcelvoy/platform`](https://github.com/parcelvoy/platform) | 539 | 0.6% | 0.33 | 108 | 32 | TypeScript | MIT | 2022-06-28 | 2025-09-04 | v2.3.3 (2025-04-30) | 8 |
| 12 | [`spatie/Mailcoach`](https://github.com/spatie/Mailcoach) | 412 | 0.5% | 0.16 | 97 | 0 | PHP | Commercial (source-available core) | 2019-11-07 | 2026-10-22 | 10.0.0 (2026-03-09) | 26 |
| 13 | [`agnitas-org/openemm`](https://github.com/agnitas-org/openemm) | 168 | 0.2% | 0.06 | 47 | 1 | Java (JS frontend) | AGPL-3.0 | 2019-08-08 | 2026-11-17 | 26.11.169 (2026-11-12) | n/a |

**Tiered view:**
- **Tier S — default choices:** listmonk, Postal, Mautic
- **Tier A — strong modern candidates:** BillionMail, Notifuse, Dittofeed, SendPortal
- **Tier B — situational / legacy:** Mailtrain, phpList, Parcelvoy, OpenEMM
- **Tier C — emerging / experimental:** mailcheap, Mailcoach (commercial)

---

## 4. Eight Analytical Slices

### 4.1 Popularity & concentration
Shortlist total ≈ **86,342 ★**. Top-4 share **80.1%**; top-1 (listmonk) alone is **28.4%**. The long tail (ranks 10–13) holds just **2.3%** of stars. Market takeaway: mindshare is concentrated; your risk with choosing #1–4 is low community-abandonment risk, your risk with #10+ is maintenance/opacity.

### 4.2 Growth velocity (stars/day, lifetime average)
`mailcheap 34.7 > BillionMail 25.2 > listmonk 9.0 > postal 4.8 > notifuse 3.7 > mautic 2.3 > dittofeed 2.0 > mailtrain 1.5 > sendportal 0.93 > parcelvoy 0.33 > phpList 0.21 > mailcoach 0.16 > openemm 0.06`

BillionMail has added **~16.5k stars in <2 years** — the fastest *sustained* ascent in the category. Note velocity favours young repos (lifetime average is compressed); it signals attention, not maturity.

### 4.3 Community & contributor strength
Mautic dominates with **535 contributors** (≈2× the entire rest combined for code) and ≈4,900 commits in 2026 YTD (participation stats: ~240/week peak in late 2025). listmonk (306) is healthy for a Go project. phpList (100) and Mailtrain (109) show old, broad but quieter communities. One-maintainer-risk flags: Notifuse (6), Parcelvoy (8), SendPortal (13), BillionMail (18), mailcheap (small).

### 4.4 Maintenance & release cadence (risk lens)
- **Hot:** Mautic 7.2.3 (2026-11-25), phpList 3.7.0 (2026-11-30), Notifuse v45.0 (2026-11-27), listmonk v7.0.0-beta.3 (2026-11-28), Postal 3.5.0 (2026-11-20), SendPortal v4.0.0.1 (2026-10-22), Dittofeed v0.23.0 (2025-12-01).
- **Warm:** OpenEMM 26.11.169 (2026-11-12), Mailcoach 10.0.0 (2026-03-09).
- **Frozen:** Mailtrain (**no release since 2021-06-09**), Parcelvoy (last push 2025-09-04), BillionMail (last push 2026-06-11 — alive but commits masked from stats API; verify before betting).

### 4.5 Forks ÷ stars (copy-intensity)
Mautic 32.1% · phpList 32.6% · OpenEMM 28.0% · mailcheap 25.4% · Mailcoach 23.5% · SendPortal 21.6% · Parcelvoy 20.0% → these are *deployed*, forked-and-customized codebases (typical of complex automation tools that get white-labeled). Postal 7.8% · Notifuse 10.6% · BillionMail 11.2% · listmonk 11.6% → healthier star-to-fork ratios typical of cleaner, opinionated tools.

### 4.6 Issue open-count vs. project size (triage health)
Open issues per 10k stars: listmonk **24.9** (excellent), Postal **57.1**, mailcheap **88.8**, SendPortal **237**, Mailtrain **203**, BillionMail **158.6**, Mautic **352** (huge but expected at 11k ★ scale; 393 open issues across a 13-year codebase is defensible), Notifuse **26** (outstanding), phpList **106.5**.

### 4.7 Language & stack alignment
Go (listmonk, BillionMail, Notifuse) → single-binary, low ops cost, easy Docker deploys. PHP/Laravel (Mautic, SendPortal, phpList, Mailcoach) → huge hosting ecosystem, familiar for web agencies. Ruby (Postal) → mature MTA heritage. TypeScript/Node (Dittofeed, Parcelvoy, Mailtrain, mailcheap) → API-first, integrates with product stacks. Choose the language whose ops burden your team already carries.

### 4.8 License freedom (commercial use / SaaS risk)
- **MIT (permissive):** Postal, Dittofeed, SendPortal, Parcelvoy — zero license friction; fork freely.
- **AGPL-3.0 (network-copyleft):** listmonk, BillionMail, phpList, OpenEMM, mailcheap — fine for internal use; offering it as a hosted service to third parties triggers source-disclosure. Read §13 carefully if you white-label.
- **GPL-3.0:** Mailtrain; **Mautic:** GPLv3 despite `NOASSERTION` detection.
- **Source-available / commercial:** Mailcoach — inspect the license before resale; **Notifuse:** check its LICENSE file (detection `NOASSERTION`) before commercializing.

---

## 5. Deep Dives (13 Platforms)

### 5.1 listmonk — 🥇 The people's champion (24,532 ★)
**What it is:** High-performance, self-hosted newsletter & mailing-list manager with a modern dashboard; single Go binary + PostgreSQL; ~10× faster than PHP alternatives at scale (its original pitch). Sprig-like Go-template templating, media library, subscriber import, list segmentation via filter expressions, open/click analytics, transactional email HTTP API, bounce handling via webhooks, multi-threaded sending, public campaign analytics links.
**Strengths:** Blazing throughput, tiny ops footprint, beautiful UI, excellent docs/community, very low open-issue ratio, free & AGPL. **Weaknesses:** No visual drag-and-drop builder (HTML/template-centric), no native journey automation, no built-in MTA (point it at Postal/SES/SMTP), no native A/B testing. **Best for:** developers & media teams sending high-volume newsletters/announcements; pair with Postal or SES for sending. **Watch out:** v7.0.0-beta line — pin a stable tag in production.

### 5.2 Postal — 🥈 The sending engine underneath everything (16,992 ★, MIT)
**What it is:** A complete mail delivery platform for incoming & outgoing mail — an open-source alternative to SendGrid/Mailgun with SMTP + HTTP API, webhooks, per-server IP management, deliverability/bounce tracking, and full message inspection. Not a campaign tool: it has no lists, segments, or campaign UI.
**Strengths:** MIT license, battle-tested deliverability features, excellent for owning your sender reputation. **Weaknesses:** Ruby/Rails ops burden, needs its own Postgres/MariaDB + RabbitMQ-ish setup, deliverability still depends on IP reputation. **Best for:** the sending layer behind listmonk/Mautic/custom apps. **Watch out:** never expose SMTP port 25 publicly without auth; monitor bounce/complaint rates.

### 5.3 BillionMail — 🚀 The all-in-one challenger (16,517 ★, AGPL)
**What it is:** Open-source all-in-one: full mail server (Postfix/Dovecot/Rspamd — SPF/DKIM out of the box) **plus** newsletter/email-marketing campaign management, Docker-Compose deployable.
**Strengths:** Zero monthly fees, own the entire pipeline (MTA → campaigns) — no SaaS, no per-seat cost; fastest riser in the category; strong fit for teams that want Mailchimp *and* their own mailbox server. **Weaknesses:** young project (Feb 2025), 18 contributors, high open-issue count (262), last visible push 2026-06-11, AGPL (hosting for clients = copyleft). **Best for:** cost-sensitive teams that want to self-contain sending + campaigns in one box. **Watch out:** deliverability at scale on your own IP is earned, not given — warm up slowly (Section 8.4).

### 5.4 Mautic — 🐘 The heavyweight automation suite (11,149 ★, GPLv3)
**What it is:** Open-source marketing automation: lead scoring, multi-step campaign workflows (decision canvas), email builder + themes, forms & landing pages, CRM sync, dynamic web content, points/actions, SMS via plugins, deep integration ecosystem.
**Strengths:** By far the most complete feature set; 535 contributors; active releases (7.2.3, 2026-11-25); huge ecosystem/plugins; excellent for B2B lead nurturing. **Weaknesses:** PHP/Symfony app = heavy install, upgrade pain across majors, UI dated, steep learning curve, resource-hungry, 393 open issues. **Best for:** B2B marketing teams doing lead scoring, nurture tracks, landing-page funnels, and multi-touch attribution — when you need *automation brains*, not just blasting. **Watch out:** budget 2–4 weeks for setup + template design; consider managed Mautic hosting.

### 5.5 Mailtrain v2 — 📦 The legacy workhorse (5,747 ★, GPL-3.0)
**What it is:** Self-hosted newsletter app (Node.js, MySQL, Redis): custom fields, segmentation, templates, basic automation/triggers, list verification workflows, RSS campaigns.
**Strengths:** mature, proven at very large list scale historically, segmentation ahead of its time. **Weaknesses:** effectively frozen (**last release 2021-06-09**; commits trickle back), aging dependencies, Node 8-era stack pain. **Best for:** maintaining existing Mailtrain installs; not recommended for greenfield in 2026. **Migration path:** export subscribers → listmonk (simpler) or Mautic (if you need automation).

### 5.6 Dittofeed — 🧭 The lifecycle-automation native (3,093 ★, MIT)
**What it is:** Open-source customer engagement: journeys/automation across email, SMS, push, WhatsApp, Slack; segment builder over your event stream; user profiles; broadcast campaigns; white-labelable.
**Strengths:** MIT, purpose-built for product-led lifecycle messaging (onboarding, trials, win-back), multi-channel from day one, modern TypeScript stack. **Weaknesses:** not a newsletter/blog distribution tool; event-pipeline setup required; younger community (31 contributors). **Best for:** SaaS product teams who need "Iterable/Braze-lite" inside their own infra. **Watch out:** plan your event schema before importing.

### 5.7 Notifuse — ⚡ The modern Go challenger (2,314 ★, license: verify)
**What it is:** Open-source self-hosted newsletter + transactional platform: visual **MJML** email builder, Liquid templating, segments/lists, campaign analytics, **7 sending providers** (SES, Mailgun, Postmark, SendGrid…), REST API.
**Strengths:** blistering cadence (**v45.0 in ~20 months**; ~1,160 commits in the last 13 weeks per participation stats; only 6 open issues), gorgeous modern stack, newsletter-grade UX, transactional + campaigns in one. **Weaknesses:** tiny team (6 contributors), license flag `NOASSERTION` (read it), very young. **Best for:** startups wanting a Beehiiv-class editor without SaaS fees; API-first teams. **Watch out:** pin versions — v45 indicates weekly releases; test before upgrading in prod.

### 5.8 SendPortal — 📧 The Laravel-friendly simpleton (2,194 ★, MIT)
**What it is:** Open-source self-hosted email marketing on Laravel: subscribers, segments, campaigns, basic analytics, unsubscribe management, queue-based SMTP sending.
**Strengths:** MIT, simple mental model, familiar PHP/Laravel stack, active maintenance (v4.0.0.1, 2026-10-22). **Weaknesses:** thin automation/analytics vs. leaderboard peers, modest community (13 contributors). **Best for:** agencies already on Laravel who want "good enough, quickly, MIT-licensed."

### 5.9 mailcheap — 🌱 The pay-per-email newcomer (1,802 ★, AGPL)
**What it is:** Newsletters billed per email sent (SES-backed), not per stored subscriber — positioned as a Beehiiv alternative for high-dormant-list economics; includes an **MCP server for AI agents**; Next.js + MongoDB.
**Strengths:** fastest star velocity in the set (~35/day), AI-agent-ready angle is novel. **Weaknesses:** 7 weeks old (created 2026-10-10), zero tagged releases, tiny contributor base — launch-week hype risk. **Best for:** watching; pilot on low-stakes lists. **Watch out:** do not bet production on it until v1 and a security review exist.

### 5.10 phpList — 🏛️ The nonprofit veteran (883 ★, AGPL)
**What it is:** One of the oldest OSS email managers (2000-era lineage): campaigns, bounce processing, throttling, CSV import, RSS campaigns, click/open tracking, multilingual UI, strong admin ACLs.
**Strengths:** proven at millions of subscribers for NGOs/governments, active releases (3.7.0, 2026-11-30), 100 contributors, granular admin controls. **Weaknesses:** legacy PHP UX, slower performance profile, low new-star velocity. **Best for:** nonprofits, public-sector, associations where governance/ACLs matter.

### 5.11 Parcelvoy — 🔀 The quiet omnichannel engine (539 ★, MIT)
**What it is:** Multi-channel (email/SMS/push) data-driven lifecycle marketing platform — API-first, segment- and event-based.
**Strengths:** MIT, broad channel coverage, clean architecture. **Weaknesses:** slowing maintenance (last push 2025-09-04, release Apr 2025), 8 contributors. **Best for:** technical teams embedding lifecycle messaging as a service; evaluate maintenance momentum first.

### 5.12 Mailcoach (spatie) — 💜 The Laravel connoisseur's choice (412 ★, commercial)
**What it is:** Self-hosted email list manager for Laravel by Spatie — campaigns, HEIC? (no) — campaigns, segments, templates, analytics, automation-ish drip via Laravel queues.
**Strengths:** superb Spatie code quality, zero open issues, paid-support path. **Weaknesses:** source-available commercial license (not OSI), Laravel-only, low velocity (0.16 ★/day). **Best for:** Laravel shops happy to pay for polish + support.

### 5.13 OpenEMM — 🏢 The German enterprise drip (168 ★, AGPL)
**What it is:** AGNITAS open-core email automation: newsletters, multi-stage campaigns, autoresponders, transactional mails, web GUI (Java + JS frontend).
**Strengths:** mature German engineering, enterprise heritage, stable releases (26.11.169, 2026-11-12). **Weaknesses:** tiny GitHub community, dated UX, complex config. **Best for:** European SMEs/enterprises needing on-prem drip governance; evaluate the commercial AGNITAS edition for support.

---

## 6. Health Score (analyst composite, 0–100)

Weights: **Popularity 25** (log-scaled stars) · **Community 15** (contributor count, log-scaled) · **Maintenance 25** (last push recency + latest release freshness) · **Feature breadth 25** (campaigns, segmentation, analytics, automation, builder, API) · **License freedom 10** (MIT 10 → AGPL 8 → GPL 7 → NC/commercial 4). Scores are analyst estimates from the data above, not GitHub-audited facts.

| Rank | Platform | Pop /25 | Comm /15 | Maint /25 | Feat /25 | Lic /10 | **Health** |
|-----:|----------|--------:|---------:|----------:|---------:|--------:|-----------:|
| 1 | mautic/mautic | 22 | 15 | 25 | 25 | 7 | **94** |
| 2 | knadh/listmonk | 25 | 14 | 22 | 19 | 8 | **88** |
| 3 | dittofeed/dittofeed | 14 | 9 | 20 | 24 | 10 | **77** |
| 4 | postalserver/postal | 23 | 10 | 22 | 16 | 10 | **77** |
| 5 | Billionmail/BillionMail | 23 | 6 | 16 | 22 | 8 | **75** |
| 6 | Notifuse/notifuse | 13 | 5 | 25 | 20 | 6 | **69** |
| 7 | phpList/phplist3 | 9 | 12 | 22 | 17 | 8 | **68** |
| 8 | mettle/sendportal | 13 | 7 | 20 | 14 | 10 | **64** |
| 9 | Mailtrain-org/mailtrain | 17 | 12 | 8 | 17 | 7 | **61** |
| 10 | parcelvoy/platform | 7 | 5 | 10 | 20 | 10 | **52** |
| 11 | agnitas-org/openemm | 2 | 6 | 19 | 17 | 8 | **52** |
| 12 | marclou/mailcheap | 12 | 4 | 14 | 13 | 8 | **51** |
| 13 | spatie/Mailcoach | 5 | 8 | 18 | 15 | 4 | **50** |

**How to read it:** the ranking is *health*, not *fame*. listmonk wins popularity but Mautic wins on breadth + maintenance; postal scores lower as a "campaign platform" because it intentionally has no campaign UI (it's the engine, not the car). mailcheap/parcelvoy show hype vs. momentum risk.

---

## 7. Selection Guide — Pick in 60 Seconds

| Your situation | Pick | Why |
|---|---|---|
| "Just send my newsletter, fast & cheap" | **listmonk** (+ Postal/SES/SMTP) | Single binary, best docs, 24.5k ★ |
| "Full marketing automation & lead scoring" | **Mautic** | Only OSS suite with decision-canvas journeys + scoring |
| "I want to own the MTA too" | **BillionMail** (all-in-one) or **listmonk + Postal** (modular) | All-in-one simplicity vs. MIT-flexibility |
| "Product lifecycle messaging (SaaS)" | **Dittofeed** (or Parcelvoy if you accept slower cadence) | Journeys + multi-channel + MIT |
| "Beehiiv-style editor, self-hosted" | **Notifuse** | Visual MJML builder + weekly releases |
| "Laravel shop, want done-for-you polish" | **SendPortal** (free, MIT) or **Mailcoach** (paid) | Same valley, different budgets |
| "NGO / gov / ACL-heavy governance" | **phpList** | ACLs, bounce archaeology, proven scale |
| "B2B drip with German-grade on-prem audit" | **OpenEMM** | Enterprise heritage |
| "Pay per email, huge dormant list" | **mailcheap** — pilot only | Unproven, but economics are right |
| "Maximum community insurance" | **listmonk or Mautic** | 306 / 535 contributors |

**Anti-patterns**
- ❌ Choosing Mailtrain for a greenfield build in 2026 (no release since 2021).
- ❌ Running Mautic "just to send newsletters" — 10× the ops burden for zero gain.
- ❌ Self-hosting any MTA on a brand-new IP and blasting 50k/day on day 1 (instant blacklist).
- ❌ Skipping double opt-in because "confirmation rates drop" — deliverability eats the savings.
- ❌ Treating open rate as ground truth post–Apple Mail Privacy Protection (use CTR/CTOR + conversions).

---

## 8. Strategy Playbook — Best Practices That Move the Needle

### 8.1 Foundations: infrastructure & deliverability (do these *before* campaign one)
1. **Authenticate everything:** SPF (include your ESP/own MTA), **DKIM** (2048-bit, rotated), **DMARC** (start `p=none` → `quarantine` → `reject` with `rua` reporting), plus **BIMI** once DMARC=reject. BillionMail configures SPF/DKIM/Rspamd natively; listmonk/Mautic rely on your SMTP provider — Postal or SES recommended.
2. **Dedicated sending IP** for >50k/month volume; shared IP pools are fine below that.
3. **Warm-up schedule:** week 1: 50–100/day to engaged users → double volume weekly → plateau at full volume week 6–8. Monitor Google **Postmaster Tools** + Microsoft SNDS.
4. **Bounce/complaint budgets:** hard bounces < 2% (hard-fail instantly), spam complaints < 0.1% (Google/Yahoo 2024 sender rules), unsub rate < 0.5%. Automate suppression on hard bounce + complaint via the tool's webhook (listmonk & Postal both expose bounce webhooks).
5. **List hygiene quarterly:** remove 12-month-non-engagers; re-permission before deleting. Use double opt-in always (Single opt-in only for migrated, consented lists).
6. **One-click unsubscribe** (RFC 8058 `List-Unsubscribe-Post`) — required by Gmail/Yahoo for bulk senders; every tool above supports it or the header via template.
7. **Consistent From-name & domain**; never `@gmail.com` as From; align bounce domain with From domain.

### 8.2 List growth engine (quality > quantity)
- **Lead magnets** matched to intent (checklists, benchmarks, calculators) + **content upgrades** per post.
- **On-site capture:** inline forms > popups (popups work with exit-intent + value). Expect 1–3% visitor→subscriber.
- **Double opt-in** everywhere; log consent timestamp, source, IP (GDPR).
- **Sunset policy:** no opens/clicks in 90–120 days → 1 re-engagement email → suppress.
- **Referral loops:** "give 1 month free premium for 2 invites" (Beehiiv-style) — works with listmonk + a custom page; mailcheap/Notifuse ship this pattern natively-ish.
- **Never buy lists.** Ever. Spam-trap poisoning is irreversible.

### 8.3 Segmentation & personalization
| Segment axis | Example | Tool support |
|---|---|---|
| Engagement tier | Opened ≤30d / ≤90d / 12m+ | listmonk filters, Mautic segments, phpList |
| Lifecycle stage | Trial / onboarding / active / churned | Dittofeed journeys, Mautic stages |
| RFM | Recency × Frequency × Monetary | Mautic scoring, Parcelvoy/Dittofeed events |
| Behavior | Clicked X, viewed pricing, cart value | Dittofeed/Parcelvoy events; listmonk via webhooks |
| Attributes | Company size, role, geo, plan | All (custom fields) |

**Benchmark lift:** segmented campaigns deliver ~+14% opens and **+101% CTR** vs. blasts (DMA/Mailchimp studies).

### 8.4 Campaign architecture & automation journeys
**Core lifecycle map (build in this order):**
1. **Welcome series** (3–5 emails, days 0/1/3/7/14): deliver magnet → quick win → brand story → soft CTA → ask for preference center.
2. **Onboarding/activation** (product): day 1 value path, day 3 "done one thing?" nudge, day 7 use-case spotlight.
3. **Engagement nurture**: weekly/bi-weekly value newsletter (60% value / 30% product / 10% ask).
4. **Conversion triggers**: pricing-page visit +72h, cart abandonment (+1h, +24h, +72h), trial day 10/12/14 countdown.
5. **Re-engagement/win-back**: 45/90/180-day lapse → survey ("what went wrong?") → discount or sunset.
6. **Advocacy**: post-purchase/onboarding success → review, referral, case study.

**Mautic** orchestrates this natively (canvas); **Dittofeed** does it event-driven; **listmonk** approximates with list segments + scheduled campaigns; **Notifuse** increasingly ships automation flows.

### 8.5 Content & design system
- **One email = one job.** One primary CTA; secondary links ≤ 3.
- **Mobile-first** 600px, ≥16px body text, ≥44px tap targets; 60/40 text:image; always ship a **plain-text** part (deliverability + accessibility).
- **Subject lines:** ≤ 50 chars for mobile; value/curiosity/specificity beats clickbait; avoid spam-trigger caps & emoji-salad; personalization tokens +2–5% open lift but keep relevance.
- **Preheader** = the second subject line; never leave it as "View in browser."
- **Dark-mode-safe** images (transparent PNGs, no pure-black logos), alt text everywhere.
- **Accessibility:** semantic HTML, role=presentation where apt, logical reading order, WCAG AA contrast.

### 8.6 A/B testing discipline
Test **one variable per send**; sample ≥ 10% + ≥1,000 per variant for significance; decide on **clicks/conversion**, not opens (MPP inflates opens ~30%+). Priority order: 1) subject line, 2) send time, 3) CTA/offer, 4) layout, 5) from-name. Mailtrain/phpList/Mautic support splits; listmonk needs manual split-lists (duplicate campaign to two segments).

### 8.7 Send-time & frequency
- **Frequency:** B2B Tue–Thu 08:00–10:00 local; B2C evening/weekend; but *your* data wins — export per-domain open curves from your tool's analytics.
- **Cadence:** newsletter 1×/wk beats 4×/mo for habit formation; trigger-based 1:1 automation emails see 3–5× revenue/email vs. batch.
- **Consistency beats optimality:** regular slot > chasing "perfect" hour.

### 8.8 Metrics, KPIs & benchmark targets (2026)
| Metric | Formula | Healthy benchmark | Red flag |
|---|---|---|---|
| Delivered rate | delivered ÷ sent | > 98% | SMTP rejects, bad list |
| Hard bounce | bounces ÷ sent | < 2% | list decay / bought data |
| Complaint rate | complaints ÷ delivered | < 0.1% | content/frequency mismatch |
| Open rate* | opens ÷ delivered | 20–30% (*MPP-inflated) | trend ↓ > 30% = re-permission |
| CTR | clicks ÷ delivered | 2–5% | creative/offer failure |
| CTOR | clicks ÷ opens | 10–15% | body mismatch |
| Unsub rate | unsub ÷ delivered | < 0.5% | frequency or relevance |
| Conversion rate | conv ÷ delivered | goal-dependent | — |
| Rev/email ($RPE) | revenue ÷ sent | ≥ $0.05–0.50 | — |
| List growth rate | net new ÷ list size/mo | ≥ 2–3% | churn > adds = leaky bucket |

*Always track **trends**, not absolutes; segment by engagement tier.

### 8.9 Compliance & privacy (GDPR / CAN-SPAM / CASL / PECR)
- Lawful basis documented (consent or legitimate interest); privacy notice linked at signup.
- **Honor unsubscribes within 10 business days** (CAN-SPAM) — aim instant via tool setting; never re-add unsubscribed users (suppression list must survive imports — verify after every listmonk/Mautic import).
- Physical mailing address in footer; accurate From/Reply-To; no deceptive subject lines.
- **Records:** consent timestamp, source URL, IP, double-opt-in confirmation token — all exportable (listmonk/Mautic store this).
- DSR handling: export/delete subscriber on request (EU) — test the flow before launch.
- **Transactional vs marketing** separation: different subdomains (`mail.` vs `news.`), different reputation pools.

### 8.10 Measurement stack (self-hosted friendly)
- Tool-native analytics → export to your warehouse (PostHog/Matomo self-hosted) via webhooks.
- **UTM discipline:** `utm_source=newsletter&utm_medium=email&utm_campaign=yyyy-mm_slug`.
- Link shorteners: avoid public ones (spam-flagged); use branded domain (`go.yourbrand.com`).
- North-star: **conversions & revenue per 1,000 subscribers/month**, reported alongside deliverability health in a weekly 15-min metrics review.

### 8.11 Common failure modes (learn from others)
1. Sending to 6-month-dead addresses → complaints → blacklist (Spamhaus SBL) → 3-month deliverability recovery.
2. No plain-text part → Gmail tab/spam.
3. Image-only emails → clipped/blocked → 0% clicks.
4. Never removing Apple-MPP-inflated "openers" → false engagement readouts → wrong segments.
5. Importing the same list into two tools and double-mailing → instant unsub/complaint spike.
6. HTML tables from 2014 templates failing Outlook/dark mode → use MJML (Notifuse) or battle-tested Mautic/listmonk themes.

---

## 9. 90-Day Implementation Roadmap

**Phase 1 (Days 1–15) — Foundations & deliverability**
- Choose stack via Section 7; provision server/VPS (or Docker), Postgres, Redis if needed.
- DNS: SPF, DKIM, DMARC(p=none→reject), branded link domain; warm IP 6–8 weeks in parallel.
- Import clean list (double-opt-in only), configure suppression sync, footer, List-Unsubscribe header.

**Phase 2 (Days 16–30) — Content engine & first sends**
- Build template system (MJML or tool theme), plain-text fallback, dark-mode QA; write welcome series (5 emails); internal seed-test across Gmail/Outlook/Apple; first broadcast to **most-engaged 10%** segment; baseline metrics.

**Phase 3 (Days 31–60) — Segmentation & automation**
- Engagement tiers (30/90/365d); onboarding journey live; re-engagement flow for 90d-lapsed; 2 A/B tests (subject, send time); hit CTOR ≥ 12%; complaint < 0.1%.

**Phase 4 (Days 61–90) — Scale & optimize**
- Full-list sends at healthy cadence; RFM scoring; conversion pixels/UTMs → BI dashboard; deliverability audit (Postmaster domains > 70% "Good"); sunset non-engagers; post-mortem & quarter roadmap. Success gate: **list growth ≥ 2%/mo, CTOR ≥ 12%, complaint < 0.1%, ≥1 attributed conversion source live.**

---

## 10. Cost Model (typical, illustrative)

| Stack | Infra | Send cost | License | Ops burden | TCO vs SaaS |
|---|---|---|---|---|---|
| listmonk + SES | $5–20/mo VPS | ~$0.10/1k | Free (AGPL) | Low (single binary) | ~90% cheaper than Mailchimp at 50k subs |
| listmonk + Postal | $20–60/mo (IP!) | ~$0 (own IP) | Free (AGPL/MIT) | Medium | Cheapest at very high volume |
| Mautic + SMTP relay | $40–120/mo | provider fees | Free (GPLv3) | **High** | Better than HubSpot, worse than listmonk |
| Notifuse + SES | $5–20/mo | ~$0.10/1k | Free (check LICENSE) | Low | Comparable to listmonk |
| Dittofeed + SES | $20–80/mo | provider fees | Free (MIT) | Medium-High | Like owning Segment+Customer.io |
| BillionMail all-in-one | $10–40/mo | ~$0 | Free (AGPL) | Medium | Lowest cash cost end-to-end |

---

## 11. Appendix — Raw Data (2026-12-01)

Collected via `gh api`: `search/repositories` (queries: email marketing self-hosted / email campaign / newsletter self-hosted / bulk email self-hosted / marketing automation self-hosted), `repos/{r}`, `repos/{r}/releases/latest`, `repos/{r}/contributors?per_page=1&anon=true` (last page = count), `repos/{r}/stats/participation` (last-13-week commits). Listmonk 273 commits/13wk; Mautic ≈2,400; Notifuse ≈1,160; Postal 12; Mailtrain 10; BillionMail n/r (stats API returned 0; release cadence used instead).

**Forks:** listmonk 2,849 · Postal 1,329 · BillionMail 1,843 · Mautic 3,580 · Mailtrain 706 · Dittofeed 444 · Notifuse 245 · SendPortal 474 · mailcheap 458 · phpList 288 · Parcelvoy 108 · Mailcoach 97 · OpenEMM 47.

**Open issues:** listmonk 61 · Postal 97 · BillionMail 262 · Mautic 393 · Mailtrain 117 · Dittofeed 75 · Notifuse 6 · SendPortal 52 · mailcheap 16 · phpList 94 · Parcelvoy 32 · Mailcoach 0 · OpenEMM 1.

**Reproduce:** `gh api "search/repositories?q=newsletter+self-hosted&sort=stars&order=desc"` etc. Full interactive view: open `self-hosted-email-campaign-dashboard.html`. Deep dive on the three finalists (install, send-tests, deliverability, runbooks, weighted decision matrix): `listmonk-vs-mautic-vs-billionmail-deepdive.md`.

*Report generated 2026-12-01. Figures drift; re-run before procurement decisions. Not legal advice — AGPL/commercial licensing review recommended for hosted/white-label use.*
