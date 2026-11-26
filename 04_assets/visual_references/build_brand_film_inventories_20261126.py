"""Build review galleries and verify locally preserved intake manifests."""
import hashlib
import json
from pathlib import Path
from PIL import Image

root = Path(__file__).resolve().parent
folders = ('branding_phase3_20261126', 'prominent_and_film_20261126')
records = {}
for folder in folders:
    base = root / 'incoming_unregistered' / folder
    for rec in json.loads((base / 'retrieval_manifest.json').read_text(encoding='utf-8')):
        assert rec['status'] == 'retrieved', rec
        path = base / rec['original']
        assert hashlib.sha256(path.read_bytes()).hexdigest() == rec['sha256'], rec['candidate']
        with Image.open(path) as im:
            assert im.size == (rec['width'], rec['height']), rec['candidate']
            im.verify()
        assert (base / rec['preview']).is_file()
        assert rec['candidate'] not in records
        rec['folder'] = folder
        records[rec['candidate']] = rec
assert len(records) == 22
assert len({r['sha256'] for r in records.values()}) == 22

# Date is the source's project, campaign or film date unless expressly stated;
# it is not automatically the specific artefact, installation or photograph date.
info = {
 'BRP-001': ('Lila business card', '2012 project; exact card and photo date unknown', 'SRC-0071', 'Secondary comparison; contact information visible; confirm production.'),
 'BRP-002': ('Lila garment tags', '2012 project; exact tag and photo date unknown', 'SRC-0071', 'Same identity as BRP-001; text-light contrast; confirm production.'),
 'BRP-003': ('Teabox packaging prototypes', '2015 rebrand; prototype date unknown', 'SRC-0072', 'Prototype, not verified commercial deployment; modest resolution.'),
 'BRP-004': ('Teabox packet view', '2015 rebrand; exact packet and photo date unknown', 'SRC-0072', 'Same project; small and tilted; deployment unverified.'),
 'BRP-005': ('Partners’ Forum booklet', '2018 event; print and photo dates unknown', 'SRC-0074', 'Secondary institutional example; verify physical production.'),
 'BRP-006': ('Bihar Museum tickets', '2015 appears on pictured tickets; production and photo date unverified', 'SRC-0075', 'Secondary institutional example; may be mock-up.'),
 'BRP-007': ('Bihar Museum brochure', 'Project and photo date unknown', 'SRC-0075', 'Same project as BRP-006; verify physical production.'),
 'BRP-008': ('Partners’ Forum folder', '2018 event; physical production and photo date unknown', 'SRC-0074', 'Same project as BRP-005; typography and illustration.'),
 'BRP-009': ('Renishaw guidelines cover', '2001 project per designer; exact application and photo date unknown', 'SRC-0076', 'Secondary industrial-brand example; verify production.'),
 'BRP-010': ('Renishaw business card', '2001 project per designer; exact card and photo date unknown', 'SRC-0076', 'Same identity as BRP-009; public contact information visible.'),
 'BRP-011': ('Renishaw brochure', '2001 project per designer; exact brochure and photo date unknown', 'SRC-0076', 'Same identity as BRP-009; verify print and legibility.'),
 'BRP-012': ('Xinet stationery', 'Recognition listed from 1996; exact creation and photo date unknown', 'SRC-0077', 'Pre-1998 contextual contrast only; modest resolution.'),
 'BRP-013': ('Tata annual-report identity collage', '1999 identity launch; montage depicts 1998–99 and 1999–2000 reports', 'SRC-0078', 'Priority national brand; retrospective montage; verify each report and image date.'),
 'BRP-014': ('Tata emblem application', '1999 identity launch; application and photograph date unknown', 'SRC-0078', 'Same project as BRP-013; comparatively sparse typography.'),
 'BRP-015': ('Tata identity components', '1999 identity launch; component and photograph date unknown', 'SRC-0078', 'Same project as BRP-013; physical production versus mock-up not established.'),
 'BRP-016': ('Tata identity manual', 'Manual depicts January 2000; object and image date unverified', 'SRC-0078', 'Same project as BRP-013; confirm a physical copy and date.'),
 'BRP-017': ('Mastercard report designs', '2016 rebrand; specific production date unverified', 'SRC-0080', 'Hold as development image: covers show June and September 2016 but article is July 2016; possible mock-ups.'),
 'BRP-018': ('Coca-Cola Real Magic outdoor image', '2021 campaign; installation and photograph date unknown', 'SRC-0081', 'Hold for higher-resolution and deployment verification; 400 × 400 image.'),
 'MOV-001': ('Lagaan US one-sheet', 'Film 2001; this poster version date disputed', 'SRC-0082', 'Hold: image says Academy Award nominee, announced in 2002 (SRC-0083/0084); seller year is not proof of poster date.'),
 'MOV-002': ('3 Idiots poster', '2009 film and archive date; specific poster issue unverified', 'SRC-0085', 'Priority: prominent title, handwriting and illustration; verify print version and designer.'),
 'MOV-003': ('The Matrix US one-sheet', '1999 film and seller listing; poster version unverified', 'SRC-0086', 'Priority international comparison; photographic layout with title and visual lines.'),
 'MOV-004': ('Barbie US one-sheet', '2023 film and seller listing; poster version unverified', 'SRC-0087', 'Priority: dimensional lettering, colour and composition; verify print version and designer.'),
}
assert set(info) == set(records)

