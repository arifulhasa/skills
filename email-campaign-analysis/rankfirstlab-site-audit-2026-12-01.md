# Rank First Lab — Live Site Issues Audit (rankfirstlab.com)
**Date:** 2026-12-01 · **Method:** public read-only inspection (page fetch, robots.txt, WordPress core sitemaps, llms.txt, standard legal paths). No credentials, no logins, no testing of defenses. Performance numbers = unverifiable from sandbox (PageSpeed API unreachable) — flagged for field verification.
**Verdict in one line:** The one-pager looks premium, but the WordPress install underneath still serves a 2021 furniture-store demo (Woodmart theme) to Google — the site that sells "rank #1" is currently teaching Google not to trust it.

---

## A. What's actually live under the hood
- Platform: **WordPress** (core sitemap at `/wp-sitemap.xml`, WooCommerce, MailPoet, Woodmart furniture-store theme demo — 2021 install).
- Homepage: polished single-page marketing site (fetched fully, 3 chunks) — industries, pillars, 4-step process, FAQ, 2-step lead form with honeypot "Leave this empty", "Book a Free Strategy Call" CTA.
- Sitemap timezone: timestamps **+06:00 (Bangladesh)** — server TZ inconsistent with US positioning.

## B. Critical issues (P0 — fix within 48 hours)

| # | Finding | Evidence | Fix |
|---|---|---|---|
| 1 | **Fictional demo products live & indexed** (12 WooCommerce furniture products, incl. lorem-ipsum slugs `augue-adipiscing-euismod`, `ornare-auctor`, `henectus-tincidunt`; "Eames Lounge Chair" et al., dated 2021) | `/wp-sitemap-posts-product-1.xml` | Unpublish/delete products, empty the shop, 301 or 410, request removal in Search Console |
| 2 | **Demo furniture blog posts indexed** (8 posts: "…john-doerson", "minimalist-japanese-furniture", etc., 2021) — lorem-ipsum quality content | `/wp-sitemap-posts-post-1.xml` | Delete posts; or `noindex` then remove; clean Search Console |
| 3 | **Demo portfolio items indexed** (9 lorem-ipsum portfolio entries, e.g. `/portfolio/potenti-parturient-parturie/`) | `/wp-sitemap-posts-portfolio-1.xml` | Delete portfolio demo items |
| 4 | **Checkout funnel pages in sitemap**: `/cart/`, `/checkout/`, `/my-account/`, `/shop/`, `/wishlist/`, `/compare/` | `/wp-sitemap-posts-page-1.xml` | Unindex all utility/funnel pages (noindex + remove from sitemap); for an agency with no public shop this is pure junk + conversion leak |
| 5 | **Author archive exposing username**: `/author/shahadat-rankfirstlabgmail-com/` in sitemap → user enumeration (brute-force target) | `/wp-sitemap-users-1.xml` | Disable/remove author archives (Yoast/function), remove from sitemap, rename user to non-guessable, enforce 2FA |
| 6 | **Blog is broken**: `/blog/` renders the homepage template, not the post list — or posts are orphaned; either way user intent fails | `/blog/` fetched: identical landing page; sitemap advertises 8 posts | Decide: fix blog template, or remove `/blog/` from sitemap and delete the 2021 posts (recommended) |
| 7 | **No privacy policy found** at `/privacy-policy/`, `/privacy/`, `/terms/` (all failed to fetch) — you collect name/work email/phone and claim "Your details stay private" | standard paths 404/unverifiable | Publish GDPR/CCPA-style privacy policy + terms + cookie note before scaling ad spend; link in footer |

## C. High issues (P1 — within 2 weeks)

