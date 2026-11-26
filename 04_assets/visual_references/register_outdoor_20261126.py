"""Register saved outdoor image URLs once in the existing visual ledger."""
import importlib.util
from pathlib import Path

root = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('outdoor', root / 'build_outdoor_inventory_20261126.py')
outdoor = importlib.util.module_from_spec(spec)
spec.loader.exec_module(outdoor)
ledger = root / 'visual_source_url_ledger.md'
text = ledger.read_text(encoding='utf-8')
marker = 'Record the actual access date, not an inferred date.'
assert text.count(marker) == 1 and '| OUT-002 |' not in text
rows = []
for rec in outdoor.good:
    id = rec['candidate']
    title, source, date, note = outdoor.info[id]
    rows.append(f'| {id} | {title} | See {source}; individual credit not verified | {date} | {rec["source_page"]} | {rec["direct_url"]} | 2026-11-26 | Not captured | {source}; no VIS | Unknown; research reference | {note} Original, preview and checksum in `outdoor_inventory_20261126.md`. |')
ledger.write_text(text.replace(marker, '\n'.join(rows) + '\n\n' + marker), encoding='utf-8', newline='\n')
print('Registered', len(rows), 'outdoor image URLs.')
