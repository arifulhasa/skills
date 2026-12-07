# Rank First Lab — Website × Cold-Email Campaign Readiness Report
Date: 2026-12-03 · Prepared for: Ariful Hasan · Method: live public read-only verification (2026-12-03, fetched today) + 2026-12-01 site audit + cold-mail kit review · No logins, no credentials, no sending
**Verdict: NOT READY TO SEND. The one-pager sells "#1 on Google" while the site itself is still telling Google it's a 2021 furniture-store demo. Fix the P0s first — every cold email points prospects at a site that currently undercuts the pitch.**

---

## 1. What I verified LIVE today (2026-12-03)
| Check | Result | Severity |
|---|---|---|
| Homepage (fetch) | Renders — premium one-pager, industries, 4-step process, 2-step lead form, "Illustrative" case studies | OK |
| `/wp-sitemap.xml` | Still lists: posts, pages, **portfolio, products, mailpoet_page, categories, tags, woodmart_slider, project-cat, product_cat, users** | P0 |
| `/wp-sitemap-posts-product-1.xml` | **12 demo furniture products STILL indexed** (Eames Lounge Chair, augue-adipiscing-euismod, …), 2021 timestamps, **+06:00 timezone** | P0 — unchanged since 2026-12-01 audit |
| `/privacy-policy/` | **FAILS TO FETCH (404)** — yet form collects name/email/phone and claims "Your details stay private" | P0 |
| `/llms.txt` | **FAILS TO FETCH** — AEO pillar claims AI-search readiness; no AI-crawler guidance exists | P1 |
| `/robots.txt` | Exists; points to the bloated `wp-sitemap.xml` (advertises demo content to crawlers) | P1 |
| DNS `rankfirstlab.com` A | 77.37.76.102 · 92.112.198.143 (+ IPv6) | Info |
| DNS SPF (TXT) | `v=spf1 include:_spf.mail.hostinger.com ~all` — Hostinger, **softfail ~all** | P1 |
| DNS NS | `pixel.dns-parking.com` / `byte.dns-parking.com` — **parking-style nameservers**, inconsistent with a US agency | P0/P1 — needs explanation/fix |
| DNS DKIM / DMARC / MX | Could not confirm from sandbox (TLS-intercepted resolver, repeated query failures) — **treat as MISSING until verified in your DNS panel / mxtoolbox** | P0 (unverified = blocked) |
| HTTPS headers / PageSpeed / axe / WP-admin | Unverifiable from sandbox (curl blocked, PageSpeed unreachable) | P1/P2 — field verification needed |

## 2. Campaign-critical blockers (why "send batch #1" cannot happen yet)
1. **No confirmed mail authentication (SPF softfail only; DKIM/DMARC unverified).** Since Feb 2024 Gmail/Yahoo enforce SPF+DKIM+DMARC; bulk senders also need one-click unsubscribe. With hosting on parking NS, even setting records may be impossible — mail + DNS likely need to move to a real DNS host (Cloudflare/hosting panel) first.
2. **No postal address anywhere** (site footer blank; cold-mail footer still "PENDING FROM YOU") — CAN-SPAM requirement. Hard blocker for every send.
3. **Prospects who click through land on a site with demo furniture products indexed in Google.** Your leak report says "your website leaks calls" — a prospect who Googles you and sees a Woodmart furniture demo (or lorem-ipsum URLs) disqualifies you instantly. This is the single biggest conversion killer for this campaign.
4. **Privacy policy missing while the form harvests name/email/phone/revenue** — undermines the "Your details stay private" promise and basic US (state-level) expectation; also legally sloppy for an agency promising privacy-aware work.
5. **E3 social-proof line in cold copy** ("one of our NYC spa clients…") has no real, published proof on the site — either substantiate with a real client + permission, or ship the plain E3 (already flagged in the approval report).

