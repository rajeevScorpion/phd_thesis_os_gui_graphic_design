"""Verify outdoor candidates and write a local-image review gallery."""
import hashlib
import json
from pathlib import Path
from PIL import Image

root = Path(__file__).resolve().parent
folder = root / 'incoming_unregistered/outdoor_20261126'
records = json.loads((folder / 'retrieval_manifest.json').read_text(encoding='utf-8'))
info = {
    'OUT-002': ('Spotify roadside billboard', 'SRC-0089', '2019 campaign; location and photograph date unverified', 'Apparent installed billboard, with text and geometric colour blocks. Check exact site, physical medium and date.'),
    'OUT-003': ('Spotify road gantry', 'SRC-0089', '2019 campaign; photograph date unverified', 'Apparent installed overhead banner; street names appear in image, but exact location needs checking.'),
    'OUT-004': ('Spotify cab-driver billboard', 'SRC-0089', '2019 campaign; photograph date and location unverified', 'Clear apparent installed billboard; typography, shape and illustration visible. Confirm site and physical medium.'),
    'OUT-005': ('Spotify footbridge banner', 'SRC-0089', '2019 campaign; photograph date and exact site unverified', 'Apparent physical banner; small copy and detail are soft. Place names in the ad do not prove installation location.'),
    'OUT-006': ('Swiggy campaign artwork, cropped', 'SRC-0090', '2022 campaign; image date unknown', 'Cropped artwork, not installation evidence. Retain as contextual lead; OUT-010 is a fuller version.'),
    'OUT-007': ('Amul Worli hoarding', 'SRC-0091', 'April 2012 per caption; image date unverified', 'Hold: 320 × 205 is too small for reliable close reading. Image credited to Global Advertiser by publication.'),
    'OUT-008': ('Amul Mumbai hoarding', 'SRC-0092', 'Source page 16 May 2012; exact installation and photo date unverified', 'Apparent physical hoarding; modest resolution. Verify exact site, campaign year and creator.'),
    'OUT-009': ('Swiggy outdoor hoarding', 'SRC-0093', 'October 2022 campaign; exact installation and photograph date unverified', 'Apparent physical hoarding in an unspecified city; moderate resolution. Source reports launch across three cities.'),
    'OUT-010': ('Swiggy campaign artwork', 'SRC-0093', 'October 2022 campaign; image date unknown', 'More complete artwork view related to OUT-009; not an additional independent campaign. Verify exact version and print deployment.'),
}
good = [r for r in records if r['status'] == 'retrieved']
assert set(info) == {r['candidate'] for r in good} and len(good) == 9
out = ['---', 'status: research candidates; not accepted cases', 'created: 2026-11-26', '---', '', '# Outdoor advertising: first collection tranche', '',
       'Nine locally stored images depict Indian campaigns by Amul, Spotify and Swiggy. They include apparent installed hoardings, a footbridge banner and two versions of campaign artwork. Several are related variants: four Spotify images are one 2019 campaign and three Swiggy images are one 2022 campaign. They are not nine independent cases. Their dates, sites, physical media and creator credits remain to be checked before final inclusion.', '',
       'Searches on 26 November 2026 used web and image search: `site:afaqs.com Frooti outdoor hoarding campaign 2019 photo advertising`, `Amul outdoor advertising hoarding campaign 2016 Mumbai photos billboards`, `India billboard outdoor campaign Swiggy 2022 why is this a Swiggy ad billboard image`, and image queries `Amul Mumbai billboard hoarding 2015 photograph` and `Swiggy billboard hoarding india 2022 why is this a swiggy ad`. Search was selective, not exhaustive. The cited pages below were read in English; related project-level dating does not establish individual photo dates.', '',
       'OUT-001 is a 2008 Amul Flickr lead whose direct image request returned 403; no image was downloaded, and it is not counted. OUT-007 is a low-resolution hold. No source-page screenshots were captured. Originals and preview derivatives are local and Git-ignored; select an image to open its downloaded original. Rights status is unknown except the Flickr lead, whose page states all rights reserved. Final thesis reproduction needs separate review.', '',
       '| Candidate | Source and date | Assessment |', '|---|---|---|']
for rec in good:
    id = rec['candidate']
    title, src, date, assessment = info[id]
    orig = folder / rec['original']
    assert hashlib.sha256(orig.read_bytes()).hexdigest() == rec['sha256']
    with Image.open(orig) as im:
        assert im.size == (rec['width'], rec['height'])
        im.verify()
    assert (folder / rec['preview']).exists()
    out.append(f'| {id}: {title} | [{src}]({rec["source_page"]}); {date} | {assessment} |')
out += ['', '## Browse the images', '']
for rec in good:
    id = rec['candidate']
    title = info[id][0]
    prefix = 'incoming_unregistered/outdoor_20261126/'
    out += [f'### {id}: {title}', '', f'[![{title}]({prefix}{rec["preview"]})]({prefix}{rec["original"]})', '',
            f'[Source page]({rec["source_page"]}) · [Direct image]({rec["direct_url"]}) · Original {rec["width"]} × {rec["height"]} · SHA-256 `{rec["sha256"]}`', '']
(root / 'outdoor_inventory_20261126.md').write_text('\n'.join(out), encoding='utf-8', newline='\n')
print('Verified nine originals and previews; one additional image request failed (403).')
