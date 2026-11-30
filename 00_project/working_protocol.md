---
status: active
updated: 2026-08-07
---

# Incremental Thesis Working Protocol

## Ingestion process

Binding source-language rule (DEC-015): fetch content and cite sources only from sources in English or Hindi. Check source language before retrieval and screen previously collected material before use; translations and search snippets do not make an ineligible source eligible.

For each new paper, enquiry, image, graph, dataset, note or supervisor comment:

1. Register the item in `source_register.md`.
2. Preserve the original material and its provenance.
3. Summarise its argument, evidence, method and limitations.
4. Map it to relevant objectives, questions and chapter sections.
5. Distinguish source claims from Rajeev's interpretation.
6. Insert or revise chapter prose only where the evidence supports it.
7. Update unresolved questions and the change log.
8. Mark citations as verified only after checking the actual source metadata and content.

## Writing rules

- Rajeev's binding output rule: reader-facing thesis documents and derived Word, PDF and HTML files must not link to or display internal repository files, directories, asset IDs or project operations. Use ordinary academic citations and figure cross-references. Keep source IDs, provenance, image-rights checks and unresolved evidence gates in the internal research records; ensure unresolved limitations remain accurately stated in the prose.
- The HTML book prepares local-only figure copies before rendering and runs `00_project/check_reader_output.py` afterward to catch internal links, codes and missing images. Any future Word or PDF export also requires an equivalent audit of displayed text, link targets, metadata and figure captions; the HTML check does not certify those formats.
- Preserve Rajeev's conceptual voice while improving academic structure and precision.
- Do not add claims merely to make a section sound complete.
- Do not invent citations, quotations, data, participant responses or research activity.
- Use direct quotation sparingly and record the page number.
- Prefer synthesis across sources over paper-by-paper summaries.
- Separate description, analysis, interpretation and implication.
- Maintain consistent use of `GUI`, `UI`, `visual language`, `design language`, `graphic design practice` and related constructs.
- Treat causal language carefully. Correlation, temporal sequence, influence, adoption and causation are not interchangeable.

## Provenance labels

Draft notes may use these labels during development:

- `[PROPOSAL]` accepted proposal material
- `[RAJEEV]` researcher's original input or interpretation
- `[SOURCE]` claim grounded in an external source
- `[DATA]` empirical study material
- `[ANALYSIS]` interpretation derived during analysis
- `[DECISION]` confirmed scope or methodological decision
- `[VERIFY]` requires bibliographic, factual or methodological verification

These labels are removed from final prose only after the underlying evidence is traceable.

## Change control

- Accepted objectives and questions are locked by default.
- Proposed changes are recorded with a reason and approval status.
- Supervisor comments are recorded verbatim where possible, with date and affected section.
- Major revisions create a new reviewed version rather than overwriting the rationale for the previous structure.

## Build strategy

- Markdown is maintained at chapter level.
- Figures and tables remain separate assets with stable identifiers.
- A reference database supplies citations to the master document.
- Word builds use a university-aligned reference template and paragraph styles.
- PDF builds are generated from the approved Word or typesetting workflow and visually verified before submission.

## Visual-asset quality control

- Preserve the highest-resolution lawful source file available; do not rely on a board thumbnail as the archival master.
- Use **400 pixels across at 96 dpi** as the minimum working threshold for a board or research-reference image. Preserve a higher-resolution lawful source whenever it is available.
- A file below this threshold may be retained only as a clearly labelled `board test / replace` reference. Pixel dimensions—not the embedded dpi metadata alone—remain the meaningful measure of image detail.
- A 400-pixel reference may support a small on-screen or working-board display; final print use still requires review at the intended layout size, together with provenance and rights checks.
- Record pixel dimensions, master-versus-derivative role, crop/annotation and rights status in the asset register.
- Before Word/PDF production, verify the rendered size, effective ppi, caption, credit line, provenance and publication permission or institutional basis for every figure.
