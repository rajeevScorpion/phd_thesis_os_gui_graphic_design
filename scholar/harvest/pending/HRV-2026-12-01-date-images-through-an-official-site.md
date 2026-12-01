---
proposal_id: HRV-2026-12-01-date-images-through-an-official-site
created: 2026-12-01
title: "Date images through an official site's web archive"
source_project: "generic"
category: research-gotcha
problem: "Dated images of past commercial artefacts are hard to collect when publishers block automated access or paywall archives."
observed_solution: "Query a web archive's capture index for an official site's images; use first capture as in-market-by evidence."
generalisability: "Any study needing dated web-published images: packaging, branding, product pages, campaign sites."
evidence_or_test: "Used once: 21 brand series and 50 dated pack designs from official brand sites; dates are upper bounds."
proposed_target: "scholar-research/skills/evidence/references"
privacy_review: passed
privacy_hash: "e8fa136bd15aa28f31998350c896a2badb337c0b"
review_status: accepted
owner_approval: yes
upstream_status: not-submitted
---

# Date images through an official site's web archive

## Problem
Studies of commercial visual culture need dated images of past artefacts such as product packs, logos or campaign pages. Design and trade-press sites often block automated access, paywall their archives or show only a single before-and-after pair, and photographs found elsewhere rarely carry a reliable date.

## What worked
1. Pick the brand's or organisation's own official domain.
2. Query the Internet Archive capture index for image files on that domain (domain match, image MIME types, collapse by content digest). Each row gives a capture timestamp and the original image address.
3. Shortlist files whose paths suggest the artefact (for example product, pack or the product name), download the archived bytes unchanged and inspect them.
4. Treat the first capture of a given image as "in market by" evidence (an upper bound, not a launch date) and the last capture of the same digest as an upper bound on use.
5. Log every query, line count and access date, and keep the selection log.

## Evidence or test
Used once: about 36 index queries yielded 510 candidate images and 21 series of 50 dated designs from official sites. More than half of the images were small, early web graphics, and several domains timed out. Test: repeat on a site with a known redesign date and check the first capture falls after it.

## Suggested text
For the evidence skill references: when dated images of past artefacts are needed and publisher sites block access, use the web archive's capture index for the official site. Record first capture as an upper-bound in-market date, keep the query log, never treat capture date as a launch date and note image size limits.

## Where it goes
A new research-gotcha reference in the evidence skill. Adds guidance; changes no rule.
