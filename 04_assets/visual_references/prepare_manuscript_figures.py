"""Create local presentation copies of registered images without changing originals."""
from hashlib import sha256
import json
from pathlib import Path
import shutil

root = Path(__file__).resolve().parents[2]
manifest = json.loads((Path(__file__).parent / "manuscript_figure_map.json").read_text(encoding="utf-8"))
for item in manifest["items"]:
    source = root / item["source"]
    target = root / item["destination"]
    if not source.is_file():
        raise FileNotFoundError(source)
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists() and sha256(target.read_bytes()).digest() != sha256(source.read_bytes()).digest():
        raise RuntimeError(f"Existing presentation image differs: {target}")
    if not target.exists():
        shutil.copy2(source, target)
print(f"Prepared {len(manifest['items'])} local figure copies.")
