#!/usr/bin/env python3
"""
Rank First Lab — Client Proposal Pack PDF builder.

Brand-safe, dependency-light (reportlab only). Produces a print-ready, A4,
5-6 page proposal document in the terracotta/Georgia register of the existing
Market Leak Report template.

Usage:
    python3 build_proposal_pdf.py [output.pdf]

Nothing here sends anything; it only renders a local PDF for Ariful to review,
personalize per client (PROSPECT dict) and attach to an approved email.
"""
import sys
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.platypus import (
    BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, Table, TableStyle,
    KeepTogether, PageBreak, HRFlowable,
)

# ----------------------------------------------------------------------------
# Brand
# ----------------------------------------------------------------------------
CLAY = colors.HexColor("#b4552d")
CLAY_DARK = colors.HexColor("#8d3f1f")
CLAY_LIGHT = colors.HexColor("#fdf6ef")
CLAY_EDGE = colors.HexColor("#d9c3b4")
INK = colors.HexColor("#1a1a1a")
BODY = colors.HexColor("#2b2b2b")
MUTED = colors.HexColor("#6b6b6b")
LINE = colors.HexColor("#e3d5c9")
GREEN = colors.HexColor("#1f5f43")
GREEN_BG = colors.HexColor("#eef5f0")

PAGE_W, PAGE_H = A4
M = 16 * mm

# ----------------------------------------------------------------------------
# Prospect data — edit per client, then rebuild.
# ----------------------------------------------------------------------------
PROSPECT = {
    "business": "[Business Name]",
    "owner": "[Owner First Name]",
    "city": "[City, State]",
    "industry": "[Industry]",
    "date": "2026-12-03",
    "valid_until": "2026-12-17",
    "leaks": [
        ("No booking path on mobile",
         "A visitor on a phone has to hunt for your number. Most quit in under 10 seconds."),
        ("Google profile under-filled",
         "Categories, services and photos are thin, so you lose the map pack to weaker competitors."),
        ("Reviews arrive by luck",
         "No ask is made after a job, so the newest reviews are months old and the rating looks stale."),
    ],
    "pilot_price": "$2,500",
    "build_tier": "Growth",
    "build_price": "$9,000",
}

STY = getSampleStyleSheet()


def st(name, **kw):
    base = dict(fontName="Times-Roman", fontSize=9.6, leading=13.2,
                textColor=BODY, spaceAfter=0)
    base.update(kw)
    return ParagraphStyle(name, **base)


S = {
    "logo": st("logo", fontName="Times-Bold", fontSize=17, leading=19,
               textColor=CLAY, spaceAfter=1),
    "tag": st("tag", fontName="Helvetica", fontSize=6.6, leading=8,
              textColor=MUTED, spaceAfter=0),
    "h1": st("h1", fontName="Times-Bold", fontSize=20, leading=23,
             textColor=INK, spaceBefore=6, spaceAfter=2),
    "h1sub": st("h1sub", fontName="Helvetica", fontSize=7.4, leading=10,
                textColor=MUTED, spaceAfter=8),
    "h2": st("h2", fontName="Helvetica-Bold", fontSize=8.4, leading=11,
             textColor=CLAY, spaceBefore=11, spaceAfter=4),
    "body": st("body"),
    "bodyj": st("bodyj", alignment=TA_JUSTIFY),
    "small": st("small", fontSize=7.6, leading=10.4, textColor=MUTED),
    "tiny": st("tiny", fontName="Helvetica", fontSize=6.3, leading=8.4,
               textColor=MUTED),
    "cell": st("cell", fontSize=8.2, leading=10.8),
    "cellb": st("cellb", fontName="Times-Bold", fontSize=8.2, leading=10.8),
    "th": st("th", fontName="Helvetica-Bold", fontSize=6.5, leading=8.4,
             textColor=colors.HexColor("#6b3a1f")),
    "money": st("money", fontName="Times-Bold", fontSize=8.6, leading=11,
                textColor=CLAY, alignment=TA_RIGHT),
    "stepn": st("stepn", fontName="Times-Bold", fontSize=15, leading=17,
                textColor=CLAY, alignment=TA_CENTER),
    "sign": st("sign", fontName="Times-Italic", fontSize=9, leading=12),
}


