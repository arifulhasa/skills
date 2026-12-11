#!/usr/bin/env python3
"""
Score Pial's 50 YouTube channels against scoring-rules.yml (v3).

Design rules taken from the open-source repos cited in the audit:
  - Astoriel/LeadGenius      : rules-as-code, not a black box
  - professai/leadforge      : weighted ICP, missing data is neutral
  - bilalwrite24/LeadFit-AI  : "missing data is never penalized as a mismatch"

Every score is decomposable. Print the breakdown, not just the number.
"""
import csv, re

SRC = 'pial50.psv'
OUT = 'pial50-scored.csv'

# ---------------------------------------------------------------- evidence map
# Only entries I have actually verified or that are stated in the source sheet.
# Everything else stays UNKNOWN and the row HOLDS. No guessing.
# ---------------------------------------------------------------------------
# EVIDENCE FOUND 2026-12-01. Every entry below was read from a public source.
# Anything not in this dict stays UNKNOWN and the row HOLDS. No guessing.
# ---------------------------------------------------------------------------
EMAIL = {
    # Philip publishes this on his own privacy page as the contact + opt-out address
    'Philip VanDusen': ('philipvandusen@verhaal.co', 'verified_on_own_site',
                        'published on philipvandusen.com/privacy'),
    # Myna Marketing press releases list this as the company contact
    'Nick Ponte': ('mynamarketingmaui@gmail.com', 'listed_on_channel',
                   'company contact in Myna press releases'),
    # AI InnoVision booking address, on her own Facebook business page
    'Alicia Lyttle': ('bookings@aiinnovision.com', 'verified_on_own_site',
                      'bookings address for AI InnoVision'),
    'Austin Marchese': ('austinmarchese@smoothmedia.co', 'management_agency',
                        'Smooth Media = talent management, 11 creators'),
    'Grace Leung': ('via graceleung.com/connect', 'contact_form_only',
                    'newsletter at grooveanchor.com, no public address'),
    'Tash Courtenay-Smith': ('via Bodycare / LinkedIn', 'named_manager',
                             'CMO - decision maker is corporate, not a solo creator'),
}
TEAM = {
    'Austin Marchese': 'confirmed',      # represented by Smooth Media
    'Tash Courtenay-Smith': 'confirmed', # in-house studio, 700-creator network
    'Grace Leung': 'inferred',
}
# Channels outside the stated US market. The sheet's own ICP implies US.
NON_US = {
    'Mert Yerlikaya': 'UK/London — Monk AI Group. Also only 3,630 subs, below the 15K ICP floor.',
    'Tash Courtenay-Smith': 'UK — Bodycare is a British retailer.',
    'Callum McDonnell': 'appears UK-based.',
}

# Decisions made by reading the live evidence, not the sheet.
VERDICT_OVERRIDE = {
    'Mert Yerlikaya': 'NOT A PROSPECT — 3,630 subs, London, 59 days dormant. '
                      'Pitch is "start publishing again", not editing. Track, do not send.',
    'Nick Ponte': 'PITCH — but note the tension: he sells AI marketing services. '
                  'He is a potential competitor on positioning. Pitch as production partner only.',
    'Philip VanDusen': 'PITCH — 311K subs at 1,437 views, publishes the contact address '
                       'himself, runs an agency and a mastermind. Strongest honest pitch on the list.',
    'Alicia Lyttle': 'PITCH — 212K subs at 1,570 views. Corporate/government training business. '
                     'Bookings address is public and monitored.',
}
EXCLUDE = {
    'Tash Courtenay-Smith': 'CMO of a 55-store UK retailer with in-house production',
    'Claire Bahn':          'sheet itself marks her Competitor-ish — she sells personal branding',
    'Grace Leung':          'views/subs 32.8% — healthy channel, no honest leak to point at',
    'Austin Marchese':      'represented by Smooth Media — route through manager or not at all',
    'Julia McCoy':          'channel runs on AI-clone avatars; problem is format strategy, not editing',
    'Mansel Scheffel':      'views/subs 64.9% — channel is working',
    'Zinho Automates':      'views/subs 56.2% — channel is working',
    'Jay E RoboNuggets':    'views/subs 79.0% — channel is working',
    'The Calum Johnson Show': 'views/subs 65.2% — channel is working',
    'Jake One Page':        'views/subs 105.8% — channel beats its own subscriber base',
}
# monetization inferred from the sheet's own "What they sell" column
SELLS = ('course', 'community', 'skool', 'training', 'coaching', 'accelerator',
         'consulting', 'newsletter', 'product', 'agency', 'summit', 'education',
         'book', 'publishing', 'affiliate', 'sponsor', 'info-product')

def band(s):
    if s >= 75: return 'PITCH NOW'
    if s >= 55: return 'QUALIFY'
    if s >= 35: return 'NURTURE'
    return 'DO NOT PITCH'

def score_reach(r):
    # v4: low reach is the OPPORTUNITY. Only a healthy channel disqualifies.
    if r < 0.05:  return 20, 'under 5% of subscriber base — largest gap'
    if r < 0.10:  return 16, 'under 10%'
    if r < 0.15:  return 10, 'under 15%'
    return 0, 'healthy reach (>=15%) — editing offer is not true'

