"""Verify the local editorial tranche and its tracked provenance references."""
import hashlib
import json
from pathlib import Path
from PIL import Image

root = Path(__file__).resolve().parent
data = root / "incoming_unregistered" / "editorial_phase2_20261126"
records = json.loads((data / "retrieval_manifest.json").read_text(encoding="utf-8"))
assert len(records) == 8 and all(record["status"] == "retrieved" for record in records)
records.extend((
    {"candidate": "EDP-011", "original": "edp-011_time_2021.jpg",
     "preview": "edp-011_time_2021_view.png", "width": 2363, "height": 3150,
     "sha256": "f06f566feb7403df8c2c4f3148ed02de437f0b9e4e8e3190f8af4beb90638fdf"},
    {"candidate": "EDP-012", "original": "edp-012_indiatoday_2022.jpg",
     "preview": "edp-012_indiatoday_2022.jpg", "width": 836, "height": 1174,
     "sha256": "b78e21e395199b99cd01d0520c62af100412a45abe9374bba2e441c955a6938f"},
))
inventory = (root / "editorial_phase2_inventory.md").read_text(encoding="utf-8")
ledger = (root / "visual_source_url_ledger.md").read_text(encoding="utf-8")
source_register = (root.parent.parent / "01_sources" / "source_register.md").read_text(encoding="utf-8")
hashes = set()
for index, record in enumerate(records):
    source = data / record["original"]
    digest = hashlib.sha256(source.read_bytes()).hexdigest()
    assert digest == record["sha256"] and digest not in hashes, record["candidate"]
    hashes.add(digest)
    with Image.open(source) as image:
        assert image.size == (record["width"], record["height"]), record["candidate"]
        image.verify()
    assert (data / record["preview"]).is_file()
    assert record["candidate"] in inventory and record["candidate"] in ledger
    assert f"SRC-{61 + index:04d}" in source_register
    assert digest in inventory
print(f"Verified {len(records)} distinct original images, dimensions, hashes, previews and register IDs.")
