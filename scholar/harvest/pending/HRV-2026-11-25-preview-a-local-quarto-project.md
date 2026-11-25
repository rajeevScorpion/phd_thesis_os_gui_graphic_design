---
proposal_id: HRV-2026-11-25-preview-a-local-quarto-project
created: 2026-11-25
title: "Preview a local Quarto project"
source_project: "generic"
category: new-skill
problem: "Researchers need a quick way to view a working manuscript during editing."
observed_solution: "Provide a preview workflow that reuses an existing server or starts a local Quarto preview, reports its address and explains how to stop it."
generalisability: "Applies to research projects built with Quarto across disciplines."
evidence_or_test: "A corrected local Quarto preview returned the manuscript page; command discovery and wider reuse remain untested."
proposed_target: "docs/ROADMAP.md"
privacy_review: pending
privacy_hash: ""
review_status: proposed
owner_approval: pending
upstream_status: not-submitted
---

# Preview a local Quarto project

## Problem
Researchers need a straightforward way to view a working Quarto manuscript while editing.

## What worked
Check for an existing preview of the project and reuse it. Otherwise start a local-only Quarto preview, verify that it responds and provide the address and stop instructions. Avoid terminating a running server without the owner's direction.

## Evidence or test
A corrected local preview returned the manuscript page. An earlier error page also returned HTTP 200, so a content check is necessary. Existing-server detection, command discovery and use in other projects remain untested.

## Suggested text
When asked to preview a Quarto project, reuse its existing server if possible. If none is running, start a local-only preview on a free port, verify the page content rather than HTTP status alone and give the user its address and stop instructions. Keep preview separate from submission builds.

## Where it goes
Propose a preview workflow for the publishing pack via the roadmap. It does not change the existing build skill.
