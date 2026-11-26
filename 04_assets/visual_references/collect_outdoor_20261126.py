"""Save specific outdoor-ad image files from English-language source pages."""
import hashlib
import json
from io import BytesIO
from pathlib import Path

import requests
from PIL import Image

items = [
    ('OUT-001', 'amul_jodhaa_akbar', 'https://www.flickr.com/photos/xwelhamite/2329550460', 'https://live.staticflickr.com/2325/2329550460_ec2ded6eca.jpg'),
    ('OUT-002', 'spotify_roadside', 'https://harshhede.work/work/there-s-a-playlist-for-that', 'https://cdn.sanity.io/images/9wkzclft/production/bee7d2bcf8ed1f487d58226490355164fc4c4988-1596x932.png?auto=format&q=74&w=2000'),
    ('OUT-003', 'spotify_gantry', 'https://harshhede.work/work/there-s-a-playlist-for-that', 'https://cdn.sanity.io/images/9wkzclft/production/1c7ebeec024bdc318d7ba66007ca1ae99888ef09-1796x900.png?auto=format&q=74&w=2000'),
    ('OUT-004', 'spotify_cab', 'https://harshhede.work/work/there-s-a-playlist-for-that', 'https://cdn.sanity.io/images/9wkzclft/production/5b0d8a5f3d5a6dfb8b61897538cff82b6abd2bf9-1278x1278.png?auto=format&q=74&w=2000'),
    ('OUT-005', 'spotify_footbridge', 'https://harshhede.work/work/there-s-a-playlist-for-that', 'https://cdn.sanity.io/images/9wkzclft/production/409dab19304cb978a984a1446b2e48cc2e5add4d-1452x812.png?auto=format&q=74&w=2000'),
    ('OUT-006', 'swiggy_campaign', 'https://www.socialsamosa.com/2022/10/campaign-release-why-is-this-a-swiggy-ad/', 'https://img-cdn.publive.online/fit-in/1280x960/filters:format(webp)/socialsamosa/media/post_banners/JDWXoJIU2QK1TVcMbDyL.jpg'),
    ('OUT-007', 'amul_worli_2012', 'https://caravanmagazine.in/reportage/toast-masters', 'https://lh3.googleusercontent.com/TyjKDtZ7l991wLEb9VT3ZgxBRtWfLir3YF8TX7J3A4rN4kMpD5RFZCXa6C27Eusiuk8mra_tyFnHeuNzOjLCMF1-qw=s320-rw'),
    ('OUT-008', 'amul_mumbai', 'https://billboardsandoutdooradvertising.wordpress.com/2012/05/16/billboard-advertising-agency-in-mumbai-global-advertisers/', 'https://outofhomemedia.files.wordpress.com/2012/05/amul-hoarding-in-mumbai1.jpg?h=553&w=486'),
    ('OUT-009', 'swiggy_hoarding', 'https://campaignbriefasia.com/2022/10/17/talented-india-launches-why-is-this-a-swiggy-ad-campaign-for-online-platform-swiggy/', 'https://campaignbriefasia.com/wp-content/uploads/sites/2/2022/10/WHY-IS-THIS-A-SWIGGY-AD-ooh1.jpg'),
    ('OUT-010', 'swiggy_full_artwork', 'https://campaignbriefasia.com/2022/10/17/talented-india-launches-why-is-this-a-swiggy-ad-campaign-for-online-platform-swiggy/', 'https://campaignbriefasia.com/wp-content/uploads/sites/2/2022/10/WHY-IS-THIS-A-SWIGGY-AD.jpg'),
]
root = Path(__file__).resolve().parent / 'incoming_unregistered/outdoor_20261126'
root.mkdir(parents=True, exist_ok=True)
manifest = []
for candidate, label, page, url in items:
    rec = {'candidate': candidate, 'label': label, 'source_page': page, 'direct_url': url}
    try:
        response = requests.get(url, timeout=12, headers={'User-Agent': 'Mozilla/5.0'})
        response.raise_for_status()
        im = Image.open(BytesIO(response.content))
        im.load()
        suffix = {'JPEG': '.jpg', 'PNG': '.png', 'WEBP': '.webp'}[im.format]
        original = root / (candidate.lower() + '_' + label + suffix)
        checksum = hashlib.sha256(response.content).hexdigest()
        if original.exists() and hashlib.sha256(original.read_bytes()).hexdigest() != checksum:
            raise ValueError('Different existing original; refusing overwrite')
        if not original.exists():
            original.write_bytes(response.content)
        preview = root / (candidate.lower() + '_' + label + '_view.png')
        rec.update({'original': original.name, 'preview': preview.name, 'width': im.width,
                    'height': im.height, 'sha256': checksum, 'status': 'retrieved'})
        im.thumbnail((1200, 900))
        im.save(preview)
        print(candidate, 'OK', rec['width'], rec['height'], flush=True)
    except (requests.RequestException, OSError, ValueError, KeyError) as exc:
        rec.update({'status': 'failed', 'error': str(exc)})
        print(candidate, 'FAILED', str(exc), flush=True)
    manifest.append(rec)
    (root / 'retrieval_manifest.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8', newline='\n')
