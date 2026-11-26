"""Search English-language Internet Archive item descriptions for cover leads."""
import requests

queries = (
    'collection:thinkdigit_magazine AND year:[2001 TO 2005]',
    'collection:thinkdigit_magazine AND year:[2016 TO 2020]',
    'collection:magazine_rack AND title:"Wired" AND year:[1998 TO 2005]',
    'collection:magazine_rack AND title:"India Today" AND year:[1998 TO 2020]',
    'collection:magazine_rack AND title:"Outlook" AND year:[2006 TO 2020]',
    'collection:magazine_rack AND title:"Wired" AND year:[2010 TO 2015]',
)
for query in queries:
    print("QUERY", query, flush=True)
    try:
        response = requests.get(
            "https://archive.org/advancedsearch.php",
            params={"q": query, "fl[]": ["identifier", "title", "date", "year", "language"],
                    "rows": 12, "output": "json"}, timeout=25)
        response.raise_for_status()
        data = response.json()["response"]
        print("HITS", data["numFound"])
        for row in data["docs"]:
            print(row)
    except (requests.RequestException, ValueError, KeyError) as exc:
        print("FAILED", exc)
