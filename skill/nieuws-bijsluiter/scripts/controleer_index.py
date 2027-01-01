#!/usr/bin/env python3
"""Controleert newsindex.json voordat je hem op de zender zet.

Gebruik: python3 controleer_index.py newsindex.json"""
import datetime, json, re, sys
from urllib.parse import urlparse


def uren(stand, tijd):
    return (datetime.datetime.fromisoformat(stand) - datetime.datetime.fromisoformat(tijd)).total_seconds() / 3600


def controleer(d):
    fouten, eerste = [], set()
    if not 1 <= len(d.get("categorieen", [])) <= 8:
        fouten.append("Er moeten 1 tot 8 categorieën zijn")
    for c in d.get("categorieen", []):
        if len(c["koppen"]) > 8:
            fouten.append(f"{c['naam']}: meer dan 8 koppen")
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
            for u in links:
                if urlparse(u).scheme != "https" or len(urlparse(u).path) < 4:
                    fouten.append(f"{w}: geen link naar een los artikel: {u}")
            if links and links[0] in eerste:
                fouten.append(f"{w}: eerste link staat al bij een andere kop")
            eerste.update(links[:1])
            if k.get("tijd") and not -1 <= uren(d["stand"], k["tijd"]) <= 49:
                fouten.append(f"{w}: ouder dan 48 uur of in de toekomst")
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
