# Rank First Lab — DNS & Email Authentication Guide (rankfirstlab.com)
Prepared: 2026-12-03 · For: Ariful Hasan · Status: DRAFT TO PUBLISH — records verified at publish time by you · Not legal advice
Purpose: unlock lawful, deliverable cold email + working company mailbox.
Domain facts (verified 2026-12-03 via public DNS): A = 77.37.76.102 · 92.112.198.143 (+IPv6) · SPF = `v=spf1 include:_spf.mail.hostinger.com ~all` · NS = `pixel.dns-parking.com` / `byte.dns-parking.com` (parking) · DKIM/DMARC/MX = UNVERIFIED/MISSING.

## Step 0 — Move DNS off the parking nameservers (do this FIRST)
`dns-parking.com` nameservers usually mean the domain is parked at the registrar + DNS control is limited. Cold email dies here.

1. Log in to the registrar where rankfirstlab.com is registered.
2. Note current records (A, CNAME, TXT, MX) — take a screenshot/export BEFORE changing anything.
3. Create a free Cloudflare account → Add site `rankfirstlab.com` → it scans existing records.
4. At the registrar, replace NS with the two Cloudflare NS values Cloudflare gives you.
5. Wait for propagation (usually minutes–hours). Confirm site still loads over HTTPS.
6. Keep Cloudflare proxy OFF (DNS-only, grey cloud) for any MX/mail records; SPF/DKIM/DMARC are TXT records, proxy irrelevant.

Alternative: use your Hostinger hpanel DNS (same records can be set there if the DNS zone is editable) — but move OFF parking nameservers regardless.

## Step 1 — Pick ONE mail stack (choose in the approval report, C4 #5)

### OPTION A — Google Workspace (recommended, simplest, best deliverability for 50/day)
1. admin.google.com → create Workspace → verify domain (TXT record).
2. Create users: `ariful@rankfirstlab.com` (you), `hello@rankfirstlab.com` (sending alias/mailbox).
3. Publish records (Cloudflare → DNS):
   - MX (as given by Google, typically): `1 aspmx.l.google.com`, `5 alt1.aspmx.l.google.com`, `5 alt2.aspmx.l.google.com`, `10 alt3.aspmx.l.google.com`, `10 alt4.aspmx.l.google.com`
   - SPF (REPLACES the Hostinger one — do not keep both unless Hostinger mail stays in use): `v=spf1 include:_spf.google.com ~all` (warmup) → later `-all`
   - DKIM: Admin console → Apps → Google Workspace → Gmail → Authenticate email → Generate new record (2048-bit) → publish TXT `google._domainkey.rankfirstlab.com` with the long `v=DKIM1; k=rsa; p=…` value → click Start Authentication.
   - DMARC: `v=DMARC1; p=none; rua=mailto:dmarc@rankfirstlab.com; fo=1` (publish AFTER SPF+DKIM pass). Create mailbox/alias `dmarc@rankfirstlab.com` to receive reports (or use dmarcian/app). After 2–4 clean weeks: change to `p=quarantine`, then `p=reject`.
4. Enable 2FA, set US timezone America/New_York.

### OPTION B — listmonk + Amazon SES (cheapest at scale, more setup)
1. SES console (us-east-1 recommended) → verify domain `rankfirstlab.com` (or `mail.rankfirstlab.com` subdomain for sending) → publish the 3 DKIM CNAME records SES gives you.
2. SES → Request production access (out of sandbox) → set up Configuration Set + SNS → bounce/complaint notifications to your email.
3. SPF: `v=spf1 include:amazonses.com ~all` (subdomain: include for that subdomain only).
4. DMARC same as Option A.
5. Install listmonk on a VPS (or Fly.io/Railway) → connect SES SMTP → import SUPPRESSION list from the tracker → use Franco/approved-copy flow.
6. Subscribe the do-not-mail list; alarm on bounce ≥ 2% / complaint ≥ 0.1% — auto-pause sending.

### OPTION C — Keep Hostinger mail (cheapest, worst for cold; OK only for warm replies/existing threads)
- SPF already includes `_spf.mail.hostinger.com ~all`. Add DKIM in hpanel (Email → domain → DKIM → enable + publish TXT) and DMARC as above.
- Do NOT use Hostinger webmail for cold outbound volume; deliverability and reputation tooling are weak. Fine as a fallback only.

## Step 2 — Sending subdomain (recommended if/when volume > 50/day or reputation risk)
- Create `mail.rankfirstlab.com` used ONLY for cold outbound; From: `Ariful Hasan <hello@mail.rankfirstlab.com>`.
- Keep root domain for human mail. Separate reputation; a cold-campaign issue never burns your real mailbox.
- Same SPF/DKIM/DMARC steps, scoped to the subdomain.

## Step 3 — Verify BEFORE any warmup or send (all must pass)
1. `dig TXT rankfirstlab.com +short` → one SPF record only (merge if you must keep Hostinger + Google: `v=spf1 include:_spf.google.com include:_spf.mail.hostinger.com ~all` — but prefer one provider).
2. DKIM: `dig TXT google._domainkey.rankfirstlab.com +short` or SES CNAMEs resolve.
3. DMARC: `dig TXT _dmarc.rankfirstlab.com +short`.
4. mxtoolbox.com → SPF/DKIM/DMARC/MX/blacklist checks · Google Admin Toolbox → Email Log Search (after first sends).
5. Send a test to yourself + a Gmail address → check "Show original": SPF=PASS, DKIM=PASS, DMARC=PASS.
6. Warmup ramp (never skip): Day 1–3: 15/day · 4–7: 25/day · 8–10: 35/day · 11–14: 45/day · 15+: 50/day max. 100/day = 2 mailboxes.

## Step 4 — Footer (mandatory, every cold email)
Rank First Lab · Ariful Hasan · [REAL POSTAL ADDRESS]
Reply STOP to opt out — honored instantly.

Postal address: still missing — CAN-SPAM hard blocker. Use your real registered/home address (a PO box is acceptable to FTC if it's a valid postal address; do not fake one).

## Step 5 — Red lines (unchanged)
Bounce ≥ 2% → STOP + clean list · Complaint ≥ 0.1% target / 0.3% hard stop → freeze outbound · STOP/unsubscribe → suppress immediately · No ranking guarantees — process guarantees only · No auto-dialers/SMS without express consent · Your explicit "send batch #N" required — this document authorizes nothing by itself.

## Verification checklist (copy into tracker when done)
[ ] NS moved off dns-parking.com to Cloudflare/hosting DNS (site still loads)
[ ] MX live + mailbox created (hello@ alias)
[ ] SPF published (one record, correct include)
[ ] DKIM published + authenticating
[ ] DMARC p=none published with rua mailbox
[ ] Test send: SPF/DKIM/DMARC all PASS (Gmail "Show original")
[ ] Postal address in footer
[ ] Warmup day 1 logged in tracker
