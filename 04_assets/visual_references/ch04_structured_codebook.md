# Chapter 4 structured codebook (v1, 1 December 2026)

Purpose: code graphic-media artefacts (especially pack fronts) and Windows GUI versions on identical, observable variables so that year-level association and redesign timing can be tested (design: `00_project/ch04_pack_correlation_design.md`). One row per unit in `ch04_structured_codes.csv`. Code only what is visible in the image; never infer from brand knowledge. Values: `1` present, `0` absent, `u` unclear (image too small or ambiguous), `na` not applicable.

## Coding region

- Pack: the principal front face only (side panels ignored). A pack shown in a banner is coded only if its front is legible.
- Poster, ad, cover, sign: the whole visible artefact.
- GUI: the default Start surface and one standard window frame of the release (taskbar, Start menu or screen, title bar, one system icon set at default size).

## Depth and material (summed into `depth_index`, 0 to 5)

| Variable | Code 1 when |
|---|---|
| `gloss` | A specular highlight or shine band is drawn or printed on a surface, logo or panel (not the photographic shine of a real glossy material in a product photograph of the physical object itself). |
| `gradient` | A mark, panel, button or background changes tone or hue continuously across its area (not a photograph). |
| `shadow_bevel` | A drop shadow, bevel, emboss or inner shadow is drawn on type, a logo or a panel. |
| `render_3d_mark` | The logo or wordmark is drawn with extrusion, perspective or modelled volume. |
| `translucency` | A drawn panel or mark lets underlying content show through (glass, frosted, transparent overlay). |

## Planarity (summed into `planar_index`, 0 to 3)

| Variable | Code 1 when |
|---|---|
| `flat_colour_dominant` | More than half of the coded region is solid, untextured colour fields without gradients or drawn shading. |
| `monoline_pictograms` | Pictograms or icons are drawn with uniform-weight lines or as single-colour silhouettes. |
| `geometric_marks` | The main logo or symbol is built from simple geometric shapes (circle, square, straight bands) without drawn detail. |

## Typography

| Variable | Values |
|---|---|
| `type_class` | Class of the dominant (largest) text: `serif`, `sans`, `script`, `display` (decorative, stencil, hand-lettered), `mixed` if two classes share dominance. |
| `type_weight` | Weight of the dominant text: `light`, `regular`, `bold`, `heavy`. |
| `wordmark_case` | Case of the dominant text: `upper`, `title`, `lower`, `mixed`. |
| `type_styles` | Count of visibly distinct type styles (family, weight or case change counts) on the coded region; `u` if text is illegible. |
| `text_groups` | Count of separate blocks of text. |

## Composition

| Variable | Values |
|---|---|
| `layout` | `axial` (elements centred on one axis), `asymmetric`, `grid` (repeated modular cells). |
| `hierarchy_levels` | Count of clearly different text or element sizes forming a reading order (1 to 5+). |
| `open_space` | Share of the region with no text or image: `low` (under a quarter), `medium`, `high` (over half). |
| `rounded_containers` | `1` when panels, badges or frames have rounded corners. |

## Imagery and devices

| Variable | Code 1 when |
|---|---|
| `photo_product` | A photograph of the product or its contents appears. |
| `illustration` | Drawn or painted imagery (other than the logo) appears. |
| `devices` | Bursts, ribbons, banners, swooshes or flashes are present. |
| `colour_count` | Distinct dominant hues: `1-2`, `3-4`, `5+`. |

## Housekeeping fields

`unit_id`, `visual_id` (or GUI version label), `lane` (`media` or `gui`), `category`, `series_id` and `version_id` where applicable, `date` (best date, ISO), `date_basis`, `last_seen` (pack series: last capture of the version), `image_px` (width x height), `image_adequate` (`y`/`n`: are all variables judgeable at this size), `coder`, `notes`.

## Reliability

A second, independent coder codes a random 20 per cent of units blind to date and to the GUI lane. Krippendorff's alpha is computed per variable; variables below 0.667 are reported but excluded from inferential tests.