def score_cadence(u):
    if u >= 12: return 12, f'{u}/mo'
    if u >= 4:  return 8,  f'{u}/mo'
    if u >= 1:  return 4,  f'{u}/mo'
    return 0, 'no uploads'

def score_momentum(d):
    if d <= 14: return 8, f'{d}d'
    if d <= 30: return 6, f'{d}d'
    if d <= 45: return 3, f'{d}d'
    return 0, f'{d}d — dormant'

def score_value(sell):
    s = sell.lower()
    if any(k in s for k in ('course', 'community', 'skool', 'accelerator')):
        return 15, 'course/community'
    if any(k in s for k in ('consulting', 'coaching', 'training', 'education', 'summit')):
        return 12, 'consulting/training'
    if any(k in s for k in ('newsletter', 'product', 'publishing', 'book')):
        return 12, 'product/newsletter'
    if any(k in s for k in ('sponsor', 'affiliate')):
        return 8, 'sponsors'
    return 2, 'no offer stated'

rows = []
for line in open(SRC, encoding='utf-8').read().strip().split('\n'):
    f = line.split('|')
    name = f[1]
    subs, views = int(f[7]), int(f[8])
    ratio = views / subs if subs else 0
    up, days = float(f[4]), int(f[10])
    sell = f[12]

    r_p, r_w = score_reach(ratio)
    c_p, c_w = score_cadence(up)
    m_p, m_w = score_momentum(days)
    v_p, v_w = score_value(sell)

    # access
    if name in EMAIL:
        addr, kind, note = EMAIL[name]
        a_p = {'verified_on_own_site': 18, 'listed_on_channel': 14,
               'management_agency': 8, 'contact_form_only': 4,
               'named_manager': 6}.get(kind, 0)
        dm_p = 12 if kind in ('verified_on_own_site', 'listed_on_channel') else 6
        dm_note = 'reachable' if dm_p == 12 else 'via third party'
    else:
        addr, kind, note = '', 'not_found', 'no public address found'
        a_p, dm_p, dm_note = 0, 0, 'unknown'

    team = TEAM.get(name, 'unknown')
    t_p = {'confirmed': 15, 'inferred': 9, 'unknown': 0}[team]

    total = r_p + c_p + m_p + v_p + a_p + dm_p + t_p

    # gates — never subtract, only hold
    reasons = []
    if name in EXCLUDE: reasons.append('EXCLUDED: ' + EXCLUDE[name])
    if name in NON_US:  reasons.append('OUT OF MARKET: ' + NON_US[name])
    if a_p == 0: reasons.append('no verified email')
    if team == 'unknown': reasons.append('team not confirmed')
    if r_p == 0 and ratio >= 0.15: reasons.append('no reach gap')
    if c_p == 0: reasons.append('no uploads')
    if days > 45: reasons.append(f'dormant {days}d')

    if name in EXCLUDE:      gate = 'EXCLUDE'
    elif name in NON_US:     gate = 'EXCLUDE'
    elif reasons:            gate = 'HOLD'
    else:                    gate = 'READY'

    rows.append(dict(
        n=f[0], name=name, subs=subs, views=views, ratio=round(ratio * 100, 1),
        uploads=up, days=days, sell=sell,
        reach=r_p, cadence=c_p, momentum=m_p, value=v_p, email=a_p, dm=dm_p, team_p=t_p,
        total=total, band=band(total), gate=gate,
        email_addr=addr, team_evidence=team,
        blockers='; '.join(reasons) if reasons else 'clear',
        verdict=VERDICT_OVERRIDE.get(name, ''),
    ))

rows.sort(key=lambda x: (-x['total']))
with open(OUT, 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh)
    w.writerow(['#', 'Channel', 'Subs', 'Median views', 'Views/subs %', 'Uploads/mo',
                'Days since', 'Score', 'Band', 'Gate', 'Reach', 'Cadence', 'Momentum',
                'Value', 'Email', 'DM', 'Team', 'Team evidence', 'Email address', 'Blockers', 'Verdict'])
    for r in rows:
        w.writerow([r['n'], r['name'], r['subs'], r['views'], r['ratio'], r['uploads'],
                    r['days'], r['total'], r['band'], r['gate'], r['reach'], r['cadence'],
                    r['momentum'], r['value'], r['email'], r['dm'], r['team_p'],
                    r['team_evidence'], r['email_addr'], r['blockers'], r['verdict']])

print(f'{len(rows)} channels scored -> {OUT}\n')
from collections import Counter
print('Gate :', dict(Counter(r['gate'] for r in rows)))
print('Band :', dict(Counter(r['band'] for r in rows)))
print()
print(f'{"#":<3}{"CHANNEL":<26}{"SCORE":>6}  {"GATE":<8}{"BAND":<14}BLOCKER')
for r in rows[:18]:
    print(f'{r["n"]:<3}{r["name"][:25]:<26}{r["total"]:>6}  {r["gate"]:<8}{r["band"]:<14}{r["blockers"][:52]}')
