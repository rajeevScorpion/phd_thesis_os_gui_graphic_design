# Visual collection tool pilot

Date: 2026-11-26. Scope: bounded public-page tests for Chapter 4 branding, not a systematic review or completed corpus. The user authorised installation, testing and a first-category pilot.

Later clarification on 2026-11-26 (DEC-013): collect the actual advertisement or other artefact first. Browsertrix is optional for corroborating source context; the earlier pilot-only crawler selection is not a requirement for the collection method. See `00_project/ch04_research_anchor.md` and `04_assets/visual_references/advertising_pilot_inventory.md`.

## Versions and setup

- Docker Desktop engine 28.3.3 was started for the test. Browsertrix Crawler 1.15.4 was pulled as `webrecorder/browsertrix-crawler:latest`, image ID `sha256:261da066ea1a581558ca99b77e7a70a7183e73865f77b832c1823d816a6c75f0`.
- Project-local `.venv-visual-tools` contains gallery-dl 1.32.21, warcio 1.8.2 and Pillow 13.0.0. The environment and raw research captures are excluded from Git. No global Python package was installed.
- Installed dependency snapshot: certifi 2026.11.20, charset-normalizer 3.5.3, gallery-dl 1.32.21, idna 3.20, Pillow 13.0.0, requests 2.34.2, six 1.17.0, urllib3 2.8.0 and warcio 1.8.2. The Docker image ID above records the actual image tested; `latest` can change and is not a version pin.
- The current **pilot workflow selection** is Browsertrix for individually reviewed source pages with `--scopeType page --limit 1 --workers 1 --useRobots --rateLimitMaxRetries 0`, WACZ, page text and full-page screenshot, plus `extract_warc_record.py` for an exact captured URI. This is frozen for further pilot evaluation, not certified for all sites or scaled collection. Reassess after the image and screenshot gates below.

## Actual tests and limitations

| Test | Observed outcome | Decision |
|---|---|---|
| gallery-dl on Pentagram Mastercard and Interbrand Jio pages | Both reported unsupported URL. No images downloaded by gallery-dl. | Not selected as the general studio-page collector; retain only as a possible future site-specific tool, untested on supported sites. |
| Browsertrix Frooti story | 1 page, HTTP 200, WACZ, text and page screenshot saved. Screenshot contains a cookie overlay and restricted embedded media. | Useful contextual source; image capture incomplete. |
| Browsertrix Mastercard gallery | WACZ and screenshot saved. Screenshot contains many blank image panels despite captured image responses. One extracted 1500 × 1125 AVIF shows the mark and wordmark, inspected via a PNG derivative. | Partial success only; confirm the represented artefact and its date, and recover a usable screenshot before advancing. |
| Browsertrix Jio | WACZ and screenshot saved; screenshot shows multiple identity applications and a cookie banner. One extracted 1920 × 1063 AVIF depicts a branded shopping bag, inspected via a PNG derivative. Some unrelated media was also fetched; one request emitted a cache-write warning. | Useful feasibility result, but original date and actual physical production need verification; reduce unnecessary media before wider runs. |
| Exact WARC extraction helper | Successfully extracted exact image and screenshot records. Missing-URI check wrote no file; existing-output check refused overwrite. | Keep the helper for exact recorded URIs; still inspect outputs and corroborate provenance. |

Browsertrix stores screenshots inside WARC/WACZ, so extraction is needed for ordinary PNG viewing. The two extracted AVIF files were converted to local PNG viewing derivatives for inspection; the original captured files were retained. A page screenshot or HTTP 200 is not enough to validate every image. Full-page screenshots may show unrelated recommendations, blank lazy-loaded areas or cookie overlays; do not treat all captured resources as cases. Some captures fetched unnecessary videos; this pilot occupied approximately 466 MB across collections when measured. Browsertrix documents resource-block rules, but a safe and effective configuration has not yet been tested here. Do not bypass access restrictions or use credentials without a separate, appropriate decision. Respect each site's rules and use slow bounded collection.

## Source and handoff

The frozen pilot seed list and search notes are in `00_project/ch04_branding_pilot.md`. Research captures are in `04_assets/visual_references/incoming_unregistered/tool_pilot_raw/collections/` and are Git-ignored; archive copies, extracted images and source screenshots must be backed up separately if needed. They are not approved for public release or final thesis reproduction. The source register and URL ledger retain provenance; candidates remain unregistered as visual cases. No `VIS-####` ID or claim of influence was assigned.

## Next test before scaling or harvest

Recover unobscured source-page images, match each image to its artefact and verify its original date and medium. Test capture without unnecessary media on at least one additional permitted source, then review whether Browsertrix is reliable enough for a general Scholar Method harvest. The present partial pilot is not sufficient to assert a successful reusable collection workflow.
