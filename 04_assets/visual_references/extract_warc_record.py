"""Extract one exact WARC record without overwriting an existing file."""
import argparse
import hashlib
from pathlib import Path
from warcio.archiveiterator import ArchiveIterator

parser = argparse.ArgumentParser()
parser.add_argument("archive", type=Path)
parser.add_argument("target_uri")
parser.add_argument("output", type=Path)
args = parser.parse_args()

matches = []
with args.archive.open("rb") as stream:
    for record in ArchiveIterator(stream):
        if record.rec_type in ("response", "resource") and record.rec_headers.get_header("WARC-Target-URI") == args.target_uri:
            matches.append(record.content_stream().read())
if len(matches) != 1:
    raise SystemExit(f"Expected one matching record, found {len(matches)}; no file written")
with args.output.open("xb") as output:
    output.write(matches[0])
print(f"{args.output}: {len(matches[0])} bytes; sha256={hashlib.sha256(matches[0]).hexdigest()}")
