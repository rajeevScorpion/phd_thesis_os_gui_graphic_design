---
status: living record; source for the Chapter 4 methods section (and the methodology summary in Chapter 1)
started: 2026-12-08
authority: accepted proposal RO1, RO2, RQ1.1, RQ2, RQ2.1; DEC-020, DEC-021, DEC-025 to DEC-032
rule: "Contribution (intended)" states what a component is designed to make possible. "Contribution (observed)" is filled only when an analysis has actually shown something, with the result record named. Never move text from intended to observed without a result.
---

# Chapter 4 methods development log

How the cross-media method has developed, component by component, with the reason each part was added and what it is meant to contribute. Each entry is written so it can be turned into thesis methods prose (with the reader-facing rule of DEC-022: no internal IDs or file paths in the thesis).

## Overview: how the method has evolved

1. **Case and decade pilots (Nov 2026).** Small, officially sourced samples coded by hand. Strong provenance, but too thin to show change over time (correlation run 1 on 99 coded units was a null pilot).
2. **Image-led collection (DEC-027, DEC-028, 1 Dec 2026).** The researcher judged official-site, brand-by-brand collection too thin and moved to broad, image-led collection from catalogue platforms, accepting approximate dates but grading how each date is known.
3. **Year-wise archive by artefact type (8 Dec 2026).** Systematic searches by decade and type, India first, at a scale that lets change across decades be seen.
4. **Date-anchored media (8 Dec 2026).** Sports broadcast graphics and archived websites were added because their dates are fixed by the event or the archive, which the correlation tests need.
5. **Interface lane re-scoped to websites and apps (8 Dec 2026).** The Windows shell analysis is complete; the comparison side of the correlation now uses the interfaces people met daily: websites and popular mobile applications.
6. **Concept work as its own stratum (DEC-032).** Unconstrained design exploration is analysed separately from published artefacts.

## Components

### M1. Image-led collection from catalogue platforms

- **What.** Artefact images collected from Pinterest through the researcher's logged-in browser (primary), Google Images, and archive sources, with a manifest per batch (search query, source URL, page or pin text, image hash).
- **Why included.** Official archives cover few brands and few years; catalogue platforms aggregate collectors', designers' and archivists' uploads across decades and regions, including Indian vernacular material that official sources omit (DEC-027, DEC-028).
- **How.** Searches by decade, artefact type and place; images at least 500 x 400 px; originals downloaded locally (DEC-019), never deleted; source links kept for citation.
- **Contribution (intended).** Breadth across decades and media sufficient to observe change over time, India first, with every image traceable to where it was found.
- **Limits and safeguards.** Platform search ranking is not a sample frame: results over-represent what is popular, nostalgic or recently re-posted. Collection is therefore described as purposive and platform-mediated, never as representative. Posting dates are not artefact dates (see M4).

### M2. Search design by decade and artefact type

- **What.** Fixed search lists by decade and type: film posters, print advertisements, magazine covers, logo evolution and redesigns, identities, signage and billboards, packaging, television graphics; India first, then global comparison searches. Each batch records its search list.
- **Why included.** Fixed, recorded searches make the collection repeatable and expose gaps (for example, the first batch had few 2010s and 2020s items; a gap-filling batch was run).
- **Contribution (intended).** Coverage by decade and type that can be shown and audited (see M6).
- **Limits.** Search words shape results; global style-period searches (for example "Y2K poster") returned mostly modern pastiche, which is now handled by M10 rather than discarded.

### M3. First-sort screening with a fixed keep rule

- **What.** Contact sheets of 16 to 20 images with their source text, screened by two AI-assisted reviewers (each sheet seen by one), recording kind, India, language, year estimate and basis, concept flag, visible interface-related cues and a keep decision.
- **Why included.** Thousands of images cannot be hand-coded at once; a first sort separates usable artefacts from irrelevant or illegible ones and records visible cues for later sampling.
- **How.** One written keep rule applied mechanically (real artefact or dated evolution set, legible, relevant). The rule was fixed after the first Pinterest intake, where two reviewers applied different strictness. The main session spot-checks sheets against rows and corrects errors (corrections listed in each intake summary).
- **Contribution (intended).** A screened pool from which coded samples are drawn, with screening reasons recorded.
- **Limits and safeguards.** First-sort cues are descriptive tallies by one reviewer per item, not coding and not prevalence estimates; no correlation is run on first-sort cues. Formal coding uses the structured codebook with a human second coder (pending). AI-assisted screening must be disclosed under the institution's rules.

### M4. Grading how each date is known