def gallery(filename, ids, title, intro):
    out = ['---', 'status: research candidates; not accepted cases', 'created: 2026-11-26', '---', '', '# ' + title, '', intro, '', 'Accessed 2026-11-26; all listed source pages were checked as English. These are collected images for research review, with reproduction status unknown. Source images and preview derivatives are local and Git-ignored: back up separately. Each preview links to the unchanged downloaded file. No image is a final thesis figure, and related views are not independent cases.', '', 'Search used English-language project, brand and campaign searches and image-search leads; see the collection plan and retrieval scripts. Seller and design-archive dates require independent corroboration. No source-page screenshots were captured.', '', '## Candidate details', '', '| Candidate | Project or film date and caveat | Source | Quality and verification |', '|---|---|---|---|']
    for id in ids:
        title_, date, source, note = info[id]
        rec = records[id]
        out.append(f'| {id}: {title_} | {date} | [{source}]({rec["source_page"]}) | {note} |')
    out += ['', '## Browse images', '']
    for id in ids:
        rec = records[id]
        title_ = info[id][0]
        base = 'incoming_unregistered/' + rec['folder'] + '/'
        out += [f'### {id}: {title_}', '', f'[![{title_}]({base}{rec["preview"]})]({base}{rec["original"]})', '', f'[Source page]({rec["source_page"]}) · [Direct image]({rec["direct_url"]}) · Original {rec["width"]} × {rec["height"]} · SHA-256 `{rec["sha256"]}`', '']
    (root / filename).write_text('\n'.join(out), encoding='utf-8', newline='\n')

brand_ids = [f'BRP-{n:03}' for n in list(range(13, 19)) + list(range(1, 13))]
film_ids = [f'MOV-{n:03}' for n in range(1, 5)]
gallery('branding_phase3_inventory.md', brand_ids, 'Branding and identity: collection tranche', 'Eighteen locally preserved images cover nine identity projects, including priority leads for Tata, Mastercard and Coca-Cola. Several smaller projects are retained as secondary comparisons. Teabox packaging overlaps the packaging category; choose one unit of analysis later rather than counting it twice. Actual physical use is not established for every image.')
gallery('movie_poster_inventory.md', film_ids, 'Film posters: first collection tranche', 'Four locally preserved poster images cover Indian and international films. They belong to the existing advertising and campaign-art category; they do not create a sixth category. They are candidates for analysis of lettering, graphics and whole composition. A film release year is not necessarily the date of a particular poster or edition.')
print('Verified 22 originals and 22 previews; no duplicate original hashes; generated two galleries.')
