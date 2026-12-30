#!/usr/bin/env python3
"""Controleert editie.json: formaat, twee-bronnenregel, scores en lengte van citaten.
Gebruik: python3 controleer_editie.py editie.json"""
import json, re, sys
from urllib.parse import urlparse

STATUS = {"bevestigd", "deels", "een_bron", "onjuist", "betwist", "onbewezen"}


OFFICIEEL = re.compile(r"(^|\.)(gov|mil|gov\.[a-z]{2}|go\.[a-z]{2}|gouv\.fr|europa\.eu|overheid\.nl|rijksoverheid\.nl|officielebekendmakingen\.nl|eerstekamer\.nl|tweedekamer\.nl|rechtspraak\.nl|knmi\.nl|cbs\.nl|rivm\.nl|rdw\.nl|politie\.nl|om\.nl|nvwa\.nl|belastingdienst\.nl|uwv\.nl|svb\.nl|afm\.nl|dnb\.nl|acm\.nl|autoriteitpersoonsgegevens\.nl|raadvanstate\.nl|rekenkamer\.nl|ncsc\.nl|un\.org|who\.int)$")
GOKWOORD = re.compile(r"\b(waarschijnlijk|vermoedelijk|mogelijk|misschien|wellicht|vermoedt|vermoeden|naar verwachting|verwacht wordt|lijkt|lijken|schijnt|blijkbaar|kennelijk|zou|zouden|zogenaamd|naar verluidt|dreigt)\b", re.I)


def host(u):
    p = urlparse(str(u))
    return re.sub(r"^www\.", "", p.hostname or "") if p.scheme == "https" else ""


def controleer(ed):
    fouten, ids = [], set()
    if re.search(r"</?(?:[a-z]+:)?cite\b|【", json.dumps(ed, ensure_ascii=False), re.I):
        fouten.append("editie: er staan citatiecodes in de tekst")
    for k in ("id", "datum", "berichten"):
        if not ed.get(k):
            fouten.append(f"editie: '{k}' ontbreekt")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(ed.get("datum", ""))):
        fouten.append("editie: datum moet JJJJ-MM-DD zijn")
    for k in (ed.get("teletekst") or {}).get("koppen", []):
        if not isinstance(k.get("p"), int) or not 100 <= k["p"] <= 899 or not k.get("t"):
            fouten.append("teletekst: elke kop heeft een paginanummer van 100 t/m 899 en een tekst")
    for i, b in enumerate(ed.get("berichten") or []):
        n = b.get("id") or f"bericht {i + 1}"
        if not re.fullmatch(r"[A-Za-z0-9-]+", str(b.get("id", ""))) or n in ids:
            fouten.append(f"{n}: id ontbreekt, is dubbel of bevat vreemde tekens")
        ids.add(n)
        for k in ("titel", "samenvatting", "bericht", "bron", "url", "analyse"):
            if not b.get(k):
                fouten.append(f"{n}: '{k}' ontbreekt")
        if not host(b.get("url")):
            fouten.append(f"{n}: url is geen https-adres")
        if "achtergrond" not in b:
            fouten.append(f"{n}: 'achtergrond' ontbreekt (een lege lijst mag)")
        for x in b.get("achtergrond") or []:
            t = str(x.get("feit", ""))
            hs = {host(y.get("url")) for y in x.get("bronnen") or []} - {""}
            officieel = any(OFFICIEEL.search(h) and not re.search(r"(^|\.)sec\.gov$", h) for h in hs)
            if not t or (len(hs) < 2 and not officieel):
                fouten.append(f"{n}: achtergrond zonder twee sites of officiële bron: '{t[:60]}'")
            if GOKWOORD.search(t):
                fouten.append(f"{n}: aanname in achtergrond: '{t[:60]}'")
        a = b.get("analyse") or {}
        for k in ("model", "oordeel", "gelezen"):
            if not a.get(k):
                fouten.append(f"{n}: analyse mist '{k}'")
        if a.get("diepte") not in ("kort", "standaard", "diep"):
            fouten.append(f"{n}: diepte moet kort, standaard of diep zijn")
        for k in ("redactie", "sprekers"):
            if (a.get("sturing") or {}).get(k) not in (0, 1, 2, 3):
                fouten.append(f"{n}: sturing.{k} moet 0 t/m 3 zijn")
        if not a.get("feiten"):
            fouten.append(f"{n}: geen feiten")
        for f in a.get("feiten") or []:
            c = str(f.get("claim", ""))[:60]
            if f.get("status") not in STATUS:
                fouten.append(f"{n}: onbekende status bij '{c}'")
            hs = {host(x.get("url")) for x in f.get("bronnen") or []}
            if "" in hs:
                fouten.append(f"{n}: ongeldige bronlink bij '{c}'")
            if f.get("status") == "bevestigd" and len(hs - {"", host(b.get("url"))}) < 2:
                fouten.append(f"{n}: 'bevestigd' zonder twee andere sites bij '{c}'")
            anders = hs - {"", host(b.get("url"))}
            officieel = any(OFFICIEEL.search(h) and not re.search(r"(^|\.)sec\.gov$", h) for h in anders)
            if f.get("status") == "onjuist" and len(anders) < 2 and not officieel:
                fouten.append(f"{n}: 'onjuist' zonder twee andere sites of officiële bron bij '{c}'")
        quotes = 0
        for s in a.get("signalen") or []:
            if s.get("van") not in ("redactie", "sprekers"):
                fouten.append(f"{n}: signaal moet van redactie of sprekers zijn")
            if not s.get("voorbeeld"):
                fouten.append(f"{n}: signaal zonder voorbeeld")
            for q in re.findall(r"[“\"]([^”\"]+)[”\"]", str(s.get("voorbeeld", ""))):
                quotes += 1
                if len(q.split()) >= 10:
                    fouten.append(f"{n}: citaat van tien woorden of meer")
        if quotes > 1:
            fouten.append(f"{n}: meer dan één citaat")
    return fouten


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    with open(sys.argv[1], encoding="utf-8") as fh:
        res = controleer(json.load(fh))
    print("\n".join("FOUT " + r for r in res) or "In orde")
    sys.exit(1 if res else 0)
