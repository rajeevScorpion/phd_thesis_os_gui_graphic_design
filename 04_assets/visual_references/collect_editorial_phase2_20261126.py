"""Retrieve individual archive pages for a bounded magazine-cover intake."""
import hashlib
import json
from io import BytesIO
from pathlib import Path
from urllib.parse import quote

import requests
from PIL import Image

items = (
    ("EDP-003", "india-today-25-december-2000"),
    ("EDP-004", "DigitAugust2001"),
    ("EDP-005", "DigitFebruary2004"),
    ("EDP-006", "DigitJune2005"),
    ("EDP-007", "outlook-27-december-2010"),
    ("EDP-008", "wired-magazine-september-2014"),
    ("EDP-009", "wired-magazine-november-2014"),
    ("EDP-010", "DigitApril2016"),
)
root = Path(__file__).resolve().parent
out = root / "incoming_unregistered" / "editorial_phase2_20261126"
out.mkdir(parents=True, exist_ok=True)
manifest = []
for candidate, item in items:
    print("START", candidate, item, flush=True)
    record = {"candidate": candidate, "item": item, "item_page": f"https://archive.org/details/{item}"}
    try:
        response = requests.get(f"https://archive.org/metadata/{item}", timeout=25)
        response.raise_for_status()
        info = response.json()
        meta = info.get("metadata", {})
        record.update({key: meta.get(key) for key in ("title", "date", "creator", "language")})
        archives = [entry["name"] for entry in info.get("files", []) if entry["name"].endswith("_jp2.zip")]
        if len(archives) != 1:
            raise ValueError("Expected one page-image archive, found " + str(len(archives)))
        archive = archives[0]
        base = archive[:-len("_jp2.zip")]
        member = f"{base}_jp2/{base}_0000.jp2"
        url = f"https://archive.org/download/{quote(item)}/{quote(archive)}/{quote(member, safe='')}"
        response = requests.get(url, timeout=55)
        response.raise_for_status()
        image = Image.open(BytesIO(response.content))
        image.load()
        if image.format != "JPEG2000":
            raise ValueError("Unexpected format " + str(image.format))
        original = f"{candidate.lower()}_{item}.jp2"
        preview = f"{candidate.lower()}_{item}_view.png"
        (out / original).write_bytes(response.content)
        record.update({"direct_url": url, "original": original, "preview": preview,
                       "width": image.width, "height": image.height,
                       "sha256": hashlib.sha256(response.content).hexdigest(), "status": "retrieved"})
        image.thumbnail((900, 1300))
        image.save(out / preview)
        print("OK", candidate, record["width"], record["height"], record["sha256"], flush=True)
    except (requests.RequestException, OSError, ValueError, KeyError) as exc:
        record.update({"status": "failed", "error": str(exc)})
        print("FAILED", candidate, str(exc), flush=True)
    manifest.append(record)
    (out / "retrieval_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
