"""Add one provenance-ledger entry per preserved branding/poster image."""
import importlib.util
from pathlib import Path

root = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('inventory', root / 'build_brand_film_inventories_20261126.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
ledger = root / 'visual_source_url_ledger.md'
text = ledger.read_text(encoding='utf-8')
marker = 'Record the actual access date, not an inferred date.'
assert text.count(marker) == 1
assert '| BRP-001 |' not in text and '| MOV-001 |' not in text
rows = []
for candidate in sorted(module.records):
    rec = module.records[candidate]
    title, date, src, note = module.info[candidate]
    gallery = 'branding_phase3_inventory.md' if candidate.startswith('BRP') else 'movie_poster_inventory.md'
    rows.append(f'| {candidate} | {title} | Creator not fully verified; see source | {date} | {rec["source_page"]} | {rec["direct_url"]} | 2026-11-26 | Not captured | {src}; no VIS | Unknown; research reference | {note} Original, checksum and preview in `{gallery}`. |')
text = text.replace(marker, '\n'.join(rows) + '\n\n' + marker)
ledger.write_text(text, encoding='utf-8', newline='\n')
print('Added', len(rows), 'traceable image ledger entries.')