# ----------------------------------------------------------------------------
# Page furniture
# ----------------------------------------------------------------------------
def _footer(canvas, doc):
    canvas.saveState()
    y = 10 * mm
    canvas.setStrokeColor(LINE)
    canvas.setLineWidth(0.6)
    canvas.line(M, y + 5 * mm, PAGE_W - M, y + 5 * mm)
    canvas.setFont("Helvetica", 6.2)
    canvas.setFillColor(MUTED)
    canvas.drawString(
        M, y,
        "Rank First Lab  ·  rankfirstlab.com  ·  hello@rankfirstlab.com  ·  "
        "WhatsApp +880 1636-548638  ·  [POSTAL ADDRESS REQUIRED — CAN-SPAM]")
    canvas.drawRightString(PAGE_W - M, y, "Page %d" % doc.page)
    canvas.setFont("Helvetica-Oblique", 5.8)
    canvas.drawString(
        M, y - 3.4 * mm,
        "Prepared for %s, %s. Process guarantees only — no ranking, revenue, or "
        "booking-volume guarantees are made or implied."
        % (PROSPECT["business"], PROSPECT["industry"]))
    canvas.restoreState()


def _header(canvas, doc):
    if doc.page == 1:
        return
    canvas.saveState()
    y = PAGE_H - 11 * mm
    canvas.setStrokeColor(LINE)
    canvas.setLineWidth(0.6)
    canvas.line(M, y, PAGE_W - M, y)
    canvas.setFont("Helvetica", 6.4)
    canvas.setFillColor(MUTED)
    canvas.drawString(M, y + 2.2 * mm, "RANK FIRST LAB  ·  PROPOSAL & ONBOARDING PLAN")
    canvas.drawRightString(PAGE_W - M, y + 2.2 * mm,
                           "Prepared for %s  ·  %s" % (PROSPECT["business"], PROSPECT["date"]))
    canvas.restoreState()


def banded(data, widths, head=True, zebra=True, extra=None):
    t = Table(data, colWidths=widths, repeatRows=1 if head else 0)
    cmds = [
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 3.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5),
        ("GRID", (0, 0), (-1, -1), 0.4, CLAY_EDGE),
    ]
    if head:
        cmds += [("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#f4e4d6")),
                 ("LINEBELOW", (0, 0), (-1, 0), 0.8, CLAY)]
    if zebra:
        for r in range(1 if head else 0, len(data)):
            if (r % 2) == (0 if head else 1):
                cmds.append(("BACKGROUND", (0, r), (-1, r), colors.HexColor("#fdfaf7")))
    if extra:
        cmds += extra
    t.setStyle(TableStyle(cmds))
    return t


def callout(title, body, bg=CLAY_LIGHT, edge=CLAY, title_color=CLAY_DARK):
    inner = [[Paragraph(title, st("cot", fontName="Helvetica-Bold", fontSize=6.6,
                                  leading=8.6, textColor=title_color))],
             [Paragraph(body, st("cob", fontSize=8.6, leading=12, textColor=BODY))]]
    t = Table(inner, colWidths=[PAGE_W - 2 * M - 8])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("LINEBEFORE", (0, 0), (0, -1), 3, edge),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (0, 0), 6),
        ("BOTTOMPADDING", (0, 0), (0, 0), 2),
        ("TOPPADDING", (0, 1), (0, 1), 0),
        ("BOTTOMPADDING", (0, 1), (0, 1), 6),
        ("BOX", (0, 0), (-1, -1), 0.4, CLAY_EDGE),
    ]))
    return t


def sec(title):
    return [Paragraph(title.upper(), S["h2"]),
            HRFlowable(width="100%", thickness=1.1, color=colors.HexColor("#e7d5c8"),
                       spaceBefore=0, spaceAfter=5)]