- **What.** Every item records `year_basis` (source_stated, context_cue, appearance_only) and a `year_check` flag: printed_or_stated; recall_unverified (a reviewer's identification of a film, match, product or issue); compilation_unverified (redrawn evolution charts and fan compilations).
- **Why included.** The research question is about timing. A correlation built on style-guessed dates would be circular, because the style being tested would also be the dating evidence.
- **How.** Only source-stated and verified context-cue dates enter correlation tests (DEC-027). Compilations are traced to dated originals before use; timeline infographics are unverified until traced (DEC-028).
- **Contribution (intended).** A dated subset strong enough for timing tests, and an explicit count of how much of the collection is dated at each level.
- **Limits.** Recall-based cues need checking; compilations may be redrawn or misdated (one AI-generated pack timeline was found and excluded).

### M5. Duplicate control

- **What.** Perceptual-hash matching within and across batches, every match checked by eye; reviewer-noted duplicates added; recorded in `duplicates.csv`, images kept.
- **Why included.** Re-posts of one artefact would inflate counts and give one design undue weight.
- **Limits.** Cropped or recoloured re-posts can escape hashing; captions say some may remain. Colourway variants and campaign series are treated as distinct artefacts.

### M6. Overview plates of the screened collection

- **What.** Bento plates by artefact type and decade, sized for A4, large tiles for dated items and small tiles for appearance-dated items, captions computed from the records.
- **Why included.** Researcher's proposal (8 Dec 2026): reviewers should see the scale and coverage of the visual work. Plates also expose coverage gaps by decade.
- **Contribution (intended).** Transparency of corpus scale and dating quality; a visual audit trail. Reproduction permitted under DEC-029.
- **Limits.** Plates show screened, not coded, material; captions state the stage. Long types need a per-decade selection in the chapter and the full set in an appendix.

### M7. Sports broadcast graphics as the television lane

- **What.** Score bugs, scorecards, lower thirds, compiled graphics-evolution sets and event identities for cricket (India first), Olympics, Commonwealth Games and FIFA World Cups, 1990s to 2024.
- **Why included.** Researcher's proposal (8 Dec 2026). Broadcast graphics are mass-viewed screen graphics outside the OS, and each frame is tied to a dated event, which gives strong dating; cricket gives a long Indian series.
- **Contribution (intended).** A dated screen-media series between the OS interface and print artefacts, allowing comparison of when gloss, bevel and flat treatments appear on television relative to interfaces and print.
- **Limits.** Image search favours logos and photos over broadcast frames; the 2000s single-frame record is thin and rests on compilations, which must be traced to match footage.

### M8. Archived websites as dated interface evidence

- **What.** Homepage captures from the Internet Archive's Wayback Machine for Indian and global high-reach sites (news, commerce, travel, banking, search, social), about every two years from 1997 to 2025, rendered at a fixed window size; each capture records the archive timestamp.
- **Why included.** The interface side of the correlation must be what people saw daily; websites are the largest such surface, and archive timestamps give exact dates.
- **Contribution (intended).** A precisely dated web-interface series for timing comparison with print, packaging and broadcast series.
- **Limits.** Archived pages can miss images, scripts or stylesheets, so a capture can look plainer than the live page did; failed renders are recorded, and captures are compared only on elements that rendered. Homepages represent the site's public face, not every page.

### M9. Mobile application interfaces

- **What.** Screenshots of shipped mobile apps (Indian and global, high reach) and compiled version histories, collected from Pinterest and image search, with app, platform and version or date cue.
- **Why included.** From about 2008, most everyday screen use in India moved to phones; apps carry platform styles (iOS skeuomorphism, Holo, Material, flat) to mass audiences. This adopts the purpose of the earlier app-lane plan (`ch04_app_lane_plan.md`) with websites and apps replacing desktop applications as the main interface lane.
- **Contribution (intended).** An app-interface series to test whether print and broadcast changes sit closer in time to app changes than to OS changes.
- **Limits.** Apps are not archived like websites; dating depends on visible version chrome or stated dates, and many images online are concept redesigns (handled by M10).

### M10. Concept and exploratory work as a separate stratum (DEC-032)

- **What.** Student, portfolio, Behance and Dribbble work, redesign proposals and self-initiated pieces, kept as "exploratory practice", subtyped (human concept, retro pastiche, template, AI) with platform recorded.
- **Why included.** Researcher's reasoning (8 Dec 2026): a concept was designed at a time and drew on something; free of client constraints, concept work may show adoption earlier or more openly than commercial artefacts.
- **How.** Dated by creation or posting date, never by imitated style; AI-generated images excluded; analysed separately and then compared with published artefacts.
- **Contribution (intended).** Tests the hypothesis that exploratory practice leads commercial practice in taking up interface styles (hypothesis, no evidence yet), and gives a rival-explanation check (platform trend effects).
- **Limits.** Posting dates are upper bounds; platform aesthetics may drive concept styles independently of interfaces.

### M11. Interface reference context (operating systems)

- **What.** OS screenshots (Windows, macOS, mobile OS) from Wikipedia articles and image search, retained as dated context.
- **Why included.** The Windows shell analysis is complete (Chapter 3 and earlier Chapter 4 work); OS images now anchor the timeline of platform style changes that websites and apps inherit.
- **Limits.** Not the correlation series; used for period markers only.

### M12. Scope conditions

- **Language (DEC-015 as amended by DEC-031, DEC-030).** Searches are deliberately in English and Hindi; artefacts and sources in other languages that appear in relevant searches may be used.
- **Reproduction (DEC-029).** Public-source artefact images may be reproduced in the thesis (non-commercial, academic); provenance and citation recorded for each.
- **Local images (DEC-019).** Images stay local with checksum backups; records and scripts are versioned.

## Open method decisions

- Human second coder for the structured coding (inter-rater check).
- Sample rule for drawing coded items from the screened pool per decade and type.
- Matching rule between series (artefact type to interface type) and the timing tests to be run; extends `ch04_pack_correlation_design.md`.
- Reconciliation of decade targets (DEC-020) with the platform-mediated pool.