| # | Finding | Evidence | Fix |
|---|---|---|---|
| 8 | **TCPA consent missing** on lead form: phone is optional but collected; calling/texting without express prior consent = $500–$1,500 statutory damages per call/text (US law) | 2-step form fetched | Add explicit consent checkbox (unchecked default): "Yes, Rank First Lab may call/text me…" + link to policy; log consent timestamp |
| 9 | **`llms.txt` missing** — the AEO pillar claims AI-search readiness, yet no llms.txt / AI-crawler guidance exists (404) | `/llms.txt` fetch = error | Add `/llms.txt`: who you are, services, service cities, pricing anchors, contact; allow GPTBot/ClaudeBot/Google-Extended in robots.txt |
| 10 | **Taxonomy bloat in sitemap**: category, tag, `woodmart_slider`, `project-cat`, `product_cat`, `mailpoet_page`, `users` — dozens of thin archive URLs | `/wp-sitemap.xml` index | Filter sitemap: pages + real services only; noindex taxonomy archives |
| 11 | **MailPoet + WooCommerce + Woodmart slider remnants** — plugin/theme demo leftovers (mailpoet_page in sitemap) | sitemap index | Deactivate/delete unused plugins & demo content; reduces attack surface and bloat |
| 12 | **"Illustrative" case studies presented as proof** (HVAC 135%, Dental 62%, SaaS 2.4×) — FTC risk if not genuinely substantiated; ads off this page inherit the risk | homepage Proof section | Replace with real client numbers + signed permission, or label more prominently & collect 2 real case studies by Jan 2027 |
| 13 | **"I run a:" first-person** on a US-facing agency page — confusing (solo founder persona vs team claims "1 team / stop paying 3 agencies") | hero + sections | Pick one consistent voice (Ariful Hasan, founder-led is strongest) and keep it everywhere |
| 14 | **Accessibility unverifiable**: WCAG 2.2 AA is claimed; confirm focus states, alt text, form labels, contrast, keyboard flow on the 2-step form (tooltips/modals often fail) | claim on-page | Run axe/WAVE; fix form labels + focus order; document the AA report for clients (it's a selling point) |

## D. Medium / hygiene (P2 — within 30 days)

| # | Finding | Fix |
|---|---|---|
| 15 | **Performance unknown** — hero is JS-heavy (10 industry tilt cards, gradients, modals) and a 2021 Woodmart install; LCP/CLS likely poor on mobile; unverified | Measure with PageSpeed Insights (mobile): target LCP ≤ 2.5s, INP ≤ 200ms; lazy-load industry cards, defer non-critical JS, self-host fonts, drop unused WooCommerce/asset CSS |
| 16 | **Core Web Vitals badges claimed but not proven** ("< 2.5s load time" badge) | Only claim with field data (CrUX) or lab report attached |
| 17 | **Server timezone +06:00** in sitemap — cosmetic but signals non-US hosting/ops to crawlers | Set WP timezone to America/Chicago (or US target TZ) |
| 18 | **Security headers/HSTS/SSL unverifiable** from sandbox (curl blocked) | Verify via securityheaders.com: HSTS, X-Frame-Options, nosniff, Referrer-Policy, CSP; enable in host/WordPress (no plugin bloat) |
| 19 | **WP-admin publicly reachable** (standard) + demo-era install = elevated brute-force/spam risk | 2FA, limit login attempts, disable XML-RPC, auto-update minor core, uptime + integrity monitoring |
| 20 | **Email deliverability not aligned**: no SPF/DKIM/DMARC check performed | Publish DMARC p=quarantine for rankfirstlab.com sending domain once @rankfirstlab.com mailboxes exist (hello@ alias needed for forms) |
| 21 | **Backups/staging unknown** — client-owns-site promise needs the client to own a *working* hand-off | Document staging→prod flow + backup cadence; include in launch checklist |
| 22 | **Form destinations unknown** — where do leads go? (CRM/email/Sheet?) Speed-to-lead < 5 min is a pitch claim — must be true or leads leak | Wire form → CRM + instant SMS/email alert ≤ 1 min; log deliverability; weekly test submission |

## E. What's genuinely strong (keep & lean into)
- Honest timelines ("Weeks 2–4 build, 3–6 months SEO") — most agencies lie here; you don't.
- Month-to-month, no-contract, client-owns-site, written plan you keep — real differentiators; keep them above the fold.
- 2-step form with honeypot, optional phone, one-click CTAs, GBP/Map Pack/AEO education sections — strong conversion anatomy.
- Industries list matches the growth brief ICP; pricing tiers in form ($3k–$7k → $30k+) match the playbook ladder.

## F. 30-day cleanup plan (ordered)
**Day 1–2 (P0):** delete/noindex demo products, posts, portfolio, shop/cart/checkout/account/compare/wishlist; unpublish Woodmart demo content; remove users-sitemap; publish privacy policy + terms; verify disclaimers. **Day 3–7:** Search Console — removals + resubmit clean sitemap; disable author archive & unused plugins; set TZ US; add llms.txt; TCPA consent checkbox; WooCommerce uninstall (or fully hide + remove from sitemap). **Week 2:** fix or remove `/blog/`; security headers + 2FA; DMARC; form → CRM + ≤1-min alerts; axe accessibility pass. **Week 3–4:** PageSpeed optimization loop (mobile LCP ≤ 2.5s); replace "Illustrative" stats with 2 real screenshots/permissions; footer links (privacy/terms/contact); monthly Search Console + CWV report to yourself.

## G. Suggested Search Console verification commands (for whoever has access)
After cleanup: `site:rankfirstlab.com` — expect only homepage, services, contact, blog (if kept), legal pages. Remove anything else via Removals tool. Resubmit `/wp-sitemap.xml` (or a custom minimal sitemap). Check Coverage → "Crawled – currently not indexed" for stragglers.

**Compliance footer for all fixes:** TCPA consent copy needs counsel review; privacy policy needs counsel; no disability-access claims without a real axe/WAVE report; keep CAN-SPAM footers on all outbound mail from forms.
