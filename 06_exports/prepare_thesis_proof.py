"""Prepare a local, university-guided Quarto proof from the chapter sources."""
import json
from pathlib import Path
import re
import shutil
from zipfile import ZipFile

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt

root = Path(__file__).resolve().parents[1]
work = root / ".quarto/thesis-proof"
work.mkdir(parents=True, exist_ok=True)
images = work / "figures"
images.mkdir(exist_ok=True)
manifest = json.loads((root / "04_assets/visual_references/manuscript_figure_map.json").read_text(encoding="utf-8"))
for item in manifest["items"]:
    source = root / item["source"]
    target = images / Path(item["destination"]).name
    shutil.copy2(source, target)

title_template = root / "08_university_formats/02 Thesis Template/Thesis-Doc-1.docx"
body_template = root / "08_university_formats/02 Thesis Template/Thesis-Doc-3.docx"
with ZipFile(title_template) as package:
    (images / "university-mark.png").write_bytes(package.read("word/media/image1.png"))

reference = Document(body_template)
for section in reference.sections:
    section.page_width = Inches(8.27)
    section.page_height = Inches(11.69)
    section.top_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)
    section.bottom_margin = Inches(1.38)

def configure(name, size, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, spacing=1.5):
    try:
        style = reference.styles[name]
    except KeyError:
        style = reference.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
    style.font.name = "Times New Roman"
    style.font.size = Pt(size)
    style.font.bold = bold
    style.font.color.rgb = None
    style.paragraph_format.alignment = align
    style.paragraph_format.line_spacing = spacing
    style.paragraph_format.space_after = Pt(6)
    return style

configure("Normal", 12)
configure("Body Text", 12)
configure("First Paragraph", 12)
configure("Title", 18, True, WD_ALIGN_PARAGRAPH.CENTER)
configure("Subtitle", 14, False, WD_ALIGN_PARAGRAPH.CENTER)
configure("Thesis Cover Detail", 14, False, WD_ALIGN_PARAGRAPH.CENTER, 1.15)
configure("Thesis Cover Emphasis", 14, True, WD_ALIGN_PARAGRAPH.CENTER, 1.15)
configure("Caption", 12, True, WD_ALIGN_PARAGRAPH.CENTER)
heading = configure("Heading 1", 14, True, WD_ALIGN_PARAGRAPH.CENTER)
heading.paragraph_format.page_break_before = True
for level in (2, 3, 4):
    configure(f"Heading {level}", 12, True, WD_ALIGN_PARAGRAPH.LEFT)
reference.core_properties.title = "Thesis proof reference"
reference.core_properties.author = ""
reference.core_properties.last_modified_by = ""
reference.save(work / "thesis-reference.docx")

shutil.copy2(root / "01_sources/references.bib", work / "references.bib")
shutil.copy2(root / "01_sources/csl/apa.csl", work / "apa.csl")
shutil.copy2(root / "includes/manuscript-presentation.lua", work / "presentation.lua")
(work / "_quarto.yml").write_text("project:\n  type: default\n", encoding="utf-8")

header = '''---
format:
  docx:
    reference-doc: thesis-reference.docx
    toc: false
    number-sections: true
bibliography: references.bib
csl: apa.csl
crossref:
  chapters: true
filters:
  - presentation.lua
---

::: {custom-style="Title"}

INTERFACE INNOVATION AND DESIGN LANGUAGE: ANALYZING THE IMPACT OF OS GUI ON EMERGING GRAPHIC DESIGN PRACTICES

:::

::: {custom-style="Thesis Cover Emphasis"}

PROOF COPY FOR REVIEW

:::

::: {custom-style="Thesis Cover Detail"}

A Thesis

Submitted by

:::

::: {custom-style="Thesis Cover Emphasis"}

RAJEEV KUMAR

Registration No: 202204023

:::

::: {custom-style="Thesis Cover Detail"}

in partial fulfilment of the requirements for the degree of

:::

::: {custom-style="Thesis Cover Emphasis"}

DOCTOR OF PHILOSOPHY

:::

![](figures/university-mark.png){width=2.4in}

::: {custom-style="Thesis Cover Emphasis"}

KARNAVATI UNIVERSITY

Gandhinagar, Gujarat, India

:::

::: {custom-style="Thesis Cover Detail"}

Under the guidance of Dr. Om Singh and Dr. Sanket Pai

Unitedworld Institute of Design

:::

'''
preliminary = [
    ("DECLARATION BY THE CANDIDATE", "To be completed and signed by the candidate."),
    ("BONAFIDE CERTIFICATE", "To be completed and signed by the supervisor."),
    ("CERTIFICATE FOR COMPLETION OF MINIMUM REQUIREMENTS", "To be completed by the authorised university representatives."),
    ("COPYRIGHT TRANSFER CERTIFICATE", "To be completed and signed by the relevant parties."),
    ("ACKNOWLEDGEMENT", "To be prepared by the researcher."),
    ("ABSTRACT", "To be prepared after the research findings have been verified."),
    ("TABLE OF CONTENTS", "THESIS_CONTENTS_FIELD"),
    ("LIST OF FIGURES", "THESIS_FIGURES_FIELD"),
    ("LIST OF TABLES", "THESIS_TABLES_FIELD"),
    ("LIST OF SYMBOLS", "To be completed where applicable."),
    ("LIST OF ABBREVIATIONS", "To be completed and verified."),
    ("LIST OF APPENDICES", "To be completed when the appendices are finalised."),
]
parts = [header]
for title, body in preliminary:
    parts.append(f"\n# {title} {{.unnumbered .unlisted}}\n\n{body}\n")
for n in range(1, 8):
    p = next((root / "02_chapters").glob(f"ch{n:02d}_*.md"))
    contents = p.read_text(encoding="utf-8-sig")
    match = re.match(r"^---\s*\n(.*?)\n---\s*\n", contents, re.S)
    if not match:
        raise ValueError(f"Chapter metadata missing: {p}")
    title_match = re.search(r"^title:\s*(.*)$", match.group(1), re.M)
    title = title_match.group(1).strip().strip('"')
    body = contents[match.end():].replace("../figures/", "figures/")
    parts.append(f"\n# {title}\n\n{body}\n")
parts.append('''
# REFERENCES {.unnumbered}

::: {#refs}
:::

# LIST OF PUBLICATIONS {.unnumbered}

To be completed after publication details have been verified.

# APPENDICES {.unnumbered}

To be completed when supporting material is ready.
''')
(work / "thesis-proof.qmd").write_text("\n".join(parts), encoding="utf-8")
print("Prepared the university-guided proof sources, reference styles and", len(manifest["items"]), "figures.")
