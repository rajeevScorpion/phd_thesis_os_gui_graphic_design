"""Count the exploratory media screen by decade; these are not population estimates."""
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
counts = Counter(r['decade'] for r in rows)
im = Image.new('RGB', (1600, 850), 'white'); d = ImageDraw.Draw(im)
large = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 38)
font = ImageFont.truetype('C:/Windows/Fonts/arial.ttf', 31)
d.text((70,35), 'Exploratory screen: items reviewed by decade', font=large, fill='#162d42')
d.text((70,95), f'{len(rows)} candidate images; purposive pilot, not a population estimate',font=font,fill='#344b5d')
for i,period in enumerate(order):
    y=185+i*135; n=counts[period]
    d.text((70,y),period,font=font,fill='#162d42')
    d.rectangle((240,y,240+n*180,y+55),fill='#497da5')
    d.text((265+n*180,y+8),str(n),font=font,fill='#162d42')
d.text((70,760),'Dates are provisional; related issues and rights require further checks.',font=font,fill='#344b5d')
im.save(here/'ch04_screen_coverage.png')
print('Items:',len(rows),'By decade:',dict(counts))
