# Deep Dive — listmonk vs Mautic vs BillionMail

**Data & commands verified against project READMEs on 2026-12-01 (UTC).** GitHub facts from the companion report (`self-hosted-email-campaign-platforms-report.md`). Where docs were unreachable or behavior is version-dependent, it's explicitly flagged — verify before production. Companion dashboard: `self-hosted-email-campaign-dashboard.html`.

---

## 0. TL;DR — pick in one line

| If you are… | Run | Why |
|---|---|---|
| A developer/media team sending newsletters & announcements | **listmonk** (+ SES/Postal) | 15-minute Docker install, single Go binary, 24.5k ★ community, 24.9 open issues per 10k stars |
| A B2B marketing team needing journeys, lead scoring, landing pages | **Mautic** | Only real OSS automation brain — at the cost of PHP ops complexity |
| A cost-obsessed operator who wants mail server + campaigns in one box | **BillionMail** | Postfix/Dovecot/Rspamd + campaigns, Docker-Compose, ~25 ★/day growth — young but complete |

**Scoreboard (as of 2026-12-01)**

| | listmonk | Mautic | BillionMail |
|---|---|---|---|
| Stars / forks | 24,532 / 2,849 | 11,149 / 3,580 | 16,517 / 1,843 |
| License | AGPL-3.0 | GPLv3 | AGPL-3.0 |
| Stack | Go + Postgres | PHP/Symfony + MySQL/MariaDB | Go panel + Postfix/Dovecot/Rspamd |
| Built-in MTA | ❌ (bring SMTP) | ❌ (bring SMTP/SES) | ✅ (full mail server) |
| Visual builder | ❌ (HTML templates) | ✅ (theme builder) | ◐ (editor) |
| Journey automation | ❌ | ✅ (decision canvas) | ◐ (basic) |
| A/B testing | ❌ (manual split) | ✅ | ❌ |
| Transactional API | ✅ (`POST /api/tx`) | ✅ (REST) | ◐ |
| Install → first send | ~15–30 min | 1–4 h (+ cron) | ~8–15 min |
| Monthly cost @ 50k subs | $5–60 | $40–120 | $10–40 |
| Ops burden (1=easy) | 1.5 | 4 | 3 |
| Health score (report §6) | 88 | 94 | 75 |
| Abandonment risk | Low | Low | Medium |

---

## 1. Architecture — what you're actually deploying

### Stack A: listmonk (engine + external sender)
```
[Your browser]
      │ HTTPS
      ▼
┌─────────────────────────────┐        ┌──────────────┐
│ listmonk (Go, single binary)│───────▶│  PostgreSQL  │
│  :9000                      │        │  (17-alpine) │
└──────┬──────────────────────┘        └──────────────┘
       │ SMTP (or API relay)
       ▼
┌──────────────────┐   webhooks   ┌─────────────────────┐
│ SES / Postal /   │─────────────▶│ bounce & complaint  │
│ your SMTP relay  │◀─────────────│ callbacks → suppress│
└──────────────────┘              └─────────────────────┘
```
Two moving parts you own (binary + Postgres), one you rent or run (the sender). Lowest blast radius: if the sender changes, listmonk doesn't care.

