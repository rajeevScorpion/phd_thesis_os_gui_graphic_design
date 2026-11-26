"""Retrieve a bounded set of individually selected branding reference images."""
import hashlib
import json
from io import BytesIO
from pathlib import Path

import requests
from PIL import Image

items = (
    ("BRP-001", "lila_business_card", "https://www.studioeksaat.com/project/lila", "https://www.studioeksaat.com/wp-content/uploads/2026/05/business-card.jpg"),
    ("BRP-002", "lila_tags", "https://www.studioeksaat.com/project/lila", "https://www.studioeksaat.com/wp-content/uploads/2026/05/cloth-tags.jpg"),
    ("BRP-003", "teabox_prototypes", "https://www.teabox.com/blogs/still-steeping/teabox-brand-new-look", "https://cdn.shopify.com/s/files/1/2001/3521/files/still-steeping-teabox-brand-new-look-6.jpg"),
    ("BRP-004", "teabox_packets", "https://www.teabox.com/blogs/still-steeping/teabox-brand-new-look", "https://cdn.shopify.com/s/files/1/2001/3521/files/still-steeping-teabox-brand-new-look-7.jpg"),
    ("BRP-005", "forum_booklet", "https://thisislopez.com/project/partners-forum-2018", "https://thisislopez.com/wp-content/uploads/2021/09/lopez-design-partner-forum-2018-branding-editorial-design-book-cover-with-illustration.jpg"),
    ("BRP-006", "bihar_tickets", "https://thisislopez.com/project/awakening-the-glory-of-bihar", "https://thisislopez.com/wp-content/uploads/2021/09/Bihar-museum-ticket-wrist-brand-lopezdesign.webp"),
    ("BRP-007", "bihar_brochures", "https://thisislopez.com/project/awakening-the-glory-of-bihar", "https://thisislopez.com/wp-content/uploads/2021/09/three-fold-brochures-bihar-museum-lopez-design.webp"),
    ("BRP-008", "forum_folder", "https://thisislopez.com/project/partners-forum-2018", "https://thisislopez.com/wp-content/uploads/2021/09/lopez-design-partner-forum-2018-branding-docket-folder-design.jpg"),
    ("BRP-009", "renishaw_guidelines", "https://objectiveingenuity.com/portfolio/renishaw/", "https://objectiveingenuity.com/wp-content/uploads/2018/01/renishaw-01.jpg"),
    ("BRP-010", "renishaw_business_card", "https://objectiveingenuity.com/portfolio/renishaw/", "https://objectiveingenuity.com/wp-content/uploads/2018/01/renishaw-02.jpg"),
    ("BRP-011", "renishaw_brochure", "https://objectiveingenuity.com/portfolio/renishaw/", "https://objectiveingenuity.com/wp-content/uploads/2018/01/renishaw-25.jpg"),
    ("BRP-012", "xinet_stationery", "https://geechungdesign.com/portfolio/stationery-04.html", "https://geechungdesign.com/portfolio/images/stationery/stationery-04.jpg"),
)
root = Path(__file__).resolve().parent
out = root / "incoming_unregistered" / "branding_phase3_20261126"
out.mkdir(parents=True, exist_ok=True)
manifest = []
extensions = {"JPEG": ".jpg", "PNG": ".png", "WEBP": ".webp"}
for candidate, name, page, url in items:
    record = {"candidate": candidate, "name": name, "source_page": page, "direct_url": url}
    print("START", candidate, flush=True)
    try:
        response = requests.get(url, timeout=30, headers={"User-Agent": "Mozilla/5.0"})
        response.raise_for_status()
        image = Image.open(BytesIO(response.content))
        image.load()
        if image.format not in extensions:
            raise ValueError("Unsupported image format " + str(image.format))
        original = out / (candidate.lower() + "_" + name + extensions[image.format])
        digest = hashlib.sha256(response.content).hexdigest()
        if original.exists() and hashlib.sha256(original.read_bytes()).hexdigest() != digest:
            raise ValueError("Existing original differs; refusing to overwrite")
        if not original.exists():
            original.write_bytes(response.content)
        preview = out / (candidate.lower() + "_" + name + "_view.png")
        record.update({"original": original.name, "preview": preview.name, "sha256": digest,
                       "width": image.width, "height": image.height,
                       "format": image.format, "status": "retrieved"})
        image.thumbnail((1000, 900))
        image.save(preview)
        print("OK", candidate, image.format, record["width"], record["height"], digest, flush=True)
    except (requests.RequestException, OSError, ValueError) as exc:
        record.update({"status": "failed", "error": str(exc)})
        print("FAILED", candidate, str(exc), flush=True)
    manifest.append(record)
    (out / "retrieval_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
