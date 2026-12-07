#!/usr/bin/env python3
"""
Lead verification, classification and scorecard for the NYC Spa 100-lead list.

Classification uses ONLY observable public data in the list — website platform
and review volume/rating. It does NOT claim to have visited the sites; the
"verify before send" column is the human step that must happen first.

Class:
  A  no owned website (booking-platform-only, link-in-bio, dead/parked)
  B  broken or low-ownership site (.icu, .life, wix free subdomain, http-only)
  C  decent own domain, likely leaky funnel
  D  strong brand — do not cold-pitch

Scorecard (0-100, gate = 60):
  review volume (40) + rating (25) + website opportunity (35)
"""
import csv

SRC = 'leads-nyc-spa-100.psv'
OUT = 'leads-nyc-spa-100-classified.csv'

# platforms that mean the business does not own its web presence
LOW_OWNERSHIP = ('glossgenius.com', 'booksy.com', 'about.me', 'bychronos.com',
                 'wixsite.com', 'massagepg.com', '1heartai.com', 'asian-massage-spa.com',
                 'go.booker.com')
WEAK_TLD = ('.icu', '.life', '.club')

CHAIN = ('massageenvy.com', 'handandstone.com', 'weightwatchers.com', 'goherbalife.com')
HOSPITAL = ('addabbo.org', 'chnnyc.org', 'childcenterny.org', 'bsfhc.org', 'sbhfitnesscenter.org')


def classify(url, reviews):
    u = (url or '').lower()
    if not u:
        return 'A', 'no site'
    for p in CHAIN:
        if p in u:
            return 'D', 'chain/franchise'
    for p in HOSPITAL:
        if p in u:
            return 'D', 'hospital/nonprofit'
    for p in LOW_OWNERSHIP:
        if p in u:
            return 'A', f'platform-only ({p.split(".")[0]})'
    for t in WEAK_TLD:
        if u.endswith('/') and u[:-1].endswith(t) or u.rstrip('/').endswith(t):
            return 'B', f'weak domain {t}'
    if u.startswith('http://'):
        return 'B', 'http-only (no SSL)'
    if reviews and reviews < 15:
        return 'C', 'low review volume'
    return 'C', 'own domain'


def score(rating, reviews, cls, url):
    r = min(float(reviews or 0) / 400.0, 1.0) * 40      # review volume, caps at 400
    rt = ((float(rating or 0) - 3.0) / 2.0) if rating else 0.0
    rt = max(0.0, min(rt, 1.0)) * 25                     # rating 3.0-5.0
    opp = {'A': 1.0, 'B': 0.85, 'C': 0.55, 'D': 0.0}[cls] * 35
    return round(r + rt + opp, 1)


rows = []
with open(SRC, encoding='utf-8') as f:
    for line in f:
        if not line.strip():
            continue
        p = line.rstrip('\n').split('|')
        while len(p) < 9:
            p.append('')
        n, name, rating, reviews, street, city, url, phone, cat = p[:9]
        cls, reason = classify(url, int(reviews) if reviews.strip().isdigit() else 0)
        sc = score(rating if rating.strip() else None,
                   int(reviews) if reviews.strip().isdigit() else 0, cls, url)
        rows.append(dict(n=n, name=name, rating=rating, reviews=reviews, city=city,
                         url=url, phone=phone, cat=cat, cls=cls, reason=reason, score=sc))

# ---- scorecard gate -------------------------------------------------------
# Gate: 60/100. But a 5.0 rating on 2 reviews is not proof of quality, so
# under-15-review businesses are capped below the gate until a human checks them.
for r in rows:
    rev = int(r['reviews']) if r['reviews'].isdigit() else 0
    r['gate'] = 'PASS' if r['score'] >= 60 and rev >= 15 else 'HOLD'

with open(OUT, 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['#', 'Business', 'Rating', 'Reviews', 'City', 'Website', 'Phone',
                'Category', 'Class', 'Why', 'Score', 'Gate', 'Verify before send',
                'Email', 'Email status', 'Sequence'])
    for r in sorted(rows, key=lambda x: (-x['score'])):
        w.writerow([r['n'], r['name'], r['rating'], r['reviews'], r['city'], r['url'],
                    r['phone'], r['cat'], r['cls'], r['reason'], r['score'], r['gate'],
                    'YES — visit site, confirm leak', '', 'Missing',
                    'E1' if r['gate'] == 'PASS' else ''])

# ---- summary --------------------------------------------------------------
from collections import Counter
c = Counter(r['cls'] for r in rows)
g = Counter(r['gate'] for r in rows)
print(f'Total leads: {len(rows)}')
print('Class split:', dict(sorted(c.items())))
print('Gate:', dict(g))
print()
print(f'{"Class A (no owned site)":<26} {c["A"]:>3}')
print(f'{"Class B (broken/weak)":<26} {c["B"]:>3}')
print(f'{"Class C (own domain)":<26} {c["C"]:>3}')
print(f'{"Class D (do not pitch)":<26} {c["D"]:>3}')
print()
print('Top 15 by score (PASS only):')
for r in sorted(rows, key=lambda x: -x['score'])[:15]:
    if r['gate'] == 'PASS':
        print(f'  {r["score"]:5.1f}  {r["cls"]}  {r["name"][:44]:<44} {r["reviews"]:>4} rev  {r["rating"]}*')
print()
print(f'Written: {OUT}')
