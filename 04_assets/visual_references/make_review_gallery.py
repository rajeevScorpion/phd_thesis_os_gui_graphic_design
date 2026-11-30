"""Build the local-only visual review gallery from the project's intake records."""
import base64
from html import escape
from io import BytesIO
from pathlib import Path
from urllib.parse import unquote
import re
from PIL import Image

root = Path(__file__).resolve().parent
intake = root / "incoming_unregistered"
cards = []


def add(section, title, img, note):
    path = root / unquote(img)
    if not path.is_file():
        raise FileNotFoundError(path)
    with Image.open(path) as image:
        image.thumbnail((700, 500))
        if image.mode not in ("RGB", "RGBA"):
            image = image.convert("RGBA")
        buffer = BytesIO()
        image.save(buffer, format="PNG", optimize=True)
    embedded = "data:image/png;base64," + base64.b64encode(buffer.getvalue()).decode("ascii")
    cards.append((section, title, embedded, note))


gui = (root / "gui_intake_20261130.md").read_text(encoding="utf-8")
for line in gui.splitlines():
    if not line.startswith("| GUI-R-"):
        continue
    parts = [p.strip() for p in line.strip("|").split("|")]
    match = re.match(r"\[([^]]+)\]\(([^)]+)\)", parts[1])
    add("Windows GUI references", parts[0] + ": " + match.group(1), match.group(2), parts[2])

context = (root / "context_graphics_20261130.md").read_text(encoding="utf-8")
for line in context.splitlines():
    if not line.startswith("| CTX-"):
        continue
    parts = [p.strip() for p in line.strip("|").split("|")]
    match = re.match(r"\[([^]]+)\]\(([^)]+)\)", parts[1])
    add("Context graphics", parts[0] + ": " + match.group(1), match.group(2), parts[2].split(" SHA-256")[0])

for n in range(25, 32):
    visual_id = n + 190
    add("Researcher's icon references", f"VIS-{visual_id:04d} (file {n})",
        f"incoming_unregistered/icon_rajeev_20261130/VIS-{visual_id:04d}_transparent_margin_crop.png",
        "Creator, original source, date and rights unresolved; contextual unless independently verified as a Windows GUI image.")

media = (root / "media_pilot_20261130.md").read_text(encoding="utf-8")
for heading, block in re.findall(r"### (VIS-02\d+: [^\n]+)\n(.*?)(?=\n### |\Z)", media, re.S):
    match = re.search(r"\[!\[[^]]*\]\(([^)]+)\)\]\(([^)]+)\)", block)
    if match:
        note = re.sub(r"\s+", " ", block[match.end():].strip()).split("\n")[0]
        add("Media-pilot candidates", heading, match.group(1), note[:650])

assert len(cards) == 43, f"Expected 43 references, got {len(cards)}"
document = ['<!doctype html><html lang="en"><head><meta charset="utf-8">',
    '<meta name="viewport" content="width=device-width,initial-scale=1">',
    '<title>Chapter 4 local visual review</title>',
    '<style>body{font:16px system-ui,sans-serif;margin:2rem auto;max-width:1250px;padding:0 1rem;color:#1e293b} '
    '.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(270px,1fr));gap:1rem} '
    'article{border:1px solid #cbd5e1;border-radius:8px;padding:.8rem} '
    'img{width:100%;height:220px;object-fit:contain;background:#f1f5f9} h3{font-size:1rem} '
    '.note{font-size:.88rem;line-height:1.4}</style></head><body>',
    '<h1>Chapter 4: local visual review</h1>',
    '<p>Research review only. Reference images have unresolved source and reproduction rights; '
    'item-level holds remain. Gallery inclusion is not corpus acceptance. '
    'The underlying records are the authority for provenance and checksums.</p>']
for section in dict.fromkeys(c[0] for c in cards):
    document.append(f'<h2>{escape(section)}</h2><div class="grid">')
    for _, title, src, note in (c for c in cards if c[0] == section):
        document.append(f'<article><h3>{escape(title)}</h3>'
                        f'<img loading="lazy" src="{src}" alt="{escape(title)}">'
                        f'<p class="note">{escape(note)}</p></article>')
    document.append('</div>')
document.append('</body></html>')
output = intake / "icon_rajeev_20261130/ch04_visual_review_gallery_20261130.html"
output.write_text("\n".join(document), encoding="utf-8")
print(f"Wrote {output}; {len(cards)} items")
