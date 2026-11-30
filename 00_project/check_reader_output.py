"""Check rendered thesis pages for internal references and missing local figures."""
from html.parser import HTMLParser
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

root = Path(__file__).resolve().parents[1]
site = root / "06_exports/site"
pages = [site / "index.html", *sorted((site / "02_chapters").glob("ch*.html"))]
if len(pages) != 8 or any(not p.is_file() for p in pages):
    raise SystemExit("Expected the book index and seven chapter pages; render first.")

internal_path = re.compile(
    r"(?:^|/)(?:00_project|01_sources|04_assets|05_logs|scholar|incoming_unregistered)(?:/|$)|"
    r"(?:^|/)figures/[^/]*\b(?:VIS|SRC|FIG)-\d+|phd_thesis_os_gui_graphic_design|"
    r"\.md(?:$|[?#])|(?:^|/)file:|^[a-z]:[/\\]",
    re.I,
)
internal_text = re.compile(
    r"\b(?:SRC|VIS|FIG|DEC|CLM|EP)-\d+\b|\[GAP:|\b(?:thesis repository|"
    r"visual register|source register|asset register|project evidence dashboard|session handoff|"
    r"repository|repo|quarto|markdown)\b",
    re.I,
)


class Audit(HTMLParser):
    def __init__(self, page):
        super().__init__(convert_charrefs=True)
        self.page = page
        self.errors = []
        self.ignored = 0
        self.images = 0

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag in ("script", "style"):
            self.ignored += 1
        if tag in ("a", "img", "link", "script", "source", "iframe", "embed"):
            link = values.get("href" if tag in ("a", "link") else "src", "")
            parsed = urlsplit(link)
            path = unquote(parsed.path)
            if (parsed.scheme.lower() == "file" or re.match(r"^[a-z]:[/\\]", link, re.I)
                    or internal_path.search(path)):
                self.errors.append(f"internal link: {link}")
            if tag == "img":
                self.images += 1
                if link and not urlsplit(link).scheme and not (self.page.parent / path).is_file():
                    self.errors.append(f"missing image: {link}")

    def handle_endtag(self, tag):
        if tag in ("script", "style") and self.ignored:
            self.ignored -= 1

    def handle_data(self, data):
        if not self.ignored and internal_text.search(data):
            self.errors.append(f"internal wording: {data.strip()[:160]}")

    def handle_comment(self, data):
        if re.search(r"\bCLM-\d+\b|\[GAP:", data):
            self.errors.append("internal evidence marker in output comment")


failures = []
images = 0
for page in pages:
    parser = Audit(page)
    parser.feed(page.read_text(encoding="utf-8"))
    failures.extend(f"{page.relative_to(site)}: {e}" for e in parser.errors)
    images += parser.images
search_index = site / "search.json"
if search_index.exists():
    content = search_index.read_text(encoding="utf-8")
    if internal_text.search(content) or internal_path.search(content):
        failures.append("search.json: internal reference in search index")
if failures:
    print("\n".join(failures))
    raise SystemExit(1)
print(f"Checked {len(pages)} pages and {images} images: no internal links, codes or missing figures found.")
