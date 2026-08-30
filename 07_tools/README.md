# Project Tools

This directory may later contain reproducible scripts for Markdown validation, citation checks, reference generation, Excalidraw validation/rendering, image manifests and Word/PDF builds.

Scripts must not fabricate missing data or silently alter research content. Document inputs, outputs and verification steps.

## Quarto thesis website

The Quarto Book source is `_quarto.yml`; it renders the authoritative chapter Markdown directly from `02_chapters/` and writes generated HTML to `06_exports/site/`.

Install Quarto for Windows from <https://quarto.org/docs/get-started/>. Once `quarto` is available on `PATH`, build and preview locally from the repository root:

```powershell
quarto preview
```

For a non-serving build:

```powershell
quarto render
```

Do not edit files under `06_exports/site/`; they are generated and ignored by Git. The site intentionally contains a persistent research-draft notice and does not create duplicate chapter copies.
