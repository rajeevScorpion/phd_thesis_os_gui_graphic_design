---
status: visual-intake coding register
updated: 2026-09-02
authority: researcher-facing analysis record; not a findings table
corpus_target: 150
---

# Visual Coding Register

The prior provisional visual coding was purged with the reset corpus. A code is entered only after a visual has been source-checked, registered and inspected in accordance with DEC-012.

## Refined codebook

Code only what is visible or documented. Use `not applicable` for interaction-only fields on a static graphic artefact and use `not legible` where the source file cannot support a reliable reading. A code records an attribute. It never proves a pathway of influence.

| Code family | Variables and decision dimensions | Working data type |
|---|---|
| Geometry | rectilinear; rounded; organic; soft corners; corner-radius class; modular shape language | nominal or ordinal |
| Depth and material | flat; outline; drop or cast shadow; bevel or emboss; deboss; texture; apparent translucency or glass; glow; specular highlight; 3D volume | binary plus optional anchored intensity |
| Iconography | pictorial or skeuomorphic; glyph; outline; filled; duotone; consistency | nominal plus rating |
| Typography | family class; weight contrast; size ratio; case; alignment; density | mixed |
| Colour | dominant hues; palette size; saturation; contrast; colour blocking; gradient; light or dark mode | mixed or measured |
| Spatial organisation | grid; modularity; alignment; whitespace; density; centring; asymmetry | nominal or ordinal |
| Hierarchy | levels; focal dominance; grouping; progressive disclosure | count or ordinal |
| Imagery and rendering | photography; illustration; vector; collage; 3D or CGI; generative | nominal |
| Affordance and interaction | controls; signifiers; feedback; touch optimisation; motion or gesture cues | GUI primarily |
| Adaptivity | responsive; reflowing; personalised; context-aware | GUI primarily |
| Cross-media relation | same-form; adapted-form; metaphor transfer; shared external source; none | nominal plus evidence level |

## Proposed operational detail for the next stratified pilot

Rajeev's 2026-11-26 OS examination image provides a starting vocabulary. This table proposes observable definitions for the existing cross-media codebook and the additional terms he permitted. It is not a frozen measurement instrument or a completed new analysis. Retain the full OS and graphic context, then identify the comparable component or region for each code: for example, a GUI icon versus a printed pictogram, or a menu panel versus a bounded information panel. Record which regions were compared; a whole advertisement is not automatically equivalent to a whole operating system.

| Parameter | What to examine in each image | Recording note |
|---|---|---|
| Shape and corners | Predominantly rectilinear, rounded or organic visible forms; corners visibly rounded or square. | Record the specific panel, control, icon or graphic shape. An absent rounded component is not an absence of all geometry. |
| Shadows | A visible darkened region that suggests separation or an object casting a shadow; distinguish drop-shadow treatment from a cast shadow where discernible. | Record the affected element. Do not equate lighting inside a product photograph with a graphic shadow without noting the difference. |
| Raised or recessed edges | Shading or outlines that make an edge appear raised (bevel or emboss) or inset (deboss). | Code the visible effect, not an unverified production technique. An actual physical emboss or deboss requires independent confirmation. |
| Light and material effects | Apparent translucency, glow, specular highlight, texture and three-dimensional volume. | Record each separately when observable. Apparent transparency in printed artwork may be a depiction, not physical transparency. Distinguish rendering effects from photographed materials. |
| Colour organisation | Dominant hues, contrast, gradients and colour blocking, meaning distinct adjacent areas of colour that structure the composition. | Record where the colour appears and whether image reproduction limits a judgement; do not infer identical colour values from differently reproduced media. |
| Iconography and overall style | Pictorial or object-like icons, simplified glyphs and outline or filled forms; consider flat or skeuomorphic treatment as a broader style that can apply beyond icons. | Distinguish functional GUI icons from static printed symbols and logos. A style label is an interpretation of visible features, not a substitute for recording them. |
| Typography and hierarchy | Type family class where identifiable, relative size and weight, case, alignment and ordering of information. | Code visible hierarchy separately from exact typeface identity; mark the latter unclear when unsupported. |
| Spatial organisation and imagery | Grid or free arrangement, grouping, alignment, spacing, density and the use of photography, illustration or other rendering. | Compare like components where possible and preserve differences in medium and function. |

For each attribute, a proposed first-pass value is `present`, `absent`, `unclear` or `not applicable`, with a short observation and the region inspected. `Unclear` means the image or evidence cannot support a decision; `not applicable` means the attribute does not meaningfully apply to that component. Distinguish both from a clear absence. An optional prominence scale should be introduced only after its units, anchors, applicable image region and coder agreement have been specified and piloted; do not copy scores from the supplied heatmap without its underlying data and rules.

Compare the coded records by feature, medium and date, retaining similarities, differences, missingness and rival explanations. Repeated observations across independently produced, dated cases may later support an analysis of association or lead-lag patterns; a single juxtaposition is descriptive and cannot establish statistical correlation or influence. Any evidence of transmission must be documented separately. For print, GUI-only behaviours such as responsive reflow are `not applicable` unless an appropriate observable equivalent is explicitly defined.

For proposed time-gap plots, keep the source and date range of each GUI and graphic appearance, comparison region, pairing rationale and pathway evidence. See `00_project/ch04_lag_visualisation_plan.md` for the signed-gap definition, interval treatment and safeguards against incomplete follow-up.

## Required analysis controls

For every paired case, record the GUI comparator, graphic artefact, time band, media stratum, relevant code values, source and date evidence, rival explanations, negative or deviant-case status and evidence-ladder level. Use only the wording permitted at that level in analytical notes and thesis prose.

The codebook is frozen only after a stratified pilot. Where feasible, two coders assess a reliability subset and disagreements and revisions are retained. Krippendorff's alpha is interpreted as follows: .80 or above supports substantive use, .667 to .799 permits tentative interpretation and refinement and below .667 requires redesign or recoding.

## Coded records

Exploratory single-coder records VIS-0201 to VIS-0203 are in `pilot_comparison_20261126.csv`, with operational definitions, image-specific observations, missingness, negative comparisons and limitations in `pilot_analysis_20261126.md`. The GUI comparator is contextual and does not count toward the non-digital target. These are pilot codes, not a frozen codebook or final case results; no intercoder reliability was computed.

## Exploratory screen, 1 December 2026

The media-only descriptive record `ch04_decade_exploratory_codes_20261201.csv` contains 67 candidate image observations, of which 49 same-title US Vogue thumbnails received coarse image-level screening. The GUI-only record `ch04_gui_exploratory_codes_20261201.csv` contains four separately inspected screenshots. One researcher-assistant coded them; date, version, source and rights limitations remain visible and no reliability statistic or causal inference has been made. The records are an exploratory screen, not a frozen codebook or final accepted corpus.
