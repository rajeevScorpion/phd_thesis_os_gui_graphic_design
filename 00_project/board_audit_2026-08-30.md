---
status: operational audit
date: 2026-08-30
scope: read-only audit of the existing Excalidraw board
authority: working record; not research findings
---

# Excalidraw board audit and restructuring plan

## Audit boundary

This is a structural and evidence-control audit of `04_assets/boards/phd_research_work.excalidraw`. It does not verify or reject the historical assertions on the board, and it does not replace the source register, visual-reference matrix or evidence-gap protocol.

## Current structure

- The board parses as Excalidraw v2 JSON with **129 elements**: 128 text elements and one image.
- Its content extends from approximately `y=609` to `y=8,439`, producing a long vertical Windows-focused narrative.
- It contains useful seeds: a Windows 98–11 chronology, visual-examination parameters, design references and an OS-version list.
- It does not yet represent the planned six time bands × five non-digital media categories as compact comparative cards.
- macOS comparators, the separate web/interactive comparator, `VIS-####` identities, visual provenance, rights status, evidence level and rival explanations are not systematically visible on the board.

## Evidence-control issues

The current “Impact on Graphic Design Trends” text frequently uses causal or near-causal language, including “influenced”, “inspired”, “revolutionized”, “mirrored” and “catalyzed”. These assertions must be retained only as **candidate hypotheses** until source-grounded analysis establishes the relevant evidence-ladder level. They must not be transferred into thesis prose as findings.

The source matrix already supplies the safer framing: the 30 anchors are candidate planning references, level 0–1 unless stronger pathway/mechanism evidence is assembled, and each needs a rival explanation. The matrix and registers remain authoritative for citations and provenance.

## Recommended target layout

Arrange the board as a vertically stacked set of compact time-band sections rather than one wide table:

1. **Orientation strip:** study-object definition, evidence-ladder reminder, controlled codebook legend and a “planning, not findings” notice.
2. **Six time-band sections:** 1998–2000 through 2021–25. Each section has one compact GUI comparator strip (Windows core plus macOS comparator) followed by five equal-width cards: branding, editorial/print, advertising/campaign art, packaging and environmental graphics.
3. **Card content:** `VIS-####`, date/category, thumbnail or visual placeholder, artefact/creator, a short visual-code signature, GUI comparison hypothesis, current evidence level, one rival explanation and compact source/rights status.
4. **Separate comparator lane:** web/interactive references, clearly labelled as RQ1.1 digital-comparator evidence rather than part of the RQ1 non-digital count.
5. **Methods/analysis zone:** preserve the useful examination parameters but relabel them to match the formal codebook; add a place for coding decisions, reliability and negative/deviant cases.
6. **Archived original zone:** preserve existing board text in a clearly labelled “pre-audit working notes” frame rather than deleting it. Mark unsupported claims `[VERIFY]` or rephrase them as hypotheses when migrated.

## Safe migration sequence

1. Rajeev closes or pauses saving the board and confirms it is safe to edit.
2. Create a dated backup in `99_archive/board_backups/` and validate the backup JSON.
3. Create the target section frames and orientation strip without deleting existing elements.
4. Add only the 30 matrix candidates as compact planning cards, preserving `VIS-####` IDs and current evidence/source notes.
5. Move or duplicate the current historical text into the archived original zone; do not silently upgrade its claims.
6. Validate JSON, inspect the board in Excalidraw, confirm element/source preservation, update the registers and commit a focused checkpoint.

## Decision required before board writing

Rajeev must confirm that the board is closed or saving is paused. No board edit, backup or element movement has occurred during this audit.
