"""Prepare Word fields and document metadata for the local review proof."""
from pathlib import Path
import re
import sys
from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

root = Path(__file__).resolve().parents[1]
doc = Document(root / '.quarto/thesis-proof/thesis-proof.docx')
out = root / '06_exports/proofs'
out.mkdir(parents=True, exist_ok=True)
for name in ('Figure Caption List', 'Table Caption List'):
    if name not in doc.styles:
        style = doc.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
        style.base_style = doc.styles['Body Text']

def paragraphs(container):
    yield from container.paragraphs
    for table in container.tables:
        for row in table.rows:
            for cell in row.cells:
                yield from paragraphs(cell)

fields = {
    'THESIS_CONTENTS_FIELD': 'TOC \\o "1-3" \\h \\z \\u',
    'THESIS_FIGURES_FIELD': 'TOC \\h \\z \\t "Figure Caption List,1"',
    'THESIS_TABLES_FIELD': 'TOC \\h \\z \\t "Table Caption List,1"',
}
counts = {'figures': 0, 'tables': 0, 'fields': 0}
for table in doc.tables:
    for row in table.rows:
        for cell in row.cells:
            width_inches = cell.width.inches if cell.width else 5.4 / len(row.cells)
            max_width = min(width_inches - 0.22, 5.2) * 914400
            max_height = 4.2 * 914400
            for drawing in cell._element.xpath('.//w:drawing'):
                for extent in drawing.xpath('.//wp:extent'):
                    width, height = int(extent.get('cx')), int(extent.get('cy'))
                    scale = min(1, max_width / width, max_height / height)
                    new_width, new_height = str(int(width * scale)), str(int(height * scale))
                    extent.set('cx', new_width); extent.set('cy', new_height)
                    for ext in drawing.xpath('.//a:xfrm/a:ext'):
                        ext.set('cx', new_width); ext.set('cy', new_height)
for para in paragraphs(doc):
    t = para.text.strip()
    if re.match(r'^Figure\s+\d+\.\d+\s*:', t):
        para.style = doc.styles['Figure Caption List']; counts['figures'] += 1
    elif re.match(r'^Table\s+\d+\.\d+$', t):
        para.style = doc.styles['Table Caption List']; counts['tables'] += 1
    if t in fields:
        para.clear()
        run = para.add_run()._r
        begin = OxmlElement('w:fldChar'); begin.set(qn('w:fldCharType'), 'begin')
        instr = OxmlElement('w:instrText'); instr.set(qn('xml:space'), 'preserve'); instr.text = ' ' + fields[t] + ' '
        separate = OxmlElement('w:fldChar'); separate.set(qn('w:fldCharType'), 'separate')
        content = OxmlElement('w:t'); content.text = 'Update field to generate this list.'
        end = OxmlElement('w:fldChar'); end.set(qn('w:fldCharType'), 'end')
        for element in (begin, instr, separate, content, end): run.append(element)
        counts['fields'] += 1
props = doc.core_properties
props.author = 'Rajeev Kumar'
props.last_modified_by = 'Rajeev Kumar'
props.title = 'Interface Innovation and Design Language'
props.comments = ''
props.subject = 'Thesis working proof'
assert counts['fields'] == 3 and counts['figures'] >= 8 and counts['tables'] >= 5, counts
filename = sys.argv[1] if len(sys.argv) > 1 else 'Thesis_Proof.docx'
if Path(filename).name != filename:
    raise ValueError('Output must be a filename in the proof directory')
doc.save(out / filename)
print(counts)
