---
proposal_id: HRV-2026-12-01-check-archive-images-before-treating-them
created: 2026-12-01
title: "Check archive images before treating them as evidence"
source_project: "generic"
category: research-gotcha
problem: "Images on older trade-press archive pages can be later replacements, including AI-generated pictures."
observed_solution: "Check each archive image for watermarks, fit to the caption and native size before use; exclude the source if replacements are found."
generalisability: "Any discipline that uses images from online news or trade archives."
evidence_or_test: "Observed once: an archive image carried a generator watermark and showed an unrelated scene; the source was excluded."
proposed_target: "scholar-research/skills/evidence/references"
privacy_review: passed
privacy_hash: "be48dd645c0f62538aa8fd6f308c099a82d14fc8"
review_status: accepted
owner_approval: yes
upstream_status: not-submitted
---

# Check archive images before treating them as evidence

## Problem
Older pages in online news and trade-press archives sometimes display images that were replaced after publication, including AI-generated illustrations. An assistant collecting dated images can take such a picture as the original artefact.

## What worked
1. Before using an archive image as evidence, check it for generator watermarks, unusual native sizes and fit with the caption and article.
2. If one replacement is found, inspect other images from the same archive period and exclude the archive as an image source if the pattern repeats.
3. Record the exclusion and the reason in the source record so later sessions do not reuse the source.

## Evidence or test
Observed once: one archive image carried a generator watermark and showed a scene unrelated to its article; other images on the same archive had similar non-native sizes. The source was excluded. Test: sample ten archive images per period and report the share that fail the checks.

## Suggested text
For the evidence skill: an image on an archive page is not evidence of the artefact until checked for watermarks, native size and fit with its caption; record and exclude archives that show replacement images.

## Where it goes
A research-gotcha reference in the evidence skill. Adds a check; changes no rule.
