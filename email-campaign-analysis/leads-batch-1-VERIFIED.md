# NYC Spa — Batch 1: Verification Report
**Date:** 2026-12-01 · **Leads:** 100 · **Emails sent:** 0 · **Verdict:** 8 pitchable, not 23

**Google Sheet:** https://docs.google.com/spreadsheets/d/15NIEMBQD7tVbF0KqIttwknz-NruhTMhXG61tUwVxhrQ/edit

---

## I was wrong, and here is exactly how

My first report said 23 leads passed, 5 were "Class A — no website", and Super Health Pharmacy plus Brooklyn Wellness Club were the two best prospects because their sites were `http://` only.

Almost all of that was wrong.

I read the URL column and inferred. I did not open the sites. When I actually opened them:

| I claimed | Reality |
|---|---|
| Super Health Pharmacy — no SSL | HTTPS, Next.js, NABP-accredited, multi-location chain, e-commerce shop |
| Brooklyn Wellness Club — no SSL | HTTPS Squarespace site. Clients: Nike, Disney, Dior, Citibank |
| Gem & Rose — no website, GlossGenius only | Full WordPress site at `gemandrose.com`. GlossGenius was just the Google-listed link |
| Laser Focus NY — no website, booker.com only | Real site at `laserfocusny.com` |
| Beauty Forever, Remedi, Rivieree, Sune — `http://` | All serve HTTPS fine |

**The root cause:** the Google Maps "website" field is very often the *booking link*, not the domain. ByChronos, GlossGenius, Booksy, and booker.com URLs in that column don't mean the business has no site — they mean the business listed its scheduler as its website.

That was a shortcut I shouldn't have taken, and it would have produced cold emails telling successful businesses they have no website. That is the fastest possible way to burn a prospect, and it would have happened 5 times in the first batch.

**Corrected counts:**

| | Reported before | After verification |
|---|---|---|
| Passed the gate | 23 | **14 researched** |
| Genuinely no website | 5 | **2** (Alice Beauty Spa, Boutique Spa) |
| Verified email addresses | 0 | **8** |
| Ready to pitch now | 0 | **5** |
| Excluded on inspection | 8 | **9** |

---

## The 8 verified emails

These are published by the businesses themselves, on their own sites or their claimed listings.

| # | Business | Email | Site status | Why they're a prospect |
|---|---|---|---|---|
| **37** | **New York Spa & Sauna** | `info@nyspasauna.com` | **Genuinely HTTP-only** | 782 reviews, 3.8★, $40 entry, open 8am–11pm seven days a week. Hand-coded HTML, no mobile layout, no booking, no SSL. An operator with real revenue and a visible, fixable gap. |
| **20** | **FACE LABB MED SPA** | `info@facelabb.com` | HTTP-only | 4.9★ on 102 reviews. Booking runs through Acuity. Small enough that one person decides. |
| **72** | **Swan Spa** | `shulanzhao0304@icloud.com` | HTTP-only | The business contact address is a personal `@icloud.com` account. That single detail says nobody has ever set this business up properly. |
| **98** | **Geb Hetep Wholistic Center** | `support@gebhetep.com` | Dated but working | Colon hydrotherapy, infrared sauna, reflexology. Independent. FB shows 12 reviews vs 215 on Google — a visible gap between real reputation and what the web shows. |
| **51** | **Gem & Rose** | `info@gemandrose.com` | Good site | Retainer conversation, not an urgent pitch. Her Google listing points at a booking page instead of her actual site — that is a real, small, honest observation. |
| **3** | **Bare Skin Laser & Spa** | `info@bareskinlaserspa.com` | Clean, simple | Appointment-only, text-first business. 5.0★ on 249 reviews. Low urgency, good relationship target. |
| **48** | Super Health Pharmacy | `Info@SuperHealthPharmacy.com` | Strong | **Exclude.** Multi-location chain. |
| **85** | Brooklyn Wellness Club | `corporate@thebrooklynwellnessclub.com` | Strong | **Exclude.** Nike/Disney/Dior clients. |

**Bold = genuinely worth a first email.** The two at the bottom are listed only so you can see they were checked and ruled out, not skipped.

---

## The 2 businesses with genuinely no website

| Business | Reviews | Current web presence | Angle |
|---|---|---|---|
| **Alice Beauty Spa** (Flushing) | 144 · 4.6★ | ByChronos booking page only | No site at all. Also on Fresha with a **different phone number** — 347-241-8069 vs 718-631-0254. Even their contact details are inconsistent across platforms. |
| **Boutique Spa** (Staten Island) | 75 · 4.8★ | ByChronos + Groupon + ClassPass | Incorporated January 2025. Selling through Groupon discount codes. A new business with no home base of its own. |

Neither publishes an email address. To reach them you call, or you use the contact form inside their booking platform.

**This is the honest finding: the two businesses that most need a website have no email address.** The ones with email addresses already have some kind of site.

---

## Why the batch is 8 and not 50

`EMAIL-POLICY.md` §B allows up to 50 cold emails per day per mailbox. That is a ceiling, not a target.

To send 50 honest, one-to-one emails you need 50 verified addresses. From 100 leads, **zero were supplied**. Researching the top 23 produced 8 usable addresses and 9 exclusions. The rate is real: about 1 verified email per 2 businesses researched.

**A batch of 8 is a real batch.** Send those 8, measure what happens, then decide whether to research the next 20. Sending 50 to unverified or guessed addresses would be the thing that gets the domain blacklisted — and `firstname@business.com` guesses bounce at around 60%, which is fatal to a new sending domain.

---

## What I still cannot tell you

- **Get Well Soon Spa (#19)** — search returned an unrelated UK healthcare company of the same name. Not verified. Do not email.
- **Sune Wellness Spa (#74)**, **Best Spa Flushing (#38)**, **Bling Eyelash (#15)**, **Rivieree (#12)** — real sites, but no published email found. Contact form only.
- **Boutique Spa** — only incorporated January 2025. Confirm it's still trading before pitching.

---

## Before any of these 8 get an email

1. **Open the site on the day you send.** New York Spa & Sauna could install SSL next week; FACE LABB could rebuild. A leak claim that's a month stale is a lie.
2. **Confirm the address is current.** Contact pages go stale silently.
3. **Postal address.** Still missing. CAN-SPAM requires a physical mailing address in every commercial email. Nothing can go out until you supply one.
4. **Your written approval**, per `EMAIL-POLICY.md` §B.
5. **Warm the sending domain first.** New domain + 8 emails in one hour from a cold start still looks like a burst. 2–3 per day for the first week.

---

## What I'd do, in order

1. **New York Spa & Sauna.** 782 reviews and no SSL. This is the single strongest honest pitch in the list, and the email is published.
2. **FACE LABB.** 4.9 stars, http-only, one decision-maker, email published.
3. **Swan Spa.** The `@icloud.com` address is the entire pitch. They are running a 60-hour-a-week business off a personal Apple account.
4. **Call Alice Beauty Spa and Boutique Spa.** These two need a website most and have no email. A phone call is the correct channel, and your list has both numbers.
5. **Leave the rest.** Gem & Rose, Bare Skin, Geb Hetep are relationships, not urgent pitches. Do not spend a first-batch send on them.

---

## Files

- `leads-verified.csv` — the 23 researched rows with real sites and real emails
- `leads-nyc-spa-100-classified.csv` — the original scoring pass, now known to be **superseded** on website status
- `score_leads.py` — the classifier that produced it (its URL-only logic is the bug)
- Google Sheet — 4 tabs: Verified 23 · Class A · Read Me · Excluded