## 3. High issues (P1 — 2 weeks)
6. Lead form lacks an explicit **TCPA consent checkbox** (phone is optional but collected; no prior express consent = $500–$1,500 per call/text risk). Add unchecked checkbox + logged consent.
7. **llms.txt + robots.txt alignment** — publish llms.txt; prune sitemap to pages + service URLs only; noindex taxonomy/shop/author archives.
8. **Author archive user enumeration** (`/author/shahadat-rankfirstlabgmail-com/` was in the Dec-1 sitemap) — confirm removal; 2FA + login-attempt limits + XML-RPC off.
9. **"Illustrative" stats** (5430% HVAC, 2494% dental, 2.4× SaaS) — keep the labels, but connect to **2 real, signed case studies** or they read as fiction. FTC exposure grows once you run cold traffic at them.
10. **"#1" claims** ("ac repair Phoenix AZ#1") — unsubstantiated superlatives; soften to "Page-1 / top-3" or substantiate. (Not legal advice.)
11. **Server timezone +06:00** in sitemap — set WP timezone America/New_York (campaign targets ET).
12. **Voice inconsistency** — site flips between first-person founder and "1 team / stop paying 3 agencies". Pick one (founder-led is strongest) for site + emails.
13. **Finance niche advertised nowhere** — our new finance campaign targets CPA/tax/bookkeeping firms, but the site has no Accounting/Tax industry section; keep the niche on hold until the site speaks to them, or it will underperform and waste the list.

## 4. Medium (P2 — 30 days)
14. Performance: hero-heavy JS + 2021 Woodmart install — measure mobile PageSpeed (target LCP ≤ 2.5s, INP ≤ 200ms); lazy-load tilt cards, drop unused WooCommerce/slider CSS.
15. Form lead routing unknown — wire to CRM + ≤1-minute SMS/email alert, weekly test submission (your "reply within 1 business day" claim must be true).
16. Security headers (HSTS, nosniff, frame-options, referrer-policy, CSP) — verify on securityheaders.com; 2FA on WP-admin.
17. Backups/staging documented; client hand-over promise ("you own the site") needs a real hand-off checklist.

## 5. What's genuinely strong (do not break)
- Honest timelines ("Weeks 2–4 build · 3–6 months SEO"), month-to-month, no-contract, client-owns-site, written plan kept.
- 2-step form + honeypot, optional phone, clear CTAs, pricing tiers matching the offer ladder ($3k→$30k+).
- Industries list matches ICP for spa/HVAC/dental/restaurant/eCommerce.

## 6. Fix order (respects the approval gate — nothing here authorizes sending)
**Day 1–2 (you, WordPress admin):** delete/noindex demo products, posts, portfolio, shop/cart/checkout/account/wishlist/compare; remove author archive & users sitemap; publish Privacy Policy + Terms (link in footer); set US timezone.
**Day 3–7:** prune sitemap + robots.txt (pages + services only); publish llms.txt; TCPA checkbox on form; decide mail stack — **move DNS off parking NS to Cloudflare/hosting DNS**, then publish SPF (include sending provider, `-all` after warmup), DKIM, DMARC p=none→quarantine; create/verify hello@mail.rankfirstlab.com or Google Workspace mailbox.
**Week 2:** real case study #1 + #2 with written permission; swap "Illustrative" labels accordingly; E3 decision (use real case / plain version); verify headers, 2FA, sitemap resubmit in Search Console; security check.
**Week 3–4:** PageSpeed loop; Accounting & Tax industry section (if finance niche approved); footer contact (phone/email/address); re-audit this file.
**Only after the above:** CSV → verify → scorecard ≥ 6/8 → preview batch → your "send batch #1".

## 7. Campaign status summary
| Layer | Status |
|---|---|
| Offer playbook + GitHub research + finance niche + approval report | Done, approval-gated |
| Copy (E1–E4 spa + finance) | Drafted — E3 claim unsubstantiated; approval pending |
| Lead list / CSV | MISSING (you) |
| DNS/mail auth/postal address/privacy/TCPA/site P0s | MISSING/UNVERIFIED (you + your WP host) |
| Preview batch → send batch #1 | BLOCKED until the above clears AND you approve |

**Bottom line:** the campaign is strategically ready, but the storefront and the mailbox are not. Until P0s in §2 are done, every send risks spam-foldering, legal exposure, and prospects bouncing off a demo furniture site. None of this blocks you from approving the *plan*; all of it blocks you from *pressing send*.
