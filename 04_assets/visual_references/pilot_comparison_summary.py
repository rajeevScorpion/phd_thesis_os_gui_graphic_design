"""Summarise manually coded pilot observations; do not infer trends."""
import csv
from collections import Counter
from pathlib import Path

root = Path(__file__).resolve().parent
source = root / "pilot_comparison_20261126.csv"
out_dir = root / "pilot_analysis_results"
out_dir.mkdir(exist_ok=True)
with source.open(encoding="utf-8", newline="") as stream:
    rows = list(csv.DictReader(stream))

fields = (
    "centred_major_content", "rectangular_grouping", "icons_or_logos",
    "product_depiction_present", "readable_type_hierarchy",
)
assert len(rows) == 3 and len({row["case_id"] for row in rows}) == 3
assert all(row[field] in {"yes", "no", "unclear"} for row in rows for field in fields)
lines = [
    "# Pilot descriptive code summary", "",
    "Three purposively selected visual records: two advertisements and one GUI comparator.",
    "Codes were entered by one coder; counts are descriptive and not trend estimates.", "",
    "| Observable code | Yes | No | Unclear |", "|---|---:|---:|---:|",
]
for field in fields:
    counts = Counter(row[field] for row in rows)
    lines.append(f"| {field} | {counts['yes']} | {counts['no']} | {counts['unclear']} |")
(out_dir / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("Wrote", out_dir / "summary.md", "from", len(rows), "records")
