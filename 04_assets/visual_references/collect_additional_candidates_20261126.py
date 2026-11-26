"""Retrieve a small, explicitly documented continuation of visual intake."""
from pathlib import Path
import hashlib
from io import BytesIO
import requests
from PIL import Image

out = Path(__file__).resolve().parent / "incoming_unregistered" / "cross_category_20261126"
out.mkdir(parents=True, exist_ok=True)
items = {
    "frooti_pentagram_2015.jpg": "https://pentagram-production.imgix.net/1db3c9f0-39ec-4373-afd7-11fbf95e839f/dw_hp_frooti_00.jpg?auto=compress%2Cformat&fit=min&fm=jpg&q=80&rect=0%2C30%2C2000%2C1250&s=54b9d05e0a9a7c166d69483ca5741ea0",
    "digit_november_2014_cover.jp2": "https://archive.org/download/DigitNovember2014/november_jp2.zip/november_jp2%2Fnovember_0000.jp2",
    "digit_march_2008_cover.jp2": "https://archive.org/download/DigitMarch2008/03_jp2.zip/03_jp2%2F03_0000.jp2",
    "hyderabad_airport_1.webp": "https://thumbs.peoplesgdarchive.org/static/media-items/image/25674/upto-1440x772/64c5f1be/1/Hyderabad1.png",
    "hyderabad_airport_2.webp": "https://thumbs.peoplesgdarchive.org/static/media-items/image/25675/upto-1440x890/64c5f1c3/1/Hyderabad2.png",
    "moscow_wayfinding_1.jpg": "https://cdn.segd.org/wp-content/uploads/2023/05/Moscow_1_Hero-shot-1920x960.jpg",
    "moscow_wayfinding_2.jpg": "https://cdn.segd.org/wp-content/uploads/2023/05/Moscow_2-1920x960.jpg",
}
for name, url in items.items():
    try:
        response = requests.get(url, timeout=40, headers={"User-Agent": "Mozilla/5.0"})
        response.raise_for_status()
        image = Image.open(BytesIO(response.content))
        image.load()
        (out / name).write_bytes(response.content)
        print(name, image.size, image.format, hashlib.sha256(response.content).hexdigest(), response.url)
        if name.endswith(".jp2"):
            image.thumbnail((1000, 1400))
            image.save(out / (Path(name).stem + "_view.png"))
    except (requests.RequestException, OSError) as exc:
        print("FAILED", name, str(exc))
