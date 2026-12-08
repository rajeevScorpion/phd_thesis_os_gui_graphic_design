"""Bento overview plates of a screened image collection: one artefact type, one band per decade, A4 pages.

Usage: python build_corpus_plates.py <intake folder>[,<intake folder>...] <kind> [<kind> ...]
Reads pins_manifest.csv, review_*.csv and duplicates.csv in each intake folder. Writes, per kind, images sized for an A4
portrait Word page (16 cm wide at 300 dpi, at most 22 cm tall) plus a caption text file with computed counts:
figures/corpus_plates/<intake>_<kind>_p<n>.png and <intake>_<kind>_caption.txt (git-ignored local copies).
Plates carry no internal IDs (DEC-022). Large tiles: year printed or stated in the source or a specific context
cue; small tiles: year estimated from appearance only. Included: keep = y and not concept.
"""
import csv, sys
from collections import defaultdict
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

root = Path(__file__).resolve().parents[2]
intakes = [Path(p).resolve() for p in sys.argv[1].split(',')]  # comma-separated intake folders form one plate set
name = intakes[0].name + ('_combined' if len(intakes) > 1 else '')
LABEL = {'film_poster': 'Film posters', 'other_poster': 'Posters', 'print_ad': 'Print advertisements',
         'editorial_cover': 'Magazine covers', 'logo_evolution': 'Logo evolution sets',
         'logo_before_after': 'Logo redesigns (before and after)', 'identity': 'Identities',
         'signage': 'Signage', 'billboard': 'Billboards and hoardings', 'packaging': 'Packaging',
         'ui_or_web': 'Interface and web graphics', 'tv_graphic': 'Television graphics and idents', 'other_graphic': 'Other graphic work',
         'score_bug': 'Sports score bugs', 'scorecard': 'Sports scorecards and results graphics',
         'lower_third': 'Sports lower thirds', 'event_identity': 'Sports event identities',
         'broadcast_ident': 'Sports broadcaster idents and promos', 'graphics_evolution': 'Broadcast graphics evolution sets'}
SETS = ('logo_evolution', 'logo_before_after', 'graphics_evolution')  # one image spans many years, so no single decade
DPI = 300
W, H_MAX = 1890, 2598           # 16 cm x 22 cm at 300 dpi
LAB, COLS, GAP = 250, 8, 6      # decade label column, small-tile columns, gap between tiles
C = (W - LAB) // COLS           # small tile edge (205 px, about 1.7 cm)
LINE = 2 * C + 14               # one line = two small rows or one large tile

MANIFESTS = {'pins_manifest.csv': 'Pinterest', 'image_manifest.csv': 'Google Images'}  # Pinterest or Google intake
man = {d: next(m for m in MANIFESTS if (d / m).exists()) for d in intakes}
uid = lambda r: r.get('pin_local_id') or r['local_id']
files = {uid(r): d / r['file'] for d in intakes
         for r in csv.DictReader(open(d / man[d], encoding='utf-8')) if r['file']}
rows = [r for d in intakes for p in sorted(d.glob('review_*.csv')) for r in csv.DictReader(open(p, encoding='utf-8'))]
for r in rows:
    r['pin_local_id'] = uid(r)
source = ' and '.join(sorted({MANIFESTS[m] for m in man.values()}))
ids = [r['pin_local_id'] for r in rows]
assert len(ids) == len(set(ids)), 'duplicate IDs across review files'
assert set(ids) <= set(files), 'review IDs missing from manifest'
# confirmed repins of the same artefact; images are kept, plates show one
dups = {r['duplicate_id'] for d in intakes if (d / 'duplicates.csv').exists()
        for r in csv.DictReader(open(d / 'duplicates.csv', encoding='utf-8'))}
font = lambda s, b=False: ImageFont.truetype(f"C:/Windows/Fonts/arial{'bd' if b else ''}.ttf", s)


def decade(kind, est):
    if kind in SETS:
        return 'Sets'
    ys = [int(y) for y in est.replace('–', '-').split('-') if y.strip().isdigit()]
    if not ys:
        return None
    mid = sum(ys) // len(ys)
    return 'Before 1970' if mid < 1970 else f'{mid // 10 * 10}s'


