#!/usr/bin/env python3
"""Maakt een overzicht van het verbruik van een zender: per dag, soort werk, onderwerp en bericht.

Gebruik: python3 verbruik.py bestand [bestand ...] [--dagen 30] [--prijs IN UIT]

Een bestand bevat de documenten uit de lijst `data/users/<id>/lists/verbruik` (JSON of één JSON-object per regel),
of het bestand verbruik.jsonl dat analyse_ander_model.py bijhoudt.
--prijs   prijs per miljoen tokens voor vraag en antwoord, om een bedrag te tonen.

Claude geeft de pagina geen tokenaantallen. Bij de pagina zijn tokens dus geschat uit de tekstlengte (3,5 tekens per token),
zonder het denkwerk en de gelezen zoekresultaten. Het echte verbruik ligt hoger. Bij een eigen API zijn de aantallen gemeten."""
import argparse, collections, datetime, json, sys

TEKENS = 3.5


def documenten(pad):
    with open(pad, encoding="utf-8") as f:
        tekst = f.read()
    try:
        d = json.loads(tekst)
        d = d.get("documents", d.get("docs", [d])) if isinstance(d, dict) else d
    except ValueError:
        d = []
        for regel in tekst.splitlines():
            try:
                d.append(json.loads(regel))
            except ValueError:
                continue
    return [x for x in d if isinstance(x, dict)]


def regels(paden):
    uit = []
    for pad in paden:
        for doc in documenten(pad):
            d = doc.get("data", doc)
            if not isinstance(d, dict) or "dag" not in d:
                continue
            rijen = d.get("json", d)
            try:
                rijen = json.loads(rijen) if isinstance(rijen, str) else [rijen]
            except ValueError:
                continue
            uit += [{**r, "dag": d["dag"]} for r in rijen if isinstance(r, dict)]
    return uit


def tel(rijen):
    gemeten = [r for r in rijen if "tokens_in" in r]
    geschat = [r for r in rijen if "tokens_in" not in r]
    ti = sum(r["tokens_in"] for r in gemeten) + sum(r.get("in") or 0 for r in geschat) / TEKENS
    tu = sum(r.get("tokens_uit") or 0 for r in gemeten) + sum(r.get("uit") or 0 for r in geschat) / TEKENS
    return {"n": len(rijen), "mis": sum(r.get("af", "ok") != "ok" for r in rijen), "zoek": sum(bool(r.get("web")) for r in rijen),
            "min": sum(r.get("s") or 0 for r in rijen) / 60, "in": ti, "uit": tu}


def getal(x):
    return f"{round(x):,}".replace(",", ".")


def tabel(kop, groepen, prijs):
    print(f"\n## {kop}\n")
    print("| | Opdrachten | Mislukt | Met zoeken | Minuten | Tokens vraag | Tokens antwoord |" + (" Bedrag |" if prijs else ""))
    print("|---|--:|--:|--:|--:|--:|--:|" + ("--:|" if prijs else ""))
    for naam, rijen in groepen:
        t = tel(rijen)
        naam = str(naam).replace("|", "/").replace("\n", " ")
        rij = f"| {naam} | {t['n']} | {t['mis']} | {t['zoek']} | {t['min']:.1f} | {getal(t['in'])} | {getal(t['uit'])} |".replace(f"{t['min']:.1f}", f"{t['min']:.1f}".replace(".", ","))
        if prijs:
            rij += f" {(t['in'] * prijs[0] + t['uit'] * prijs[1]) / 1e6:.3f} |".replace(".", ",")
        print(rij)


def groep(rijen, sleutel):
    g = collections.defaultdict(list)
    for r in rijen:
        k = sleutel(r)
        if k:
            g[k].append(r)
    return sorted(g.items(), key=lambda x: -sum(r.get("s") or 0 for r in x[1]))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("bestand", nargs="+")
    p.add_argument("--dagen", type=int, default=30)
    p.add_argument("--prijs", nargs=2, type=float, metavar=("IN", "UIT"))
    a = p.parse_args()
    vanaf = (datetime.date.today() - datetime.timedelta(days=a.dagen - 1)).isoformat()
    R = [r for r in regels(a.bestand) if r["dag"] >= vanaf]
    if not R:
        sys.exit("Nog geen verbruik gevonden. De telling begint bij de eerste analyse met versie 1.7.0 of nieuwer.")
    print(f"# Verbruik van {min(r['dag'] for r in R)} tot en met {max(r['dag'] for r in R)}")
    tabel("Totaal", [("Alles", R)], a.prijs)
    tabel("Per dag", sorted(groep(R, lambda r: r["dag"]), reverse=True), a.prijs)
    tabel("Per soort werk", groep(R, lambda r: r.get("soort") or "overig"), a.prijs)
    ond = groep(R, lambda r: r.get("onderwerp"))
    if ond:
        tabel("Per gezocht onderwerp", ond, a.prijs)
    ber = groep(R, lambda r: r.get("titel"))
    if ber:
        tabel("Per bericht, de tien langste", ber[:10], a.prijs)
    tabel("Per model", groep(R, lambda r: r.get("model") or "onbekend"), a.prijs)
    if any("tokens_in" not in r for r in R):
        print("\nTokens van de pagina zijn geschat uit de tekstlengte, zonder het denkwerk en de gelezen zoekresultaten. Het echte verbruik ligt hoger."
              + (" Het bedrag is dus een ondergrens. Met een Claude-abonnement betaal je dit niet per keer." if a.prijs else ""))


if __name__ == "__main__":
    main()
