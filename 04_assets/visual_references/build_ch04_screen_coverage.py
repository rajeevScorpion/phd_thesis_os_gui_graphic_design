"""Count the exploratory media screen by decade and media stratum; these are not population estimates."""
import csv
from collections import Counter
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

here = Path(__file__).parent
with (here / 'ch04_decade_exploratory_codes_20261201.csv').open(encoding='utf-8', newline='') as f:
    rows = list(csv.DictReader(f))
ids = [r['visual_id'] for r in rows]
if len(ids) != len(set(ids)):
    raise ValueError('Duplicate visual IDs in exploratory screen')
order = ['1990s', '2000s', '2010s', '2020s']
strata = [('editorial', '#3b6e9a'), ('advertising', '#c9822b'), ('branding', '#6a9a4b'),
          ('packaging', '#9a4b78'), ('environmental graphics', '#4b9a95')]
stratum = lambda r: r['category'].split(':')[0].strip()
unknown = {stratum(r) for r in rows} - {s for s, _ in strata}
if unknown:
    raise ValueError(f'Unmapped strata: {unknown}')
counts = Counter((r['decade'], stratum(r)) for r in rows)
dated = [r for r in rows if r['decade'] in order]
totals = {p: sum(counts[p, s] for s, _ in strata) for p in order}
assert sum(totals.values()) == len(dated)

im = Image.new('RGB', (1600, 900), 'white'); d = ImageDraw.Draw(im)
large = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 38)
font = ImageFont.truetype('C:/Windows/Fonts/arial.ttf', 30)
small = ImageFont.truetype('C:/Windows/Fonts/arial.ttf', 26)
d.text((70, 35), 'Exploratory screen: candidate units by decade and medium', font=large, fill='#162d42')
d.text((70, 95), f'{len(dated)} dated units; purposive pilot, not a population estimate', font=font, fill='#344b5d')
x0, bar_max = 240, 1180
scale = bar_max / max(totals.values())
for i, period in enumerate(order):
    y = 185 + i * 120
    d.text((70, y + 10), period, font=font, fill='#162d42')
    x = x0
    for s, colour in strata:
        w = round(counts[period, s] * scale)
        if w:
            d.rectangle((x, y, x + w - 2, y + 55), fill=colour)
        x += w
    d.text((x + 18, y + 10), str(totals[period]), font=font, fill='#162d42')
lx = 70
for s, colour in strata:
    d.rectangle((lx, 690, lx + 26, 716), fill=colour)
    d.text((lx + 36, 688), s, font=small, fill='#162d42')
    lx += 36 + d.textlength(s, font=small) + 40
undated = len(rows) - len(dated)
note = 'Dates are provisional; related issues and rights require further checks.'
if undated:
    note += f' {undated} undated unit(s) not shown.'
d.text((70, 780), note, font=small, fill='#344b5d')
im.save(here / 'ch04_screen_coverage.png')
print('Units:', len(rows), 'By decade:', totals, 'By stratum:', Counter(stratum(r) for r in rows))
