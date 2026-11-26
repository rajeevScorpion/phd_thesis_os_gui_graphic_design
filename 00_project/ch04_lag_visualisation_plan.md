---
status: proposed analysis and figure plan; not results
updated: 2026-11-26
scope: Chapter 4, with possible later use in Chapter 6
---

# Chapter 4: comparing visual features and time gaps

Rajeev wants graphs showing how visual features in OS GUIs and collected graphic artefacts relate across time, including a test of his expectation that the gap between appearances may be shrinking. The expectation is a hypothesis for this thesis, not a graph to be drawn in advance as a finding. RO1 and RQ1.1 motivate the historical comparison; RO2 and RQ2 motivate investigating whether there is evidence of movement in either direction.

## Relation to the researcher's paper

Rajeev identified *From Mimicry to Merger* (SRC-0015) as the relevant published paper. The author-supplied manuscript describes a qualitative, four-phase account of print-to-digital influence, digital minimalism, digital-to-print influence and later convergence. Its limitations explicitly state that the study does not quantitatively measure the reported broad patterns. The supplied text does not establish a numerical series of decreasing lags. The paper provides the historical framing and testable propositions, not a ready-made lag dataset for this chapter. Rajeev reports that the paper is published; its final publication details and the relationship of the supplied manuscript to the published version still need to be linked. The paper's original artefact register and coding records have not been located in this repository.

## What a time gap means

For a pre-specified feature and a documented OS GUI example, compare its date with the date of a recorded graphic artefact that is coded for that feature. The initial measure is the **signed time difference between the selected dated appearances**, not proof of when a feature originated or when a designer adopted it:

`signed gap = graphic artefact date − selected GUI appearance date`

A positive value means the graphic artefact is later than that comparator; a negative value means it is earlier; zero means the dates coincide at the available precision. Keep all signs, counterexamples, non-matches and undated cases visible. The OS release date is a comparator anchor, not automatically the feature's invention, first use, or date of designer exposure. A previously known graphic convention or another platform may precede that release.

Where dates are ranges, preserve the ranges. If the graphic date is from A1 to A2 and the GUI date from G1 to G2, the possible gap spans A1−G2 through A2−G1. A year-only date is an interval, not an invented exact day. If date precision or source evidence does not permit a meaningful gap, record the timing as unknown instead of inserting zero.

Whether a measured difference represents a **propagation delay** is a separate interpretation that needs an identifiable pathway, such as dated design documents, credits or designer testimony, together with attention to rival explanations. For possible graphic-to-GUI cases, preserve the same signed definition and assess the reverse direction using its own evidence. Do not force every case into a GUI-to-print pathway.

## Planned graphs

1. **Dated visual-feature timeline.** For each selected feature and medium, position dated GUI examples and graphic artefacts on a shared time axis. Display source or date ranges as intervals and distinguish media by labels and marker shape. Leave unsupported periods empty. Include links to the underlying VIS and source records. This figure shows observed ordering; a line or arrow must not imply influence without separate evidence.
2. **Distribution of signed appearance gaps.** Plot individual matched comparisons as points against the comparator period, with zero marked and uncertain dates shown as ranges. Separate features and media where coverage permits. Use independent feature episodes as the analytical unit where feasible, disclose shared GUI comparators and related artefacts, and show the sample size and exclusions. Do not present repeated matches to one release as independent observations. No smooth declining line is warranted until the evidence and assumptions support one.
3. **Feature-by-period comparison.** Show the coded presence of selected features in the GUI reference set and in graphic artefacts by period, with media and sample counts explicit. Preserve unclear, not applicable and empty cells. Counts and proportions describe the sampled records and must not be presented as market-wide prevalence. A heatmap is possible only after a comparable scoring rule and denominators are defined; the supplied 0–10 OS heatmap is not a dataset until its underlying values and method are linked.

The three drafts are planned under FIG-04-002 to FIG-04-004 in `04_assets/visual_asset_ledger.md`. Render evidence-based figures only once the underlying dated records and coding decisions exist. Use a separate clearly labelled concept sketch if a design preview is needed; it must contain no invented data presented as findings.

## Required records before plotting

| Field | Purpose |
|---|---|
| Feature and definition/version | Compare the same defined attribute, not merely similar labels. |
| GUI visual ID, OS/version, component and source | Identify what is compared and preserve the distinction between a release and a first known appearance. |
| GUI earliest/latest plausible date and precision | Represent uncertainty, not just a single release year. |
| Graphic artefact VIS ID, medium, creator/brand, source and region | Distinguish independent cases from related campaign variants and repeated designers. |
| Artefact earliest/latest plausible date and precision | Support a range of possible time differences. |
| Observed codes, compared regions, match rationale and reviewer | Explain why the comparison is included and preserve negative or unclear results. |
| Pairing rule, search coverage and sources checked | Reduce selection after seeing the apparent gap; make missing coverage visible. |
| Pathway evidence, evidence level and rival explanations | Separate a date comparison from a supported direction-of-influence claim. |
| Signed gap or interval, data status and exclusions | Preserve earlier, overlapping, unknown and later dates and make calculations reproducible. |

The current pilot has two advertising images, one GUI comparator and exploratory codes; it is not a suitable dataset for estimating changes in propagation delay. The pilot's earlier advertisement predates the particular 2021 GUI build, and its later advertisement postdates it. Neither pairing establishes that the appearance represents the beginning or transfer of a feature.

## Controls before testing a shrinking-gap hypothesis

- Fix feature definitions, eligible comparison windows, matching logic and units before interpreting results. Preserve decisions and test sensitivity to reasonable alternative choices.
- Use the same type of event as an anchor for each comparison, and document any differences. Do not selectively choose the nearest later GUI or artefact because it makes a smaller gap.
- Compare like feature episodes and media where possible; show sample counts by period, country, category, creator and source. The purposive sample and the English/Hindi-only source rule limit representativeness.
- Recent GUI events have had less time for later artefacts to appear and be found. Mark incomplete follow-up and right-censored cases; do not calculate a trend only from the short gaps already observed. Earlier events may have incomplete records or uncertain first appearances. State the search horizon and exclusions.
- Keep media-specific production cycles, archive coverage, digital-platform reach, shared design traditions and design-software defaults as possible alternative explanations. Consider no change, longer gaps, reverse ordering and mixed results as well as a shrinking gap.
- Use a reproducible data file and script, retain source/date uncertainty and show unaggregated points. Any statistical model or correlation requires an adequate audited sample and an explicit account of dependence; otherwise report descriptive evidence only.

## Current status

Figure formats and measurement rules are proposals for the next pilot. No data-derived lag or correlation graph, shortening-lag result or causal claim has been produced in this step. The wider collection, reliable dating, comparison coding and source checks continue.
