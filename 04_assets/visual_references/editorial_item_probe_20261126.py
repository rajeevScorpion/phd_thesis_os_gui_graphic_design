"""Inspect selected Archive item metadata before downloading any covers."""
import requests

items = (
    "india-today-25-december-2000", "DigitAugust2001", "DigitFebruary2004",
    "DigitJune2005", "outlook-27-december-2010", "wired-magazine-september-2014",
    "wired-magazine-november-2014", "DigitApril2016",
)
for item in items:
    try:
        response = requests.get("https://archive.org/metadata/" + item, timeout=25)
        response.raise_for_status()
        data = response.json()
        meta = data.get("metadata", {})
        files = [entry["name"] for entry in data.get("files", []) if entry["name"].endswith("_jp2.zip")]
        print(item, "|", meta.get("title"), "|", meta.get("date"), "|",
              meta.get("language"), "|", meta.get("creator"), "|", files, flush=True)
    except (requests.RequestException, ValueError) as exc:
        print("FAILED", item, str(exc), flush=True)