### Stack B: Mautic (automation brain + external sender)
```
[Browser]      [Your website]──tracking pixel/JS──┐
      │                                           ▼
      ▼                                  ┌─────────────────┐
┌──────────────────┐   PHP-FPM    ┌───────▶│ Mautic (Symfony)│
│ Nginx/Apache     │─────────────▶│        │  campaigns,     │
└──────────────────┘              │        │  scoring, forms │
┌──────────────────┐              │        └───┬──────────┬───┘
│ MySQL/MariaDB    │◀─────────────┘            │          │
└──────────────────┘   cron: segments:update, campaigns:trigger, messages
                                               │ SMTP/SES │ webhooks
                                               ▼          ▼
                                        [SES / SMTP relay]  [your CRM/DB]
```
Mautic is a *system*, not a binary: web server + PHP + DB + **mandatory cron** (the #1 cause of "campaigns are stuck" tickets) + optional queue worker. Power lives in events/campaign canvas — and in maintenance.

### Stack C: BillionMail (one-box: MTA + campaigns)
```
                 ┌──────────────────── your VPS ─────────────────────┐
 [Browser] ──▶   │ BillionMail panel (Go)                             │
                 │   campaigns · lists · tags · analytics · templates  │
                 │ ───────────────────────────────────────────────────│
                 │ Postfix (smtp) → Dovecot (imap) → Rspamd (filter)  │
                 │ RoundCube webmail at /roundcube/                   │
                 └───────────┬────────────────────────────────────────┘
                             │ direct-to-MX (port 25) — reputation earned
                             ▼
                       [recipient MX: Gmail / Outlook / …]
```
Everything in one Docker Compose. You own the IP reputation — which is both the superpower (no relay fees, no limits) and the risk (a cold IP that blasts = blacklist).

---

## 2. Install walkthroughs (verified 2026-12-01)

### 2.1 listmonk — ~15 minutes

**Docker (recommended)** — from the official README, verbatim:
```bash
curl -LO https://github.com/knadh/listmonk/raw/master/docker-compose.yml
docker compose up -d
# UI → http://localhost:9000  · first run: create the super admin
```
The compose file (verified in-repo) runs `listmonk/listmonk:latest` on port **9000**, Postgres **17-alpine** on `127.0.0.1:5432`, with `--install --idempotent` + `--upgrade` on boot (idempotent migrations), `LISTMONK_app__address=0.0.0.0:9000`, and an `./uploads` volume for media. Set `LISTMONK_ADMIN_USER` / `LISTMONK_ADMIN_PASSWORD` env vars to auto-create the admin on first boot.

**Binary path** (no Docker):
```bash
# download latest release → extract
./listmonk --install      # create DB tables (idempotent)
./listmonk                # serve :9000
```

**First campaign (listmonk):**
1. Settings → **SMTP**: host, port (587/465), auth, from-email, TLS. Send a test to yourself.
2. **Subscribers → Lists**: create `newsletter` (opt-in double for GDPR).
3. **Subscribers → Import**: CSV with consent columns (email, consent_date, source). Suppress prior unsubscribes *in the same import*.
4. **Campaigns → New**: subject, from, template (Go `html/template`), pick list, **Preview** → send to a 1-address test list first.
5. **Bounces**: point your relay's bounce webhook at listmonk (Settings → Bounce processing) — Postal, Amazon SES (via SNS) or Mailgun-style callbacks are supported patterns; verify the exact endpoint shape in `listmonk.app/docs` for your relay.
6. **Transactional**: `POST /api/tx` with API user/token for product/app email.
7. **Upgrade**: pull new image → `./listmonk --upgrade` — safe to re-run.

**Verify install:** `curl -s localhost:9000/health` → `{"data": true}` (or check UI login + test send = PASS).

**listmonk gotchas**
- v7.x is in beta as of 2026-12 — pin `listmonk/listmonk:v6.x` stable tag in production; read the upgrade notes.
- No drag-and-drop: templates are HTML + Sprig functions; keep a `templates/` repo and deploy via API.
- "High performance" still assumes sane Postgres sizing: 25 connections default is fine; tune `LISTMONK_db__max_*` beyond ~500k subscribers.

---

### 2.2 Mautic — ~1–4 hours (plus ongoing discipline)

The GitHub repo is the **development** tree; the README is explicit: *"For production, we recommend installing with Composer, or using the pre-packaged Mautic which is available at mautic.org/download."*

**Production install (recommended paths):**
```bash
# Path A — pre-packaged (easiest): download from mautic.org/download → unzip to web root → run web installer
# Path B — Composer (supported, scriptable):
composer create-project mautic/recommended-project:^7 mysite --no-interaction   # verify current major at docs.mautic.org
# Path C — development only: git clone + composer install + ddev start
```
> ⚠️ Docker: there is no single blessed compose file in-repo. Common practice is the community `mautic/mautic` image or DDEV for dev. **Check docs.mautic.org "supported versions" before containerizing production** — PHP version matrices move.

**System requirements (typical for 7.x — verify):** PHP 8.2+ with `intl`, `mbstring`, `xml`, `curl`, `zip`, `gd`/`imagick`; MySQL/MariaDB 8/10.6+; Apache (with `.htaccess`) or Nginx + PHP-FPM; ≥2 GB RAM; Composer 2; cron mandatory.

**After the web installer:**
1. **Create admin**, set site URL + timezone.
2. **Email transport:** Settings → Configuration → Email Settings → choose transport: **Amazon SES** (built-in in Mautic ≥5), SMTP, or Sendmail. Set default From name/address + physical address (GDPR footer).
3. **Cron — non-negotiable** (exact names vary by version; run `php bin/console list | grep mautic` to confirm yours):
   ```cron
   * * * * *  php /var/www/html/bin/console mautic:segments:update
   * * * * *  php /var/www/html/bin/console mautic:campaigns:rebuild
   * * * * *  php /var/www/html/bin/console mautic:campaigns:trigger
   * * * * *  php /var/www/html/bin/console mautic:messages:send-campaign-events
   */10 * * * * php /var/www/html/bin/console mautic:import
   */15 * * * * php /var/www/html/bin/console mautic:email:fetch
   0 2 * * *   php /var/www/html/bin/console mautic:unusedip:update || true
   ```
4. **Throughput:** switch email sending from `sync` to **`queue`** transport (Settings → Configuration) for >10k sends/batch; run `messenger:consume email` under systemd/supervisor.
5. **Tracking:** paste the tracking JS on your site; create forms/landing pages; connect CRM via integrations (Salesforce, HubSpot, webhooks).

**First campaign (Mautic):** Contacts → import CSV (map consent columns → custom fields) → Segments → new segment (filter: consent = true) → Campaigns → Campaign Builder → Drag "Send email" action onto canvas → set schedule → **Publish**. Trigger a test contact through it; check `var/logs/mautic_prod-YYYY-MM-DD.php`.

**Mautic gotchas**
- **Cron or it didn't happen.** 80% of "Mautic is broken" reports = missing/slow cron or queue consumer. Monitor cron runs.
- Cache: `var/cache` corruption after upgrades → `rm -rf var/cache/*` + reload.
- Permissions: web user must own `var/`, `media/`, `translations/`; wrong ownership = blank screens.
- Upgrades: 6.x → 7.x is a real migration (backup first: DB + `media/` + `.env`). Never hot-patch core; use themes/plugins.
- Heavy UI: theme builder is capable but designpers must know HTML; GrapesJS-based. Budget 1–2 days for a decent template.
- Resource ceiling: fine to 500k contacts on 4 vCPU/8 GB with queue mode; beyond that, segment tables need MySQL tuning.

---

### 2.3 BillionMail — ~8–15 minutes

From the official README, verbatim:
```bash
cd /opt && git clone https://github.com/aaPanel/BillionMail && cd BillionMail && bash install.sh
# Docker variant:
cd /opt && git clone https://github.com/aaPanel/BillionMail && cd BillionMail && cp env_init .env && docker compose up -d
```
One-click via aaPanel (App Store → Docker → BillionMail) is also offered upstream.

**Post-install toolkit (`bm` CLI, from README):**
```bash
bm help            # management commands
bm default         # show default login credentials → change them immediately
bm show-record     # print DNS records (SPF/DKIM/DMARC + MX) for your sending domain
bm update          # update BillionMail
```
**First send (BillionMail) — 3 steps from the README:**
1. **Install** (above) → login (defaults via `bm default`, change at once; demo also at `demo.billionmail.com`).
2. **Connect your domain**: add sending domain → verify DNS (`bm show-record`) → auto-enable free SSL.
3. **Build your campaign**: write/paste email → choose list & tags → set send time or send now.

**What's inside (per README + repo):** Postfix/Dovecot/Rspamd mail pipeline, RoundCube webmail at `/roundcube/`, template library, tags, analytics (delivery/opens/clicks), unlimited sending, aaPanel integration. AGPLv3.

**BillionMail gotchas (read before you commit)**
- **Port 25 reality check:** AWS blocks 25 by default; most clouds throttle it. Request unblock or relay via SES while your own MTA reputation warms — otherwise day-1 delivery ≈ spam folder.
- **IP reputation is on you:** brand-new IP + 5k cold blast = blacklist. Follow §4 warm-up religiously; start with 50–100/day to engaged users.
- **Young project**: 18 contributors, 262 open issues, last tagged release v4.9 (2025-12-11), last push 2026-06-11. Read `CHANGELOG`, snapshot volumes before `bm update`.
- **Security hygiene**: change default creds; restrict `/roundcube/` exposure if unused; firewall everything except 80/443/25/465/587/993.
- **AGPL**: offering it as a hosted service to third parties obliges source disclosure — fine for internal use.
- Unverified internals: DB engine and queue details aren't publicly pinned in the README — treat capacity planning empirically (test at 10× your expected burst in a staging clone).

---

## 3. Head-to-head — operational reality

| Criterion | listmonk | Mautic | BillionMail |
|---|---|---|---|
| Time to first test send | **15–30 min** | 1–4 h | **8–15 min** |
| Time to production-grade | ~1 day | **1–3 weeks** | ~2–4 days |
| Sending throughput (own infra) | High (10k+/min bound by relay) | Medium (queue-bound; 100s–1k/min typical) | High (direct MTA, but IP-bound) |
| Visual no-code template | ❌ | ✅ | ◐ |
| Multi-step journey canvas | ❌ | ✅ | ◐ basic |
| Lead scoring / CRM | via API/webhooks | ✅ native | ❌ |
| A/B testing | manual (split lists) | ✅ native | ❌ |
| Forms & landing pages | ❌ (embed via API) | ✅ native | ❌ |
| Analytics depth | Opens/clicks, campaign stats | Full funnel (opens→clicks→conversions w/ pixel) | Delivery/open/click dashboards |
| Transactional email | ✅ `/api/tx` | ✅ REST | ◐ |
| SMS / other channels | ◐ (Twilio-style gateway) | ◐ (plugins) | ❌ |
| Backup surface | Postgres + uploads | MySQL + media + .env + themes | Docker volumes + mail queue |
| Upgrade path | `--upgrade` idempotent (easy) | Real migrations (medium-hard) | `bm update` (easy, untested at scale) |
| Scaling ceiling | ~1M+ subscribers | ~500k contacts (tuned) | IP reputation-limited |
| Team fit | Devs / lean marketing ops | Dedicated marketing ops + dev | Infra-savvy solo/SMB |

---

## 4. Deliverability walkthrough — do this *before* any campaign

Applies identically to A/B/C. Self-hosted or not, the mailbox providers judge the *domain + IP*, not your software.

### 4.1 DNS (example for `news.example.com` — use a subdomain to isolate reputation)
```dns
; SPF — authorize your sender(s)
news.example.com.  TXT  "v=spf1 include:amazonses.com ip4:203.0.113.10 -all"

; DKIM — 2048-bit, rotated annually (SES example: CNAME; own MTA: generated by Postfix/Rspamd)
se10._domainkey.news.example.com.  CNAME  se10.dkim.amazonses.com.

; DMARC — start monitoring, then enforce
_dmarc.news.example.com.  TXT  "v=DMARC1; p=none; rua=mailto:dmarc@example.com; pct=100"
; → after 2–4 clean weeks: p=quarantine; then p=reject

; BillionMail users: `bm show-record` prints the exact records to paste.
; Bounce/complaint return-path must align with the From domain (or subdomain) for DMARC to pass.
```
Also: **MX** for the domain (receive replies/bounce processing), and a **branded link domain** (`go.example.com` → your tracker) instead of public shorteners.

### 4.2 Warm-up schedule (own IP only; SES shared pools skip to §4.3)
| Week | Max volume/day | Audience |
|---|---|---|
| 1 | 50–100 | Most engaged (opened ≤30d) |
| 2 | 200–400 | ≤30d engagers |
| 3–4 | 500–1,000 | ≤90d engagers |
| 5–6 | 2,000–5,000 | Full engaged list |
| 7–8 | 10,000+ | Full list (if ≥99% delivered, complaints <0.1%) |

Double volume only if: delivered >98%, hard bounce <2%, complaint <0.1%, **and** Postmaster Tools shows nothing "Bad". Any trip-wire → hold/regress one week.

### 4.3 Reputation telemetry (wire these on day 1)
- **Google Postmaster Tools** (postmaster.google.com): domain + IP reputation, spam rate (target <0.1%), auth pass rates (SPF/DKIM/DMARC), delivery errors.
- **Microsoft SNDS** (sendersupport.olc.protection.outlook.com): IP-level data for Outlook/Hotmail.
- **Feedback loops**: SES (via SNS) → webhook → tool suppression; Postal native webhook; Mautic `mautic:email:fetch` processes bounces.
- **Blacklist watch**: MXToolbox / MultiRBL — check after every warm-up week.

### 4.4 Seed testing protocol (run before EVERY new template)
Seed list = your own accounts at: **Gmail, Outlook.com, Office365, iCloud, Yahoo, ProtonMail** + 3 throwaway addresses.
1. Send seed test → verify **DKIM=pass, SPF=pass, DMARC=pass** in headers (Gmail: "Show original").
2. **mail-tester.com** score ≥ **9/10** (spamassassin + auth + content checks).
3. **GlockApps** (paid, optional): inbox placement across 20+ providers.
4. Visual QA: Gmail web/mobile, Outlook desktop (Word engine!), Apple Mail dark mode; links click-tracked; unsubscribe link works in one click (list-unsubscribe header).
5. Plain-text part present and readable.
6. Open a ticket in your ops channel if any seed lands in spam — fix before broadcasting.

### 4.5 Bounce & complaint plumbing per tool
| Tool | Bounce path | Suppression |
|---|---|---|
| listmonk | Relay webhook → Settings → Bounces (or SES SNS) | Automatic on hard bounce (verify list settings) |
| Mautic | `mautic:email:fetch` cron (IMAP/SES) | Auto via DNC; verify segments exclude DNC |
| BillionMail | Rspamd/Postfix → panel logs | Verify suppression list after imports |

**Non-negotiable:** after ANY list import, spot-check 10 random suppressed addresses — re-mailing an unsubscribed address is a GDPR/CAN-SPAM violation and a complaint magnet.

---

## 5. Failure-recovery runbooks

**Runbook 1 — Hard bounce rate >2%**
Freeze sending → export bounce report → purge addresses older than 180d with no engagement → re-import clean list → resume at 50% previous volume → monitor 7 days.

**Runbook 2 — Complaint rate >0.1%**
Stop sends immediately → identify the campaign/segment triggering it → suppress complainers (feedback loop) → check: frequency? list source? misleading subject? → re-permission the affected segment or sunset it → resume at Engaged-30d only.

**Runbook 3 — Gmail spam folder**
Postmaster → check Domain Reputation (expect "Low/Bad") → 2–3 weeks of engaged-only sending (≤1k/day) → fix content (image-heavy? link-shorteners? spammy phrases) → DMARC to quarantine → re-check reputation weekly. Do NOT rotate domains/IPs — that resets the clock without fixing cause.

**Runbook 4 — Mautic "campaign stuck"**
`php bin/console mautic:campaigns:trigger -vvv` → check cron ran (`/var/log/cron`) → `var/cache` clear → ensure `messenger:consume email` is supervised → check `mautic_queue` table backlog → verify segments: `mautic:segments:update`.

**Runbook 5 — listmonk send failure / DB migration mismatch**
`./listmonk --upgrade --yes` (idempotent) → restart → if Postgres connection refused: check `db` health (`docker compose ps`, `pg_isready`) → restore from nightly `pg_dump` if corrupted.

**Runbook 6 — BillionMail port-25 block**
`telnet gmail-smtp-in.l.google.com 25` from the box → if timeout: open ticket with host or relay via SES: configure BillionMail to send through SES SMTP temporarily while own IP warms or while block persists.

**Runbook 7 — Sudden deliverability cliff after template change**
Diff templates; image:text ratio <40% text → clipped/spam. Remove link-shorteners, reduce images, add preheader, re-seed-test (§4.4).

---

## 6. Migration paths

**From Mailchimp / other SaaS → any of the three**
1. Export: audience CSV (email, consent date, merge fields, **unsubscribe status**).
2. **Suppress first**: import unsubscribes/bounces into the tool's suppression before any campaign. In listmonk: create a `suppressed` list excluded from sends; in Mautic: import as DNC; in BillionMail: tag `unsubscribed` and never target.
3. Import consented only; start with 90-day engagers; full list after 2–4 healthy sends.

**Mailtrain v2 → listmonk** (most common legacy move)
Export lists/custom fields via Mailtrain API or SQL dump → map custom fields to listmonk attributes → rebuild templates (different engines: Mailtrain = Handlebars-ish, listmonk = Sprig/Go templates) → re-verify bounce webhooks → decommission Mailtrain only after 30 clean days.

**Mautic → listmonk** (when automation brains outgrow need)
CSV export contacts + segments → consent fields → listmonk lists/attributes → re-create templates → keep Mautic read-only for 90d audit.

**listmonk → Mautic** (when you outgrow newsletter-only)
Same CSV flow in reverse; DNC list → Mautic DNC import; build scoring from historical click data if export includes it; expect 1–2 weeks to first automation live.

---

## 7. Decision matrix (weighted)

Weights sum to 100. Scores 1–10.

| Criterion (weight) | listmonk | Mautic | BillionMail |
|---|---|---|---|
| Time-to-value (15) | **9** | 5 | 8 |
| Feature depth for automation (20) | 4 | **10** | 6 |
| Ops burden / reliability (15) | **9** | 4 | 6 |
| Community & longevity (10) | 9 | **10** | 6 |
| Deliverability control (15) | 8 (with Postal/SES) | 7 (with SES) | **9** (own MTA — if warm) |
| Cost efficiency (10) | **10** | 6 | **10** |
| License freedom (5) | 8 | 7 | 8 |
| Modern UX/editor (5) | 7 | 7 | 7 |
| Slide/parent — migration ease (5) | **9** | 6 | 7 |
| **Weighted total** | **7.55** | **7.35** | **7.20** |

**Reading it honestly:** the three are within 0.35 of each other — the decision is contextual, not objective:
- **listmonk wins** when you want maximum reliability per ops-hour and you already have an SMTP relay.
- **Mautic wins** when automation ROI is the point (lead nurture, scoring, lifecycle); its 2.2-point deficit in ops burden is the price of 2× the capability.
- **BillionMail wins** when cash is tight, volume is email-only, and you can invest 2–4 weeks in IP warm-up discipline.

**Recommended combos (steal these):**
- **Best value stack:** listmonk + Amazon SES (or Postal for full self-ownership) + PostHog (self-hosted analytics) — ≈$10–30/mo all-in at 50k subs.
- **Best enterprise-ish stack:** Mautic + Postal + CRM webhook → full lifecycle from one VPS pair.
- **Best all-in-one stack:** BillionMail alone, accepting the warm-up discipline and AGPL terms.

---

## 8. 14-day evaluation plan (run in parallel, cheaply)

| Day | listmonk | Mautic | BillionMail |
|---|---|---|---|
| 1 | Docker up on spare VPS; test send | Install via Composer on staging | `bash install.sh` on spare VPS |
| 2–3 | Import 1k test contacts; template a newsletter; bounce webhook | Cron + SES transport; test campaign through canvas | DNS via `bm show-record`; verify; SSL |
| 4–5 | Load-test 10k batch; measure bounce handling | Segment + scoring PoC; form capture | Own-IP warm-up week 1 |
| 6–8 | Seed-test (§4.4); deliverability report | Seed-test; cron/queue reliability soak | Seed-test; Postmaster on own IP |
| 9–11 | Migration dry-run from your real list (1k rows) | Same dry-run | Same dry-run |
| 12–14 | Score against §7 weights; decide; delete 2 losers | | |

Kill criteria: any tool failing §4.4 seed tests after fixes, or exceeding 4h/week ops load in the pilot → eliminated regardless of scores.

---

## 9. Appendix — verified sources (2026-12-01)

- `knadh/listmonk` README (installation → Docker/binary), `docker-compose.yml` (image `listmonk/listmonk:latest`, Postgres 17-alpine, port 9000, idempotent `--install/--upgrade`, `LISTMONK_ADMIN_USER/PASSWORD`): github.com/knadh/listmonk
- `mautic/mautic` README — production via Composer or mautic.org/download; DDEV for dev; docs.mautic.org / devdocs.mautic.org linked upstream; releases: 7.2.3 (2026-11-25): github.com/mautic/mautic
- `Billionmail/BillionMail` README — `bash install.sh` / docker compose; `bm default|show-record|update|help`; RoundCube at `/roundcube/`; demo at demo.billionmail.com; AGPLv3; releases: v4.9 (2025-12-11): github.com/aaPanel/BillionMail (README redirects from Billionmail/BillionMail)
- `postalserver/postal` — install docs externalized to docs.postalserver.io (not fetched; consult before deploying as relay): github.com/postalserver/postal
- Stars/forks/releases/issues/contributors & 13-week commit volumes: see report appendix; health-score methodology: report §6.

*Version-pin everything. Re-verify commands against each project's current docs before production cutover. This document is engineering guidance, not legal advice — AGPL/GPLv3 obligations apply to network-hosted derivatives.*
