"""List image URLs from an English-language outdoor campaign page."""
import re
import requests

page = 'https://www.adsoftheworld.com/campaigns/steps-71c08045-c6d5-461d-b051-2508478f3436'
response = requests.get(page, headers={'User-Agent': 'Mozilla/5.0'}, timeout=30)
response.raise_for_status()
for url in dict.fromkeys(re.findall(r'https?://[^" <>]+(?:jpg|jpeg|png|webp)(?:\?[^" <>]*)?', response.text, re.I)):
    print(url[:350])
