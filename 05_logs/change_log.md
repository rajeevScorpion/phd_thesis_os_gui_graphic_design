# Thesis Change Log

## 2026-08-07 - Initial proposal ingestion

### Added

- Accepted proposal source extraction from the first complete copy in the PDF
- Thesis charter with accepted title, objectives and questions
- Research alignment matrix
- Working nine-chapter architecture
- Incremental writing and provenance protocol
- Proposal-to-chapter content map
- Source and asset registers
- Seed files for Chapters 1-9
- Reference-audit framework

### Observed without changing

- The PDF contains two substantially duplicated formatted proposal copies.
- Terminology alternates between OS GUI and OS UI.
- RQ1's non-digital scope and RQ1.1's inclusion of web need reconciliation.
- Bidirectional influence conflicts with one simplifying unidirectional assumption.
- The proposed mixed-method design is broad and requires feasibility decisions.
- Proposal references require source-by-source verification.

### Decisions

- Use the first complete proposal copy as the canonical machine-readable extraction.
- Treat the formally accepted objectives and questions as locked by default.
- Keep Markdown as the working source and generate Word/PDF outputs later.
- Do not draft findings or conclusions ahead of actual evidence.

## 2026-08-30 - Codex/VS Code migration package

### Added

- Root Codex operating instructions in `AGENTS.md`
- Complete migration handoff in `START_HERE_CODEX.md`
- Current project state and research decision log
- Structured folders for proposal, papers, raw inputs, boards, visual references, datasets, figures, tables, tools, exports and recoverable backups
- Excalidraw collaboration and backup protocol

### Preserved

- Accepted proposal authority and locked research questions/objectives
- All existing chapter, source, method, visual-reference and evidence-gap work
- The distinction between proposal expectations, planned methods and verified findings

### Excluded from research context

- Figma connector and Excalidraw platform troubleshooting details that do not contribute to the thesis

### Migration decision

- Use a local Codex/VS Code repository as the primary operational environment.
- Use Markdown as durable project memory and Excalidraw as the local visual research board.

## 2026-08-30 - Shared Codex workflow and Quarto Book setup

### Added

- Git baseline commit for the migrated workspace
- Project-scoped Codex model-routing and read-only role profiles
- Active-session, session-handoff and append-only session-log records
- Quarto Book source configuration, landing page, draft notice and restrained stylesheet
- Generated-site ignores for `06_exports/site/` and reproducible local build artifacts

### Verified without research-content change

- The accepted-proposal PDF is present locally.
- The Excalidraw board is present and parses successfully with 129 elements.
- All nine chapter Markdown files are present.

### Deferred

- Quarto render/visual inspection pending local Quarto installation.
- Board restructuring pending Rajeev pausing or closing the board and approval of a specific restructuring sequence.

## 2026-08-30 - Read-only Excalidraw board audit

### Added

- Structural and evidence-control audit at `00_project/board_audit_2026-08-30.md`.

### Observed without board modification

- The board parses as Excalidraw v2 JSON with 129 elements (128 text and one image).
- It is a long Windows-focused narrative and does not yet implement the planned six-band × five-category comparative-card layout.
- Several board notes state causal GUI-to-graphic-design relationships without the evidence required by the influence ladder; these remain candidate hypotheses, not findings.

### Deferred

- Board backup and restructuring require Rajeev to close or pause saving the board first.

## 2026-08-30 - Excalidraw board clean rebuild

### Changed

- Rebuilt `04_assets/boards/phd_research_work.excalidraw` as a six-time-band planning board containing all 30 matrix candidates with visible `VIS-####` IDs, GUI comparators, provisional evidence levels, rival explanations and thumbnail/source-status reminders.
- Replaced unsupported board-level causal prose with evidence-controlled planning hypotheses and counterexamples.

### Preserved

- Original board content in `99_archive/board_backups/phd_research_work_2026-08-30_pre_rebuild.excalidraw` before the rebuild.
- The matrix, source register and asset register as the authoritative provenance records.

### Validation

- Rebuilt board parses as Excalidraw v2 JSON with 14 elements and all 30 `VIS-0001`–`VIS-0030` records.
- Backup parses as Excalidraw v2 JSON with the original 129 elements.

## 2026-08-30 - Initial visual-source acquisition

### Added

- `VIS-0004-REF-01`: Science Museum Group contextual iMac G3 image, downloaded with a stated CC BY-NC-SA 4.0 licence.
- `VIS-0017-REF-01`: magCulture redesign preview, retained as a private research reference with permission unresolved.
- Source-register records for the Science Museum Group collection, magCulture redesign article and Karim Rashid packaging index.

### Verified / retained as pending

- The Science Museum record corroborates the 1998 iMac product but not the original retail-package design; VIS-0004 remains a weak packaging-image cell.
- magCulture provides a dated redesign preview and identifies the design team; its linked primary NYT material remains to be checked directly.
- Karim Rashid's official index identifies “Method Hand Soap,” Method Home, USA, 2003; an image still needs acquisition before coding.

### Deferred

