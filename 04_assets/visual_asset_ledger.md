---
status: active figure table and chart control ledger
created: 2026-09-01
authority: controls chapter insertion, provenance, captions and final figure bibliography
---

# Visual Asset Management Ledger

## Scope

This ledger manages every thesis figure, chart, table and diagram from requirement to final insertion. It works with `asset_register.md`, which records the underlying file or dataset. A visual asset is not placed in a chapter without a stable ID, a caption, an analytical purpose and an evidence or source note.

## ID system

| Asset kind | ID pattern | Example |
|---|---|---|
| Figure or image | `FIG-CC-NNN` | `FIG-01-001` |
| Chart or graph | `CHART-CC-NNN` | `CHART-06-002` |
| Table | `TAB-CC-NNN` | `TAB-04-003` |
| Source visual file | `VIS-####-REF-##` | `VIS-0101-REF-01` |
| Dataset | `DATA-CC-NNN` | `DATA-06-001` |

`CC` is the chapter number. IDs are assigned only when a real need has been accepted. A placeholder retains its ID until it is filled or formally removed.

## Insertion rule

Every chapter insertion must state:

1. ID and proposed figure, chart or table number;
2. short title and descriptive caption;
3. analytical purpose and the question it helps answer;
4. source, dataset or author-created basis;
5. rights or permission status where applicable;
6. location in the chapter;
7. status: placeholder, sourced, drafted, reviewed, final or removed.

An author-created diagram still needs a ledger entry. A reproduced image needs provenance, rightsholder, source URL, access date, file dimensions and a decision on publication rights.

## Live asset register

| ID | Kind | Title and chapter location | Analytical purpose | Source or data basis | Rights and citation link | Status | Next action |
|---|---|---|---|---|---|---|---|
| FIG-01-001 | Conceptual diagram placeholder | Chapter 1, after section 1.4. `From OS GUI change to conditional cross-media inquiry` | Shows that the thesis tests pathways and rival explanations rather than assuming direct influence. | Author-created conceptual diagram based on the accepted proposal and evidence protocol. | No external visual reproduction. Cite relevant theory sources in surrounding text. | Placeholder | Create after Chapter 2 concepts and Chapter 4 method are stable. |
| FIG-02-001 | Conceptual diagram placeholder | Chapter 2, section 2.9. `Conceptual framework for conditional OS-GUI influence inquiry` | Maps OS GUI conditions, mediation, designer interpretation, cross-media translation and rival explanations to the study's evidence ladder and conditional forecasting stage. | Author-created conceptual diagram based on the accepted proposal, the evidence protocol and Chapter 2 synthesis. | No external visual reproduction. Cite relevant theory sources in surrounding text. | Placeholder | Create after Chapter 3 chronology and Chapter 4 method are stable. |
| FIG-03-001 | Chronology diagram placeholder | Chapter 3, chronology and evidence limits section. `OS GUI design-language chronology, 1995 to 2021` | Shows the dated platform sequence and only those visual or interaction features supported by registered primary records. | Author-created timeline based on SRC-0008 to SRC-0013 and later EP-02 additions. | No external visual reproduction. Cite registered platform records in surrounding text. | Placeholder | Complete after missing Windows and macOS archival records are added. |
| FIG-04-001 | Three-image comparison | Chapter 4, provisional advertising and GUI pilot | Makes the observed grouping, typography and different image functions directly inspectable for RO1 and RQ1.1. | VIS-0201, VIS-0203 and VIS-0202; ad archives SRC-0038 and SRC-0036; English screenshot source SRC-0059. | Source credits in figure caption; rights unknown, research review only. | Provisional draft, requested by Rajeev | Independently verify issues and creators, replace annotated cropped GUI if available, check final reproduction and inspect export. |
| FIG-04-002 | Planned dated-feature timeline | Chapter 4, comparison by visual feature and medium | Shows dated appearances and uncertainty without implying influence. | Future audited GUI and graphic visual records and codes. | Individual source credits and visual rights to be checked. | Planned; no data plotted | Build after date and feature records exist; see `00_project/ch04_lag_visualisation_plan.md`. |
| FIG-04-003 | Planned signed-gap plot | Chapter 4, analysis of time between selected appearances | Tests whether observed signed appearance gaps vary by period and feature while retaining reverse order and date uncertainty. | Future traceable feature-episode comparisons, pairing decisions and reproducible calculations. | Cite source records; no causal claim from timing alone. | Planned; no data plotted | Address unequal follow-up, unknown dates and repeated comparators before plotting. |
| FIG-04-004 | Planned feature-by-period comparison | Chapter 4, coded GUI and graphic-design features | Compares coded attributes across periods and media with coverage and sample counts. | Future audited GUI and graphic artefact coding. | Cite source records and define denominators; permissions as applicable. | Planned; no data plotted | Define coding and scoring, retain missing cells and pilot reliability before drawing conclusions. |
| FIG-04-005 | Two-image reference panel | Chapter 4, object-like and material cues | Make the researcher's preliminary grouping inspectable and distinguish contextual mobile material. | VIS-0215 and VIS-0216, supplied by Rajeev, SRC-0111. | Creators, source and rights unknown; transparent margins cropped; research review only. | Provisional draft | Trace each original and assess reproduction rights. |
| FIG-04-006 | Three-image reference panel | Chapter 4, planar and simplified marks | Compare tile/glyph organisation with contextual mobile and generic icon references. | VIS-0217 to VIS-0219, SRC-0111. | Creators, source and rights unknown; transparent margins cropped; research review only. | Provisional draft | Verify Windows-like image's version and all rights. |
| FIG-04-007 | Two-image reference panel | Chapter 4, mixed material cues | Illustrate translucency and soft relief while distinguishing icons from controls. | VIS-0220 and VIS-0221, SRC-0111. | Creators, source and rights unknown; transparent margins cropped; research review only. | Provisional draft | Trace design origin, dates and rights. |
| TAB-01-001 | Author-created table | Chapter 1, Scope and delimitations. `Study Scope and Evidence Boundaries` | Makes the study object, sampling frame and evidence limits visible before later chapters introduce cases. | Accepted proposal, thesis charter and SRC-0017 framework controls. | No external visual reproduction. Method sources are acknowledged in surrounding text where relevant. | Drafted | Verify in rendered book and revise only if a scope decision changes. |
| TAB-02-001 | Author-created table | Chapter 2, Visual language and design language. `Cross-Domain Visual Codebook for OS GUI and Graphic-Media Comparison` | Provides the controlled visual-analysis vocabulary used in Chapters 3 and 4. | SRC-0017 framework controls and evidence-gap protocol. | No external visual reproduction. Supporting methodological sources require final verification before thesis submission. | Drafted | Verify in rendered book and freeze after the stratified pilot. |
| TAB-02-002 | Author-created table | Chapter 2, Diffusion, translation and co-evolution. `Influence Evidence Ladder and Permitted Claim Language` | Prevents visual resemblance from being presented as causal influence. | SRC-0017 framework controls and evidence-gap protocol. | No external visual reproduction. Supporting methodological sources require final verification before thesis submission. | Drafted | Verify in rendered book and apply to all Chapter 4 cases. |

## Final insertion checklist

1. Confirm that the visual is necessary and referred to in the body text.
2. Confirm figure or table number, caption, alt text and chapter location.
3. Confirm that the analytical claim is supported by the underlying source or data.
4. Confirm provenance, transformations and publication rights.
5. Link the asset to a source cite key where an external source is used.
6. Render the chapter and inspect the visual at its final size.
7. Update this ledger, `asset_register.md` and the chapter-progress table.
