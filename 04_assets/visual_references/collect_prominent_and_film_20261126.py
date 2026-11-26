"""Collect selected prominent-brand and film-poster leads, preserving originals."""
import hashlib
import json
from io import BytesIO
from pathlib import Path
import requests
from PIL import Image

items = (
    ("BRP-013", "tata_a", "https://eumo.in/eumo-work/tata-integrated-group-corporate-identity", "https://framerusercontent.com/images/OZuISVdne1ablaJsuTrJHP1A.png?height=1536&width=2752"),
    ("BRP-014", "tata_b", "https://eumo.in/eumo-work/tata-integrated-group-corporate-identity", "https://framerusercontent.com/images/to6ZV1qJun1CLx2MYX1wMrBwJxA.png?height=1536&width=2752"),
    ("BRP-015", "tata_c", "https://eumo.in/eumo-work/tata-integrated-group-corporate-identity", "https://framerusercontent.com/images/fYjrRdrrhJ7oT9WGWfoCcpA16zU.png?height=1536&width=2752"),
    ("BRP-016", "tata_d", "https://eumo.in/eumo-work/tata-integrated-group-corporate-identity", "https://framerusercontent.com/images/dRO4jQafdEKZkAcmdscccC4fQ8.png?height=1080&width=1920"),
    ("BRP-017", "mastercard_reports", "https://eyeondesign.aiga.org/pentagrams-michael-bierut-geeks-out-over-the-color-theory-behind-the-new-mastercard-logo/", "https://eyeondesign.aiga.org/wp-content/uploads/2016/07/Mastercard_Pentagram_Press-11-1068x800.jpg"),
    ("BRP-018", "cocacola_real_magic", "https://www.retailnews.ie/news-and-views/-the-coca-cola-company-unveils-new-global-brand-platform-for-coca-cola-trademark/", "https://www.retailnews.ie/contentFiles/components/gdNews/22/large/CCRealMagic.png"),
    ("MOV-001", "lagaan_2001", "https://posteritati.com/poster/16008/lagaan-once-upon-a-time-in-india-original-2001-us-one-sheet-movie-poster", "https://cdn.posteritati.com/posters/000/000/008/422/lagaan-once-upon-a-time-in-india-md-web.jpg"),
    ("MOV-002", "three_idiots_2009", "https://peoplesgdarchive.org/item/12184/film-poster-3-idiots-2009", "https://thumbs.peoplesgdarchive.org/static/media-items/image/29036/upto-1440x2560/65d10035/1/3-idiots-best-bollywood-movies-of-the-2000s-scaled.jpg"),
    ("MOV-003", "matrix_1999", "https://posteritati.com/poster/40712/the-matrix-original-1999-us-one-sheet-movie-poster", "https://cdn.posteritati.com/posters/000/000/065/179/the-matrix-md-web.jpg"),
    ("MOV-004", "barbie_2023", "https://posteritati.com/poster/59693/barbie-original-2023-us-one-sheet-movie-poster", "https://cdn.posteritati.com/posters/000/000/072/702/barbie-md-web.jpg"),
)
root = Path(__file__).resolve().parent
out = root / "incoming_unregistered" / "prominent_and_film_20261126"
out.mkdir(parents=True, exist_ok=True)
formats = {"JPEG": ".jpg", "PNG": ".png", "WEBP": ".webp"}
manifest = []
for candidate, label, page, url in items:
    record = {"candidate": candidate, "label": label, "source_page": page, "direct_url": url}
    print("START", candidate, flush=True)
    try:
        response = requests.get(url, timeout=35, headers={"User-Agent": "Mozilla/5.0"})
        response.raise_for_status()
        im = Image.open(BytesIO(response.content))
        im.load()
        if im.format not in formats:
            raise ValueError("Unexpected format " + str(im.format))
        digest = hashlib.sha256(response.content).hexdigest()
        original = out / (candidate.lower() + "_" + label + formats[im.format])
        if original.exists() and hashlib.sha256(original.read_bytes()).hexdigest() != digest:
            raise ValueError("Existing original differs; refusing overwrite")
        if not original.exists():
            original.write_bytes(response.content)
        preview = out / (candidate.lower() + "_" + label + "_view.png")
        record.update({"original": original.name, "preview": preview.name, "width": im.width,
                       "height": im.height, "format": im.format, "sha256": digest, "status": "retrieved"})
        im.thumbnail((1000, 900))
        im.save(preview)
        print("OK", candidate, record["width"], record["height"], digest, flush=True)
    except (requests.RequestException, OSError, ValueError) as exc:
        record.update({"status": "failed", "error": str(exc)})
        print("FAILED", candidate, str(exc), flush=True)
    manifest.append(record)
    (out / "retrieval_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