- Excalidraw thumbnail insertion awaits Rajeev closing or pausing the board again.

## 2026-08-30 - Registered thumbnail insertion

### Changed

- Embedded `VIS-0004-REF-01` and `VIS-0017-REF-01` in the live Excalidraw board with visible ID and rights-status labels.

### Preserved

- Pre-thumbnail board backup at `99_archive/board_backups/phd_research_work_2026-08-30_pre_thumbnails.excalidraw`.
- The existing asset-register distinction: the museum iMac image is contextual rather than a retail-package image, and the magCulture image remains a private research reference pending permission review.

### Validation

- Live board parses as Excalidraw v2 JSON with 18 elements, two image elements and two embedded image files.
- Pre-thumbnail backup parses as Excalidraw v2 JSON with 14 elements.

## 2026-08-30 - Visual-asset quality control

### Decision

- Adopted a 300-ppi-at-intended-print-dimension master-file rule. The default minimum for a six-inch-wide figure is 1,800 pixels across that printed dimension.

### Observed and retained

- `VIS-0004-REF-01` is only 48 × 64 px and `VIS-0017-REF-01` is 500 × 608 px. Both are now explicitly labelled board-only / not print-ready in the asset register.

### Deferred

- Replace both working derivatives with lawful, source-grounded high-resolution masters before any Word/PDF thesis build.

## 2026-08-30 - Visual-evidence ledger and first source-review batch

### Added

- `04_assets/visual_references/visual_ledger.md` as the incremental operational record for case-level source review, image acquisition, dimensions and rights status.

### Verified without overclaiming

- Direct source pages read for VIS-0002 (WIRED), VIS-0003 (Ashmolean) and VIS-0005 (Dotdash); their ledger entries retain the candidate/evidence-ladder safeguards.
- The Landor page for VIS-0001 timed out and is recorded as unreviewed rather than inferred from a search result.

### Remaining work

- Directly review and acquire/register lawful visual references for VIS-0006–VIS-0030; do not label this visual-evidence workstream complete before that audit.

## 2026-08-30 - Thirty-case visual source-screening audit

### Changed

- Completed a direct-source screening pass for all 30 matrix candidates and expanded `04_assets/visual_references/visual_ledger.md` into a case-by-case record.
- Registered fourteen read source pages in `01_sources/source_register.md` (`SRC-0008` through `SRC-0021`).

### Research controls retained

- A readable source, a downloadable image, a usable research thumbnail, publication permission and evidence of influence remain separate checks.
- The audit records inaccessible pages and metadata discrepancies rather than filling gaps by inference. In particular, the Internet Archive iPod item is catalogued as 2004 and does not independently verify the matrix's original 2003/TBWA detail.

### Next

- Acquire lawful, adequate-resolution references from the source-grounded subset and resolve the listed failed/incomplete source records before final corpus selection.

## 2026-08-31 - Approved 150-artefact visual-corpus expansion

### Decision implemented

- Recorded Rajeev's approved target of 150 non-digital artefacts: six time bands x five categories x five cases per cell.
- Established the per-cell allocation: two India-origin cases, two international cases and one purposive comparative/deviant case. OS GUI remains a separate comparator layer.

### Changed

- Added `01_sources/visual_corpus_sampling_frame.md` as the operational selection, coding and acquisition gate.
- Added `04_assets/visual_references/visual_coding_register.md` and entered the first inspected source-grounded case, VIS-0023, with source, description, thematic tags, rival explanation and evidence control separated.
- Updated the evidence-gap protocol, decision log, visual-reference matrix and current project state without changing accepted objectives/questions.
- Created a dated Excalidraw backup before updating the live board orientation. The board remains 18-element valid Excalidraw v2 JSON with the existing 30 seed anchors and two embedded registered files.

### Next

- Identify and register India-origin candidates in every cell before filling remaining international and comparative positions. Do not preallocate `VIS` identifiers or use unsourced images merely to meet quotas.

## 2026-08-31 - First India-origin candidate screening

### Added

- Registered VIS-0031 (Aadhaar identity, 2010) and VIS-0032 (VDC vegan-dairy packaging, 2024) after direct review of their designer-portfolio records.

### Evidence control

- Both candidates remain uncoded and image-unacquired. Portfolio attribution is recorded as such; neither record independently verifies commercial status, final authorship or reuse permission.

## 2026-08-31 - India-origin editorial and wayfinding acquisition

### Added

- Registered source records `SRC-0024` and `SRC-0025`, then acquired and visually inspected source-grounded research derivatives for VIS-0033 (ELLE India editorial cover) and VIS-0034 (2gtherments wayfinding).
- Recorded dimensions, SHA-256 hashes, provenance limits and private-research rights status in the asset register and visual ledger.
- Added provisional visual-code entries for both cases. The codes distinguish source, visible form, GUI comparison and rival explanation.

### Evidence control

- Both sources are designer portfolios. Their client/implementation details, attribution and publication permissions need independent corroboration before final-corpus inclusion.
- Both analyses remain evidence-ladder level 0 (formal resemblance only); no GUI influence is claimed.

