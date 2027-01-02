#!/usr/bin/env python3
"""Controleert newsindex.json voordat je hem op de zender zet.

Gebruik: python3 controleer_index.py newsindex.json"""
import datetime, json, re, sys
from urllib.parse import urlparse

TELETEKST = "Teletekst"


def uren(stand, tijd):
    if re.fullmatch(r"\d{4}-\d\d-\d\d", tijd):  # alleen een datum: vandaag of gisteren is goed
        dagen = (datetime.datetime.fromisoformat(stand).date() - datetime.date.fromisoformat(tijd)).days
        return 0 if dagen in (0, 1) else dagen * 24
    return (datetime.datetime.fromisoformat(stand) - datetime.datetime.fromisoformat(tijd)).total_seconds() / 3600


def controleer(d):
    fouten, eerste = [], set()
    alle = d.get("categorieen", [])
    eigen = [c for c in alle if c["naam"] != TELETEKST]
    if not 1 <= len(eigen) <= 8:
        fouten.append("Er moeten 1 tot 8 eigen categorieën zijn, los van Teletekst")
    if len(alle) - len(eigen) > 1 or any(c["naam"] == TELETEKST for c in alle[1:]):
        fouten.append("Teletekst mag er één keer in staan, als eerste categorie")
    for c in alle:
        tt = c["naam"] == TELETEKST
        grens = 15 if tt else 8
        if sum(tt or not k.get("gezien") for k in c["koppen"]) > grens:
            fouten.append(f"{c['naam']}: meer dan {grens} koppen")
        namen = [k.get("kop", "").lower() for k in c["koppen"]]
        if len(namen) != len(set(namen)):
            fouten.append(f"{c['naam']}: twee keer dezelfde kop")
        for k in c["koppen"]:
            w = f"{c['naam']} / {k.get('kop')}"
            links = [b.get("url", "") for b in k.get("bronnen", [])]
            if not k.get("kop") or len(k["kop"].split()) > 10:
                fouten.append(f"{w}: kop ontbreekt of is langer dan 10 woorden")
            if not k.get("kort") or len(k["kort"]) > 330:
                fouten.append(f"{w}: korte tekst ontbreekt of is te lang")
            if k.get("sturing") not in (0, 1, 2, 3) or (k["sturing"] and not k.get("waarom")):
                fouten.append(f"{w}: sturing is 0 tot 3, met een reden vanaf 1")
            if not links:
                fouten.append(f"{w}: geen bron")
            ttk = tt or bool(k.get("gezien"))
            if ttk and not k.get("bericht"):
                fouten.append(f"{w}: elk onderwerp van Teletekst heeft een bericht nodig")
            if ttk and not re.match(r"https://nos\.nl/teletekst/\d{3}$", links[0] if links else ""):
                fouten.append(f"{w}: de eerste link is de Teletekst-pagina, zoals https://nos.nl/teletekst/130")
            for u in links:
                if urlparse(u).scheme != "https" or len(urlparse(u).path) < 4:
                    fouten.append(f"{w}: geen link naar een los artikel: {u}")
            if links and not ttk and links[0] in eerste:
                fouten.append(f"{w}: eerste link staat al bij een andere kop")
            eerste.update(links[:1])
            if k.get("tijd") and not -1 <= uren(d["stand"], k["tijd"]) <= (49 if ttk else 25):
                fouten.append(f"{w}: ouder dan 24 uur of in de toekomst")
            if re.search(r"[<\[【]|cite", k.get("kop", "") + k.get("kort", "") + k.get("waarom", "")):
                fouten.append(f"{w}: code in de tekst")
            if not d.get("voorbeeld") and any("example." in u for u in links):
                fouten.append(f"{w}: voorbeeldlink in een echte index")
    return fouten


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    f = controleer(json.load(open(sys.argv[1], encoding="utf-8")))
    print("\n".join(f) or "In orde")
    sys.exit(bool(f))
