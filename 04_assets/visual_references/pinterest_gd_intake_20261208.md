# Pinterest graphic-design intake, 8 December 2026 (DEC-028)

Collected through the researcher's logged-in Pinterest in Chrome: 30 searches by decade and artefact type, India first (listed in `pins_metadata.json`): film posters, print advertisements, magazine covers, logo evolution and redesigns, signage and billboards, plus six global style-period searches (1990s posters, Y2K, skeuomorphic advertising, flat design, glassmorphism, neubrutalism). 1,500 pins; 1,035 unique images of at least 500 x 400 px downloaded to the local-only folder `incoming_unregistered/pinterest_gd_20261208/` (`pins_manifest.csv`: pin URL, image URL, query, title, description, outbound link, pin creation date, SHA-256). Local IDs are `GD-0001` to `GD-1035` (prefix chosen to avoid clashing with the packaging intake's `PN-` IDs). Pin creation dates are posting dates, not artefact dates. 12 HEIC files are kept with Pinterest's 736 px JPEG copy beside each (`_736x.jpg`); the same fix was applied to the 14 HEIC files of the 1 December packaging intake.

## First-sort review

Two Sonnet reviewers on 20-image contact sheets with pin text (`review_a.csv` GD-0001 to GD-0520; `review_b.csv` GD-0521 to GD-1035), with one written keep rule applied mechanically (real artefact or dated evolution set, legible, not concept). Fields: kind, india, artefact_lang, year_estimate, year_basis, year_cue, is_concept, gui_cues, merit, keep, plus `year_check` added in the main session:

- `compilation_unverified`: stated years on redrawn logo-evolution or before-after charts (the compiler's claim, not a dated original);
- `recall_unverified`: context-cue years from the reviewer's own knowledge (film release, product model, event);
- `printed_or_stated`: year printed on the artefact or stated in the pin text.

Totals across 1,035: keep y 603; concept or pastiche y 421, unclear 52. Most of the six global style-period searches returned modern pastiche and templates (concept, keep n).

Kept (603), by kind: print_ad 139, signage 113, editorial_cover 105, film_poster 75, logo_evolution 44, billboard 27, other_poster 26, other_graphic 24, identity 24, packaging 14, ui_or_web 6, logo_before_after 6. India: y 462, n 132, unclear 9. Year basis: appearance_only 301, source_stated 170, context_cue 132. Year check: printed_or_stated 124, recall_unverified 132, compilation_unverified 46. Artefact text includes Bengali, Tamil, Telugu, Gujarati and Urdu as well as English and Hindi; artefacts in any Indian language are eligible (DEC-030); DEC-015 still governs source pages.

Visible GUI-related cues among kept items (first-sort, one reviewer per item, not coded): flat colour fields 348, drop shadow 169, gradient 122, none 119, icon-style pictograms 74, gloss highlight 68, bevel/emboss 23, reflection 13, glass/translucency 11. These are descriptive tallies of a convenience collection, not prevalence estimates and not tests.

## Main-session checks

- Spot-checked sheets 20, 23 and 27 against both reviewers' rows; kinds, India flags, concept flags and printed years matched the images.
- GD-0708 and GD-0729: replica railway-station signs sold as decor; the 2024 date is a listing date. Reclassified as concept, keep n.
- Duplicates: 14 repins of the same artefact recorded in `duplicates.csv` (13 by perceptual hash, checked by eye; one reviewer-noted). Images are kept; plates and counts of shown items exclude them. Hash matching misses cropped repins, so some near-duplicates may remain. Four hash matches were real variants (colourways, campaign series) and are not duplicates.
- GD-0540 (Google logos to 2110) is speculative and excluded; GD-0453 ("Amul logo story") is flagged as likely AI-generated.

## Overview plates (prototype)

`build_corpus_plates.py` renders bento overview plates per artefact type, one band per decade (logo sets in one band), sized for an A4 portrait Word page (16 x 22 cm at 300 dpi), paginated, with no internal IDs (DEC-022) and a caption text file with computed counts. Large tiles: year printed, stated or given by a specific context cue; small tiles: appearance estimate. Output is local-only in `figures/corpus_plates/` (26 pages, 589 items after duplicate removal). Rajeev chose artefact type by decade as the grouping. Thesis use requires the caption to state the review stage (screened, not coded). Reproduction is permitted under DEC-029 (public sources, non-commercial academic use).

## Items flagged as most valuable by the reviewers (to verify)

| Local ID | What | Year basis |
|---|---|---|
| GD-0450 | Zee TV logo 1992 to 2025: chrome 3D, glass, flat | compilation, unverified |
| GD-0474 | Mirinda logo, 12 stages 1959 to 2017 | compilation, unverified |
| GD-0463, 0445, 0443 | RCB, Mumbai Indians, Rajasthan Royals crests, glossy to flat (2008 onwards) | compilation, unverified |
| GD-0444, 0458 | Indian Airlines marks 1953 to 2011; logo construction grid | compilation; recall (1973, designer attribution unverified) |
| GD-0538, 0560, 0548, 0541 | Google G, Chrome, Apple logo sequences with printed years | compilation, unverified |
| GD-0537 | Spanish chart: Apple, Windows, Pepsi, Movistar logos by era, skeuomorphic to flat | compilation, unverified |
| GD-0374, 0373 | Filmfare covers, May 2007 and Annual 2000: gradient and chrome type | printed |
| GD-0345, 0348 | India Today covers, 2018 and 2013: flat editorial | printed |
| GD-0856, 0880 | iMac G3 and iBook advertisements, translucent shells (1998 to 1999) | recall; printed (Macworld New York 99) |
| GD-0867 | iOS 7 icon before/after (2013) | recall |
| GD-0098, 0283, 0291 | Maya Bazar poster (printed 1957); telephone ad (1937); Sunlight calendar (1936) | printed |
| GD-0522 | Asia '72 Indian stamp, flat pictogram | printed |
| GD-0737 | Hand-painted Hindi film hoardings, c. 1995 to 1996 by film titles | recall |

## Batch 2: gap filling, 8 December 2026

Rajeev chose to fill artefact gaps before the UI lane. 32 Pinterest searches (2010s and 2020s print ads and magazine covers, dated street signage, TV channel idents, Indian packaging after 2010) gave 1,038 new unique images, skipping any image or pin already in the two earlier Pinterest intakes: `incoming_unregistered/pinterest_gd2_20261208/`, IDs `GD-1036` to `GD-2073`, same manifest, review fields and `year_check` flags; 10 HEIC files have 736 px JPEG copies. Reviewers added `tv_graphic` as a kind.

Kept 843 (editorial_cover 401, signage 122, packaging 112, print_ad 69, identity 53, tv_graphic 53, smaller groups 33). Year check among kept: printed_or_stated 371, recall_unverified 84, compilation_unverified 5, appearance only 383. Four duplicates recorded in `duplicates.csv`, one of them across batches. Reviewer B's rows for the Zee TV sheet were checked against the images. Studio and portfolio packaging is mostly concept or unclear, and Indian news-channel thumbnails built from stock templates are concept. Batch 1 and 2 plates are built together (`<first intake>_combined_*`): 1,433 items shown on 50 A4 pages; magazine covers alone take 19 pages, so the thesis needs a per-decade selection in the chapter and the full set in an appendix.