# ----------------------------------------------------------------------------
# Content
# ----------------------------------------------------------------------------
def build(path):
    doc = BaseDocTemplate(path, pagesize=A4,
                          leftMargin=M, rightMargin=M,
                          topMargin=M, bottomMargin=18 * mm,
                          title="Rank First Lab — Proposal & Onboarding Plan",
                          author="Ariful Hasan, Rank First Lab",
                          subject="Proposal, scope, pricing and onboarding plan")
    frame = Frame(M, 18 * mm, PAGE_W - 2 * M, PAGE_H - M - 18 * mm, id="f",
                  leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    doc.addPageTemplates([PageTemplate(id="p", frames=[frame],
                                       onPage=lambda c, d: (_footer(c, d), _header(c, d)))])

    F = []
    W = PAGE_W - 2 * M

    # ---------- Cover ----------
    head = Table([[Paragraph("RANK FIRST LAB", S["logo"]),
                   Paragraph("rankfirstlab.com<br/>hello@rankfirstlab.com<br/>"
                             "WhatsApp +880 1636-548638",
                             st("c", fontName="Helvetica", fontSize=6.8, leading=9.4,
                                textColor=MUTED, alignment=TA_RIGHT))]],
                 colWidths=[W * 0.6, W * 0.4])
    head.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "BOTTOM"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LINEBELOW", (0, 0), (-1, -1), 2.6, CLAY),
    ]))
    F += [head, Spacer(1, 14)]

    F.append(Paragraph("Proposal &amp; Onboarding Plan", S["h1"]))
    F.append(Paragraph(
        "Prepared for <b>%s</b> — %s  &nbsp;|&nbsp; %s  &nbsp;|&nbsp; "
        "Industry: %s  &nbsp;|&nbsp; Date: <b>%s</b>  &nbsp;|&nbsp; "
        "Prepared by Ariful Hasan, Founder"
        % (PROSPECT["business"], PROSPECT["owner"], PROSPECT["city"],
           PROSPECT["industry"], PROSPECT["date"]), S["h1sub"]))
    F.append(Spacer(1, 2))

    stats = [[Paragraph("OVERALL GRADE", S["th"]), Paragraph("LEAKS FOUND", S["th"]),
              Paragraph("EST. MONTHLY LEAK", S["th"]), Paragraph("DECISION WINDOW", S["th"])],
             [Paragraph("<b>______</b>", st("v", fontName="Times-Bold", fontSize=12, leading=14)),
              Paragraph("<b>%d</b>" % len(PROSPECT["leaks"]), st("v", fontName="Times-Bold", fontSize=12, leading=14)),
              Paragraph("<b>$ ______ /mo</b>", st("v", fontName="Times-Bold", fontSize=12, leading=14)),
              Paragraph("<b>14 days</b>", st("v", fontName="Times-Bold", fontSize=12, leading=14))]]
    tt = Table(stats, colWidths=[W / 4.0] * 4)
    tt.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#f4e4d6")),
        ("BACKGROUND", (0, 1), (-1, 1), CLAY_LIGHT),
        ("BOX", (0, 0), (-1, -1), 0.5, CLAY_EDGE),
        ("INNERGRID", (0, 0), (-1, -1), 0.4, CLAY_EDGE),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    F += [tt, Spacer(1, 12)]

    F.append(callout(
        "THE ONE-PARAGRAPH VERSION",
        "Your business is already good at the work — %s's reviews prove it. What is "
        "missing is the path between someone finding you and someone booking you. "
        "This proposal fixes that path first (14-day Pilot), then builds the asset "
        "that keeps it fixed (%s build). Both are fixed-price, both hand you full "
        "ownership, and neither locks you into a contract."
        % (PROSPECT["business"], PROSPECT["build_tier"])))
    F += [Spacer(1, 12)]

    F += sec("1 · What we found")
    F.append(Paragraph(
        "Three leaks, observed on your public presence on <b>%s</b>. Each one is "
        "checkable — open your own site or Google profile and follow the line. "
        "No invented numbers: the figures below are what the leak <i>costs in "
        "opportunity</i>, not a promise of what you will gain." % PROSPECT["date"],
        S["bodyj"]))
    F.append(Spacer(1, 6))

    rows = [[Paragraph("LEAK", S["th"]), Paragraph("WHAT IT IS", S["th"]),
             Paragraph("WHAT IT COSTS", S["th"])]]
    for i, (t, d) in enumerate(PROSPECT["leaks"], 1):
        rows.append([Paragraph("<b>%d. %s</b>" % (i, t), S["cellb"]),
                     Paragraph(d, S["cell"]),
                     Paragraph("$ ______", S["money"])])
    F.append(banded(rows, [W * 0.26, W * 0.56, W * 0.18]))
    F.append(Spacer(1, 3))
    F.append(Paragraph(
        "Cost estimates are labelled estimates, derived from your category's "
        "typical search volume in %s — not from your private analytics, which we "
        "have not seen. If we cannot defend a number, we remove it rather than "
        "inflate it." % PROSPECT["city"], S["tiny"]))

    F += [Spacer(1, 11)]

    F += sec("2 · The better solution (why this sequence)")
    why = [
        ("Most agencies sell a website.", "A website is a destination, not a route. "
         "If the route is broken, a prettier destination changes nothing."),
        ("We sell the route, then the destination.", "Pilot fixes the route "
         "(booking, Google, reviews) in 14 days. Build replaces the destination "
         "once the route is proven to convert."),
        ("Why this order, not the reverse.", "A build first means guessing what "
         "converts. Pilot first means the build is designed from measured demand — "
         "and you have already seen how we work before writing a large cheque."),
        ("Why fixed scope, not hourly.", "Hourly billing rewards slowness on both "
         "sides. Fixed scope means you know the number on day one and the "
         "deadline is ours, not yours."),
    ]
    t = Table([[Paragraph("<b>%s</b>" % a, S["cellb"]), Paragraph(b, S["cell"])]
               for a, b in why], colWidths=[W * 0.32, W * 0.68])
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LINEBEFORE", (0, 0), (0, -1), 2, CLAY),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("LINEBELOW", (0, 0), (-1, -2), 0.4, LINE),
    ]))
    F.append(t)
    F.append(Spacer(1, 8))
    F.append(callout(
        "THE COMPARISON, STATED PLAINLY",
        "A cheaper agency will quote you less for a website and hand you a file. "
        "A bigger agency will quote you more and hand you an account manager. We hand "
        "you a working route, the measured result, and every asset in your name — then "
        "stay on month-to-month only for as long as we keep earning it.",
        bg=GREEN_BG, edge=GREEN, title_color=GREEN))

    # ---------- Section 3: offer ----------
    F += [Spacer(1, 10)]
    F += sec("3 · The offer — two steps, fixed price")
    F.append(Paragraph(
        "Step 1 is deliberately small. It exists to remove the only question that "
        "matters at this stage: <i>can this person actually fix my problem?</i> "
        "Step 2 only happens if Step 1 earns it.", S["bodyj"]))
    F.append(Spacer(1, 6))

    tiers = [[Paragraph("STEP", S["th"]), Paragraph("WHAT YOU GET", S["th"]),
              Paragraph("TIMING", S["th"]), Paragraph("PRICE", S["th"])],
             [Paragraph("<b>1 · Pilot</b><br/><font size=6.6>FIX THE ROUTE</font>",
                        S["cellb"]),
              Paragraph("Booking path live · Google profile rebuilt · review request "
                        "flow · call tracking · 14-day results report, yours to keep",
                        S["cell"]),
              Paragraph("14 days", S["cell"]),
              Paragraph(PROSPECT["pilot_price"], S["money"])],
             [Paragraph("<b>2 · %s build</b><br/><font size=6.6>REPLACE THE ASSET</font>"
                        % PROSPECT["build_tier"], S["cellb"]),
              Paragraph("Fast site + %s service pages · schema · booking + forms · "
                        "tracking · 30-day hypercare" % PROSPECT["build_tier"].lower(),
                        S["cell"]),
              Paragraph("3–4 weeks", S["cell"]),
              Paragraph(PROSPECT["build_price"], S["money"])]]
    F.append(banded(tiers, [W * 0.20, W * 0.50, W * 0.14, W * 0.16]))
    F.append(Spacer(1, 4))
    F.append(Paragraph(
        "Pilot fee is <b>credited in full</b> toward the build if you continue within "
        "30 days — so if you proceed, the Pilot costs you nothing extra. "
        "Payment: Pilot 50%% to start / 50%% on delivery; Build 40%% / 40%% / 20%% at "
        "milestones. <b>Offer valid until %s.</b>" % PROSPECT["valid_until"], S["small"]))
    F.append(Spacer(1, 7))

    incl = [[Paragraph("INCLUDED", S["th"]), Paragraph("NOT INCLUDED (quoted separately, never smuggled in)", S["th"])]]
    incl.append([Paragraph(
        "Strategy, copy edits, technical work, Google profile, tracking setup, "
        "reporting, and my direct WhatsApp line for the duration.", S["cell"]),
        Paragraph("Ad spend, photography, brand/logo design, third-party licences, "
                  "pages beyond the agreed count, and anything outside the written "
                  "scope. New requests get a price before they get built.", S["cell"])])
    F.append(banded(incl, [W * 0.42, W * 0.58], zebra=False))

    # ---------- Section 4: onboarding ----------
    F += [Spacer(1, 10)]
    F += sec("4 · Onboarding — what happens the day you say yes")
    F.append(Paragraph(
        "This is the part most proposals hide. Here it is in full, because a client "
        "who knows the next 14 days in advance does not cancel in week one.", S["bodyj"]))
    F.append(Spacer(1, 6))

    steps = [
        ("DAY 0", "Signed agreement + invoice + access checklist. Ten minutes of "
                  "your time; nothing starts without it. Welcome message with the "
                  "calendar link and my WhatsApp."),
        ("DAY 1", "20-minute kickoff: confirm the three leaks, agree the single "
                  "metric that decides success, name your one point of contact."),
        ("DAY 3", "First visible win shipped — plus a 5-minute screen recording "
                  "showing exactly what changed. This is the trust moment."),
        ("DAY 7", "Check-in. Anything blocked gets unblocked; anything drifting "
                  "gets named early rather than at invoice time."),
        ("DAY 14", "Results review, baseline against now. Only here do we discuss "
                   "the build — after value is visible, not before."),
        ("DAY 45", "Hypercare ends. Weekly one-line updates stop; monthly reporting "
                   "starts. No surprise cliff."),
    ]
    step_rows = [[Paragraph(n, S["th"]), Paragraph(d, S["cell"])] for n, d in steps]
    t = Table(step_rows, colWidths=[W * 0.12, W * 0.88])
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("BACKGROUND", (0, 0), (0, -1), CLAY_LIGHT),
        ("TEXTCOLOR", (0, 0), (0, -1), CLAY_DARK),
        ("GRID", (0, 0), (-1, -1), 0.4, CLAY_EDGE),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 4.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4.5),
    ]))
    F.append(t)
    F += [Spacer(1, 7)]
    F.append(callout(
        "WHAT WE NEED FROM YOU (THE WHOLE LIST)",
        "Google profile and site access, ten minutes on day one, and a yes/no inside "
        "14 days when we show you the result. That is the entire ask. If a client "
        "cannot give those three things, we decline the project — the work fails "
        "otherwise, and we would rather lose the fee than the reputation."))

    # ---------- Section 5: risk ----------
    F += sec("5 · Risk, plainly")
    F.append(Paragraph(
        "Every real proposal has risk. Hiding it is how agencies get churned. "
        "Here is ours, on the table.", S["bodyj"]))
    F.append(Spacer(1, 5))
    risk = [[Paragraph("THE RISK", S["th"]), Paragraph("OUR ANSWER", S["th"]), Paragraph("WHO CARRIES IT", S["th"])],
            [Paragraph("It does not work.", S["cellb"]),
             Paragraph("You keep every fix and the report. No long contract, no "
                       "exit fee, no hostage assets.", S["cell"]),
             Paragraph("Shared — capped at the Pilot fee.", S["cell"])],
            [Paragraph("Results take longer than 14 days.", S["cellb"]),
             Paragraph("We say so at day 7 instead of at day 30, and extend the "
                       "Pilot at no charge if the delay is ours.", S["cell"]),
             Paragraph("Us.", S["cell"])],
            [Paragraph("I could do this myself.", S["cellb"]),
             Paragraph("You could, and we will happily hand over the playbook if you "
                       "decide to. Most owners bill their own hour higher than ours.",
                       S["cell"]),
             Paragraph("Your call.", S["cell"])],
            [Paragraph("Agency disappears.", S["cellb"]),
             Paragraph("You own the domain, hosting, content and analytics from day "
                       "one. Nothing lives only in our account.", S["cell"]),
             Paragraph("Nobody — it cannot happen.", S["cell"])]]
    F.append(banded(risk, [W * 0.24, W * 0.50, W * 0.26]))

    # ---------- Section 6: 90-day roadmap ----------
    F += [Spacer(1, 12)]
    F += sec("6 · The next 90 days, if we go all the way")
    F.append(Paragraph(
        "Same three leaks, same two steps — but here is the whole arc, so you can see "
        "where the money goes and when each thing stops needing attention. Weeks are "
        "realistic for one team running two to three builds a month; if your access "
        "or approvals slip, the dates move with them and we tell you the same week.",
        S["bodyj"]))
    F.append(Spacer(1, 6))

    road = [[Paragraph("WINDOW", S["th"]), Paragraph("WHAT SHIPS", S["th"]),
             Paragraph("WHAT YOU SEE / DECIDE", S["th"]), Paragraph("WHO OWNS IT", S["th"])],
            [Paragraph("<b>Week 1</b>", S["cellb"]),
             Paragraph("Booking path live · Google profile rebuilt · review ask flow "
                       "switched on · call tracking installed", S["cell"]),
             Paragraph("First visible win by day 3, recorded on video. You confirm the "
                       "one metric that decides success.", S["cell"]),
             Paragraph("Us — you watch.", S["cell"])],
            [Paragraph("<b>Week 2</b>", S["cellb"]),
             Paragraph("Pilot report: baseline vs now. Fixes hardened. Any second-order "
                       "leak found gets written down, not billed.", S["cell"]),
             Paragraph("<b>Decision point:</b> continue to build, pause, or stop. "
                       "Pilot fee credits against the build.", S["cell"]),
             Paragraph("You decide; we accept either answer.", S["cell"])],
            [Paragraph("<b>Weeks 3–6</b>", S["cellb"]),
             Paragraph("%s build: fast site, service pages, schema, booking, forms, "
                       "tracking, redirects from the old site." % PROSPECT["build_tier"],
                       S["cell"]),
             Paragraph("Wireframe day 3, design review day 7, launch by week 4–6. You "
                       "approve each stage before the next begins.", S["cell"]),
             Paragraph("Us, on a fixed deadline.", S["cell"])],
            [Paragraph("<b>Weeks 7–12</b>", S["cellb"]),
             Paragraph("Hypercare: weekly one-line status, monthly scorecard, content "
                       "and review cadence holding the gains.", S["cell"]),
             Paragraph("Month-3 scorecard. Only now do we talk about a retainer — or "
                       "about you running it yourself.", S["cell"]),
             Paragraph("Shared; you own every asset either way.", S["cell"])]]
    F.append(banded(road, [W * 0.13, W * 0.40, W * 0.33, W * 0.14]))
    F += [Spacer(1, 7)]
    F.append(callout(
        "WHY WE PUBLISH THE WHOLE 90 DAYS UP FRONT",
        "Because a proposal that only describes week one is a sales document. A proposal "
        "that describes week twelve is a plan you can hold us to. If this sequence looks "
        "wrong for your business, say so before we start — changing it now is free.",
        bg=GREEN_BG, edge=GREEN, title_color=GREEN))

    # ---------- Section 7: acceptance ----------
    F += [Spacer(1, 12)]
    F += sec("7 · If you want to proceed")
    F.append(Paragraph(
        "Reply <b>YES</b> to this document and we begin the same working day: the "
        "agreement and first invoice arrive together, the access checklist follows, "
        "and the kickoff is booked inside 48 hours. If the answer is <b>later</b>, "
        "tell me the month and I will hold nothing against you. If the answer is "
        "<b>no</b>, say so plainly and I will close the file cleanly — no drip emails.",
        S["bodyj"]))
    F += [Spacer(1, 10)]

    block = []
    sig = Table([[Paragraph(
        "Accepted for %s<br/><br/>"
        "Name: ______________________________<br/><br/>"
        "Signature: ___________________________<br/><br/>"
        "Date: _______________________________" % PROSPECT["business"], S["sign"]),
        Paragraph(
        "For Rank First Lab<br/><br/>"
        "Ariful Hasan, Founder<br/><br/>"
        "<i>Signature:</i> ____________________<br/><br/>"
        "Date: %s" % PROSPECT["date"], S["sign"])]],
        colWidths=[W * 0.5, W * 0.5])
    sig.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
    ]))
    block.append(sig)
    block.append(Spacer(1, 12))
    block.append(HRFlowable(width="100%", thickness=0.6, color=LINE, spaceAfter=5))
    block.append(Paragraph(
        "Rank First Lab · rankfirstlab.com · hello@rankfirstlab.com · "
        "WhatsApp +880 1636-548638 · [POSTAL ADDRESS REQUIRED BY CAN-SPAM — ADD BEFORE SENDING]<br/>"
        "This document is a proposal, not a contract; the signed agreement governs. "
        "Process guarantees only. Prices held until %s. If you received this without "
        "asking for it, reply STOP and you will not hear from us again."
        % PROSPECT["valid_until"], S["tiny"]))
    F.append(KeepTogether(block))

    doc.build(F)
    return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/user/skills/rank-first-lab-proposal-pack.pdf"
    p = build(out)
    print("built:", p)
