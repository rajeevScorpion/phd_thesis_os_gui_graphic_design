---
status: proposed plan; needs Rajeev's decision before any result is reported (method change)
created: 2026-12-01
authority: accepted proposal RO1/RO2, RQ1.1, RQ2, RQ2.1; DEC-020, DEC-021, DEC-026; insight INS-0001 (accepted hypothesis, no evidence)
---

# Application lane: plan

## Purpose

INS-0001 proposes that applications carry the operating system's visual grammar to users, and that this exposure helps carry screen visual language into everyday artefacts. The app lane tests one link in that chain: **does the visual treatment of widely used applications change with, before or after the Windows shell, and does pack-series change sit closer in time to app change than to shell change?** It is a supplementary mediating lane under RO2 (RQ2, RQ2.1). It does not replace the Windows lane, and it cannot show that people's taste changed. Survey and interview strands would have to supply that.

## Units

- **App version**: one application, one major release, one default main window, dated by general availability. Coded on `04_assets/visual_references/ch04_structured_codebook.md` (GUI coding region: main window frame, toolbar or ribbon, one icon set at default size, the app's own logo or wordmark).
- **App series**: two or more major versions of the same application. `series_id` = `APP-<name>`; lane = `app`.

## Sample frame (target 10 to 12 series, about 45 to 60 versions)

Selection rule: applications with mass reach in their period, version history documented by the publisher, and screenshots datable to a release. Desktop applications from 1998, mobile from 2007. At least three series with visible Indian reach (usage, not origin).

| Group | Candidate series | Approx. versions in range |
|---|---|---|
| Office suite | Microsoft Office (97, 2000, XP, 2003, 2007, 2010, 2013, 2016, 2019, 365 2021+) | 9 to 10 |
| Browser | Internet Explorer 4 to 11 then Edge; Firefox 1 to Australis (2014) to Proton (2021); Chrome 1 (2008) to Material refresh (2018) to 2023 refresh | 4 to 6 each |
| Media | Windows Media Player 6 to 12; iTunes 1 to 12 (Windows) | 5 to 6 each |
| Messaging | Yahoo Messenger or MSN/Windows Live Messenger (desktop, to 2013); WhatsApp (Android, 2010 to 2025) | 4 to 6 each |
| Mobile platforms' first-party apps | Android Gmail or Phone app across Holo (2011) and Material (2014); iOS Mail across iOS 6/7 | 3 to 4 each |
| Indian reach | Paytm or another high-reach Indian app (Android, via Play listing captures) | 3 to 5 |

Final selection waits for source checks; a series without dated, publisher-traceable screenshots is dropped, not filled from fan sites.

## Sources and dating

1. Publisher release notes, press releases and support pages (English) for release dates and default appearance.
2. Wayback captures of the publisher's product page for screenshots (same CDX method as the pack series; date basis "in market by").
3. Play Store and App Store listing screenshots via Wayback for mobile apps.
4. Concept, mock-up or fan-made screenshots are excluded. English or Hindi sources only (DEC-015). Images stay local (DEC-019).

## Coding and blinding

- Same variables as packs and the Windows lane; depth and planarity indices computed identically.
- Coders work from shuffled, date-free copies; second coder on 20 per cent (shared reliability pool with the pack series).
- Known circularity: apps built on the OS toolkit match the OS by construction. Code and report **app-owned surfaces** (logo, splash, toolbar icons, branded panels) separately from **toolkit chrome** (title bar, standard controls), using a `surface` field (`own` / `toolkit`). Only `own` surfaces count as evidence that the app layer carried the treatment rather than inheriting it.

## Analysis (extends `ch04_correlation_analysis.py`, lane `app`)

1. Year-level app mean depth index (versions in use by year, as for packs).
2. Spearman rho, levels and first differences: app vs Windows; pack vs app; pack vs Windows (already computed). Report all three.
3. Event timing: first depth-reducing redesign (drop of two or more) per app series; position against Windows 8 (2012), iOS 7 (2013) and Material Design (2014).
4. Ordering test: for series pairs with both events, is the app event between the shell event and the pack event more often than chance? Descriptive counts first; no test until at least ten triples exist.
5. Rivals as for packs: mobile platform guidelines, web design trends, brand design systems, e-commerce thumbnails.

## What the lane can and cannot show

- Can show: whether app surfaces changed in step with the shell; whether pack change sits nearer in time to app change.
- Cannot show: exposure effects on taste or on designers' choices. Timing alone is sequence, not mediation. Documentary statements (designers or brand teams citing apps or screens) and the survey and interview strands are needed to lift any series above co-occurrence.

## Decision needed (before reporting)

Record as a decision: adding app and mobile lanes as a mediating layer under RO2, within the locked objectives and questions. Until that decision exists, app-lane codes are exploratory and are not reported in chapters.

## Order of work

1. Rajeev decides whether to adopt the lane and confirms the series list.
2. Source and date check per series (Sonnet subagent, read-heavy; verified in the main session).
3. Collection via Wayback CDX into `incoming_unregistered/applane_<date>/` with manifest and hashes.
4. Register (inventory, SRC, VIS), blind-code, double-code 20 per cent.
5. Extend the analysis script with lane `app` and the ordering test; selftest first.