def thumb(f, w, h):
    p = f
    if p.suffix.lower() == '.heic':
        p = p.with_name(p.stem + '_736x.jpg')
    im = Image.open(p).convert('RGB')
    im.thumbnail((w - GAP, h - GAP), Image.LANCZOS)  # contain, never crop: the tile shows the whole artefact
    cell = Image.new('RGB', (w - GAP, h - GAP), '#eef0f2')
    cell.paste(im, ((cell.width - im.width) // 2, (cell.height - im.height) // 2))
    return cell


for kind in sys.argv[2:]:
    sel = [r for r in rows if r['kind'] == kind and r['keep'] == 'y' and r['is_concept'] != 'y'
           and r['pin_local_id'] not in dups]
    dated = lambda r: r['year_basis'] in ('source_stated', 'context_cue')
    bands, undated = defaultdict(list), 0
    for r in sel:
        d = decade(kind, r['year_estimate'])
        if d is None:
            undated += 1
        else:
            bands[d].append(r)
    order = sorted(bands, key=lambda d: -1 if d in ('Before 1970', 'Sets') else int(d[:4]))
    lines = []  # (label, units); a unit is ('L', row) or ('S', [row, row?])
    for d in order:
        big, small = [r for r in bands[d] if dated(r)], [r for r in bands[d] if not dated(r)]
        pairs = [small[i:i + 2] for i in range(0, len(small), 2)]
        step = max(1, len(pairs) // (len(big) + 1)) if big else 0
        units, bi = [], 0
        for i, pr in enumerate(pairs):  # spread large tiles evenly through the small ones
            if bi < len(big) and step and i % step == 0:
                units.append(('L', big[bi])); bi += 1
            units.append(('S', pr))
        units += [('L', b) for b in big[bi:]]
        line, width, first = [], 0, True
        for u in units:
            w = 2 if u[0] == 'L' else 1
            if width + w > COLS:
                lines.append((d if first else f'{d} (cont.)', line)); line, width, first = [], 0, False
            line.append(u); width += w
        lines.append((d if first else f'{d} (cont.)', line))
    per_page = (H_MAX - 20) // LINE
    pages = [lines[i:i + per_page] for i in range(0, len(lines), per_page)]
    out = root / 'figures' / 'corpus_plates'
    out.mkdir(parents=True, exist_ok=True)
    for n, page in enumerate(pages, 1):
        im = Image.new('RGB', (W, len(page) * LINE + 10), 'white'); dr = ImageDraw.Draw(im)
        y = 10
        for label, units in page:
            dr.line((0, y - 6, W, y - 6), fill='#c9d1d9', width=2)
            dr.text((0, y + 4), label.replace(' (cont.)', ''), font=font(40, True), fill='#162d42')
            if label.endswith('(cont.)'):
                dr.text((0, y + 54), 'continued', font=font(28), fill='#5a6b7a')
            x = LAB
            for t, it in units:
                if t == 'L':
                    im.paste(thumb(files[it['pin_local_id']], 2 * C, 2 * C), (x, y)); x += 2 * C
                else:
                    for j, r in enumerate(it):
                        im.paste(thumb(files[r['pin_local_id']], C, C), (x, y + j * C))
                    x += C
            y += LINE
        im.save(out / f'{name}_{kind}_p{n}.png', dpi=(DPI, DPI), optimize=True)
    n_big = sum(1 for r in sel if dated(r))
    india = sum(1 for r in sel if r['india'] == 'y')
    cap = (f"{LABEL.get(kind, kind)}: screened collection by decade ({len(pages)} page(s)). {len(sel)} items shown "
           f"after first-sort screening, not yet coded; {india} made for India. Large tiles ({n_big}): year printed on "
           f"the artefact, stated in the source or given by a specific context cue; context-cue years and compiled "
           f"timelines are not yet verified against dated originals. Small tiles ({len(sel) - n_big}): year estimated "
           f"from appearance only. Concept, AI-generated and illegible items and detected repins of the same artefact "
           f"excluded; some near-duplicates may remain"
           + (f"; {undated} item(s) without a year estimate not shown" if undated else '')
           + f". Source: images collected from {source} searches, December 2026.")
    (out / f'{name}_{kind}_caption.txt').write_text(cap, encoding='utf-8')
    print(kind, 'shown', len(sel), 'large', n_big, 'pages', len(pages), {d: len(bands[d]) for d in order})
