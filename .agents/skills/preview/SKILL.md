---
name: preview
description: Start or reopen this thesis repository's local Quarto HTML preview when the user asks for a preview or invokes $preview.
---

# Preview the thesis

From the repository root, check whether an existing Quarto preview for this project is already serving locally. Reuse it when possible; do not stop an existing preview without the user's instruction. If none is running, start `quarto preview --host 127.0.0.1 --port 4242 --no-browser --no-watch-input` in a persistent background session, choosing another free local port if needed. Wait for the server to report its URL and verify it responds. Offer or open the local URL using an available browser, and tell the user how to stop the server. If Quarto is missing or rendering fails, report the error without installing software or changing thesis content. This is a working HTML preview, not a submission build.
