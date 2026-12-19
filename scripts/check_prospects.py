"""Read public regional landing pages and report candidate prospect links.
Diagnostic only: never publishes unverified links."""
import urllib.request
import re
import html
from urllib.parse import urljoin

sources = {
    "Lidl": "https://www.lidl.de/s/de-DE/filialen/meitingen-herbertshofen/ulrichstrasse-24/",
    "Netto": "https://www.netto-online.de/",
    "EDEKA": "https://www.edeka.de/maerkte/035130/prospekte/",
}
for name, url in sources.items():
    print("\n" + name, url)
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Prospekte personal link checker/1.0"})
        with urllib.request.urlopen(req, timeout=30) as response:
            body = html.unescape(response.read(5000000).decode("utf-8", errors="replace")).replace("\\/", "/")
        candidates = set()
        for match in re.findall(r"""(?:https?://|/)[^\s"'<>\\]+""", body):
            if re.search(r"prospekt|flyer|wochenprospekt", match, re.I):
                candidates.add(urljoin(url, match))
        for candidate in sorted(candidates)[:40]:
            print(candidate)
        if not candidates:
            print("No candidate links in static HTML")
    except Exception as exc:
        print("Source unavailable:", exc)