## 2026-08-31 - Mechanism-led visual acquisition pivot

### Decision implemented

- Added a mechanism-rich selection priority to the 150-artefact sampling frame: direct designer/client/system documentation is preferred for the synthesis core, while resemblance cases remain controlled comparators.

### Added

- Registered and inspected VIS-0035, the Windows 8 identity and supporting-brand-materials case, with a working-resolution asset and two read sources.

### Evidence control

- The case reaches level 4 only for its documented intra-ecosystem Metro-UI-to-brand pathway. It does not establish external graphic-design diffusion or a general causal effect.

## 2026-08-31 - 150-artefact batch-acquisition start

### Added

- Created `04_assets/visual_references/corpus_batch_tracker.md` to govern source, file, coding and evidence-control checks across the requested 150-artefact corpus.

### Research control

- Each batch is approximately ten cases, but only fully registered, inspected and preliminarily coded artefacts count toward the audit total.
- An official Windows XP campaign page was read while screening the first mechanism batch, but its linked legacy image endpoint returned 404. The candidate was not registered, coded or counted rather than being filled with an unsourced substitute.

## 2026-08-31 - Batch 01 mechanism case: Office:Mac packaging

### Added

- Registered VIS-0036 and its source, asset, ledger and provisional-code records: the 2004 Microsoft Office:Mac Word package designed by Landor.

### Evidence control

- The 400 x 536 px package image was inspected and hashed. Three sources separate release date/platform context, packaging rationale and designer account.
- The case is level 3 for a bounded platform/product-to-packaging pathway. Mac hardware, retail-shelf differentiation and the single product ecosystem remain explicit rival explanations/limits.

## 2026-08-31 - Batch 01 campaign control and raw-source preservation

### Added

- Registered and coded VIS-0037, a 2015 Windows 10 physical launch poster, from the campaign designer's portfolio.
- Preserved a Microsoft-hosted 2005 campaign PDF as `SRC-0031` with its hash, while withholding visual coding because it could not be rendered or inspected on this workstation.

### Evidence control

- VIS-0037 is level 1 OS-brand/campaign co-occurrence only; it has no claimed GUI-specific mechanism.
- The unrendered PDF is a preserved source lead, not a visual asset or corpus case.

## 2026-08-31 - Batch 01 Android primary mechanism case

### Added

- Registered and coded VIS-0038, Google's official 2023 Android visual-identity refresh image, at 1300 x 733 px and 96 dpi.
- Registered `SRC-0035`, the source announcement, and preserved `SRC-0034`, an IIT Gandhinagar wayfinding-process PDF as an India-origin source lead pending visual rendering.

### Evidence control

- Google explicitly links the Android visual refresh to Material Design and describes movement between digital and real-life environments. The case is therefore level 4 only within that Android/Google ecosystem; it is not a claim of external graphic-design diffusion.
- The IIT report has no allocated VIS ID, asset entry or code until a specific visual is rendered and inspected.

## 2026-08-31 - Batch 01 India-origin platform-to-campaign case

### Added

- Registered and coded VIS-0039, a 2560 x 1600 px Sip OOH identity application from Itu Chaudhuri Design's primary studio case.

### Evidence control

- The studio documents common app, screen, packaging, OOH and delivery applications. The code is level 2 for an India-origin cross-channel platform pathway only: the source makes no OS-GUI causal claim, and brand strategy, category conventions and billboard legibility remain rival explanations.

## 2026-08-31 - High-recognition acquisition-priority control

### Decision

- The active 30-additional-image acquisition run now prioritises recognisable brands and culturally consequential popular-media artefacts with direct OS-GUI, platform or interface-to-graphic-system documentation. Smaller studio cases remain labelled comparators and cannot replace high-value evidence.

### Added

- Registered and coded VIS-0040 (Raylo app/UI-to-packaging), VIS-0041 (Editorji application-identity bridge) and VIS-0042 (Google's Material-era identity redesign).

## 2026-08-30 - First source-screened acquisition after audit

### Added

- Downloaded and visually checked `VIS-0023-REF-01`, Spotify Engineering's feature image for its 2019 Wrapped implementation account.
- Registered provenance, private-research rights status, 753 x 363 px at 96 dpi dimensions and SHA-256 hash in the asset register and visual ledger.

### Not added

- The attempted Pentagram Mastercard image download was rejected by the source CDN. No substitute was used.
- The newly registered Spotify file has not been inserted into the Excalidraw board; a closed-board confirmation and a backup remain required first.

## 2026-08-30 - Revised practical visual-reference threshold

### Decision

- Replaced the 300-ppi master-file rule with a minimum working threshold of 400 pixels across at 96 dpi for board and research-reference images. Preserve higher-resolution lawful originals where available.

### Consequences

- `VIS-0017-REF-01` (500 × 608 px) meets the working threshold, although its publication permission remains unresolved.
- `VIS-0004-REF-01` (48 × 64 px) remains below threshold and is labelled `board test / replace`.
