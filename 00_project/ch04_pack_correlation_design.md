---
status: adopted analysis design (DEC-026); pilot pending data
created: 2026-12-01
authority: accepted proposal RO1/RQ1.1/RQ1.2; DEC-020, DEC-021, DEC-025, DEC-026
---

# Packaging surface graphics as a longitudinal test of GUI correlation

## Why packaging

A product pack is redesigned at datable moments, sold at scale and seen daily, and its front face carries typography, composition, colour and graphic devices that a brand chooses deliberately. Successive versions of the same pack hold the product, brand and audience roughly constant, so a change in surface graphics between versions is a design decision that can be dated. This makes brand pack series the strongest available non-digital evidence for testing whether visual treatments change in step with Windows GUI changes (RQ1.1) and whether the XP to Windows 8 transition coincides with a change in visual hierarchy (RQ1.2).

## Units

- **Pack version**: one brand, one product line, one front-face design, with an in-market date range. Start date evidence ranks: (1) brand or studio statement of launch date; (2) dated trade-press report of the redesign; (3) dated photograph showing the pack on sale (gives "in market by"). End date is the next version's start date where known.
- **Brand series**: two or more versions of the same product line. Target 30 to 40 series, at least 12 Indian, spanning at least two of the windows 1998–2005, 2006–2011, 2012–2018, 2019–2025. Mass-market food, beverage, personal care and household goods first; mix Indian and international; no more than two series per parent company.
- **GUI version**: one Windows release's default shell (Windows 98, 2000/Me, XP 2001, Vista 2007, 7 2009, 8 2012, 8.1 2013, 10 2015, 11 2021), coded from Microsoft documentation and dated screenshots. Rival interface timelines coded the same way as controls: Mac OS X Aqua 2001, iOS 7 2013, Material Design 2014, macOS Big Sur 2020.

## Variables (coded identically for packs and GUI where applicable)

Depth and material: specular gloss or highlight; gradient fills on marks or panels; drop shadow, bevel or emboss on type or marks; simulated three-dimensional rendering of logo or wordmark; translucency or glass effect.
Planarity: flat solid colour as dominant treatment; monoline or outline pictograms; geometric simplified marks.
Typography: primary type class (serif, sans, script, display); weight of primary type; case of wordmark (upper, title, lower); number of distinct type styles on the face; number of text groupings.
Composition: axial/centred versus asymmetric or grid layout; number of hierarchy levels; approximate share of face left as open background (ordinal: low, medium, high); rounded-corner containers.
Imagery and devices: photographic product image; illustration; bursts, ribbons, banners or swooshes; colour count (ordinal).

Each variable is coded present, absent, unclear or not applicable. Codes are recorded per version in a structured CSV, never inferred from below-threshold images. A double-coded subset (at least 20 per cent of versions) supports Krippendorff's alpha.

## Analysis

1. **Indices**: depth-cue index (count of five depth variables) and planarity index per pack version and per GUI version.
2. **Time series**: for each year 1998–2025, mean depth-cue index of pack versions in market that year, plotted against the Windows step series and the rival interface series.
3. **Association**: Spearman correlation between year-level pack and GUI indices; because both may trend for shared reasons, also test first differences (change against change).
4. **Event timing (lead-lag)**: for each brand series, the date of the first redesign that reduces the depth-cue index by two or more. Compare the distribution of these dates with Windows 8 (2012), iOS 7 (2013) and Material Design (2014): proportion before, within two years after, and later; Fisher's exact test against the 2006–2011 baseline rate of depth-reducing redesigns.
5. **Typography and composition**: change in sans-serif share, case, type-style count and hierarchy levels across the same intervals, reported descriptively with exact counts.
6. **Rivals tested, not assumed away**: mobile interface timelines (iOS 7, Material); e-commerce thumbnail legibility (post-2015); print and finishing technology; regulatory front-of-pack labelling in India; parent-company design systems; studio-specific style. Each is recorded per redesign where the source states a reason.
7. **Documentary pathway**: brand, studio or trade-press statements that cite interface, digital or screen considerations are recorded verbatim with page and date; these lift a series from co-occurrence to documented pathway on the evidence ladder.

## Reporting rule

Report the indices, test statistics, denominators and exceptions as found, including null or contrary results. Correlation and timing are reported as association and sequence; influence is claimed only where a documentary pathway exists, per the evidence ladder.
