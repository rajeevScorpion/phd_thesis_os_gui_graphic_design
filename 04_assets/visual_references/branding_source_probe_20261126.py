"""List image references on one publicly accessible English project page."""
from html.parser import HTMLParser
from urllib.parse import urljoin
import requests

class Images(HTMLParser):
    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag == "img":
            print({k: attributes.get(k) for k in ("src", "data-src", "alt")})

url = "https://objectiveingenuity.com/portfolio/renishaw/"
response = requests.get(url, timeout=25)
response.raise_for_status()
parser = Images()
parser.feed(response.text)
