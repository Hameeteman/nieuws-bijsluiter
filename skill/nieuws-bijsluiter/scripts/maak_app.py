#!/usr/bin/env python3
"""Maakt van de pagina en een editie een leesapp (PWA) die je op je telefoon kunt installeren.

Gebruik: python3 maak_app.py editie.json uitvoermap [naam van de zender] [newsindex.json]
Zet de map daarna op een webadres met https, bijvoorbeeld met GitHub Pages."""
import html, json, pathlib, shutil, sys

from controleer_editie import controleer
from controleer_index import controleer as controleer_index

if len(sys.argv) < 3:
    sys.exit(__doc__)
bron, uit = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
naam = sys.argv[3] if len(sys.argv) > 3 else "Bijsluiter"
assets = pathlib.Path(__file__).resolve().parent.parent / "assets"

fouten = controleer(json.loads(bron.read_text(encoding="utf-8")))
if fouten:
    sys.exit("Editie afgekeurd:\n" + "\n".join(fouten))
index = pathlib.Path(sys.argv[4]) if len(sys.argv) > 4 else None
if index:
    fouten = controleer_index(json.loads(index.read_text(encoding="utf-8")))
    if fouten:
        sys.exit("News Index afgekeurd:\n" + "\n".join(fouten))
uit.mkdir(parents=True, exist_ok=True)
pagina = (assets / "index.html").read_text(encoding="utf-8")
kop = """<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icon-192.png"><link rel="apple-touch-icon" href="icon-180.png">
<meta name="theme-color" content="#b80f48">
"""
staart = "<script>if('serviceWorker' in navigator)navigator.serviceWorker.register('./sw.js')</script>\n"
n = html.escape(naam)
pagina = pagina.replace("<title>Bijsluiter nieuws</title>", f"<title>{n}</title>\n{kop}", 1)
pagina = pagina.replace("<i></i>Bijsluiter</a>", f"<i></i>{n}</a>", 1).replace("</body>", staart + "</body>", 1)
(uit / "index.html").write_text(pagina, encoding="utf-8")
(uit / "manifest.webmanifest").write_text(json.dumps({
    "name": naam, "short_name": naam[:12], "lang": "nl", "start_url": "./", "scope": "./", "display": "standalone",
    "background_color": "#b80f48", "theme_color": "#b80f48",
    "icons": [{"src": f"icon-{g}.png", "sizes": f"{g}x{g}", "type": "image/png", "purpose": "any maskable"} for g in (192, 512)],
}, ensure_ascii=False, indent=1), encoding="utf-8")
if bron.resolve() != (uit / "editie.json").resolve():
    shutil.copy(bron, uit / "editie.json")
if index and index.resolve() != (uit / "newsindex.json").resolve():
    shutil.copy(index, uit / "newsindex.json")
for f in (assets / "app").iterdir():
    shutil.copy(f, uit / f.name)
print(f"App '{naam}' staat in {uit}")
