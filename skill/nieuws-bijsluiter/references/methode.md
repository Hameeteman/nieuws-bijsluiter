# Methode van de bijsluiter

## 1. Echt
Kijk of het bericht bestaat bij de bron, wie de auteur is, wanneer het is gepubliceerd en gewijzigd, of het van een persbureau komt en of nieuwer nieuws het inhaalt. Status: `in orde`, `let op` of `onduidelijk`. Beeld en geluid controleer je niet; zeg dat als het bericht erop leunt.

## 2. Feiten
Kies de claims waar de kernboodschap op rust, niet de makkelijkste.

| Status | Wanneer |
|---|---|
| `bevestigd` | Minstens twee andere sites, onafhankelijk van elkaar, liefst met de oorspronkelijke bron erbij |
| `deels` | De kern klopt, een detail niet. Zeg welk detail |
| `een_bron` | Terug te voeren op één partij, ook als tien media het overnemen |
| `betwist` | Bronnen spreken elkaar tegen, of het is een juridisch of moreel oordeel |
| `onbewezen` | Beweerd zonder getal, bron of bewijs |

- Media die hetzelfde persbericht of persbureau overnemen, zijn samen één bron.
- Een ontkenning maakt een claim betwist, niet onwaar.
- Reken sommen en gemiddelden na als dat kan.
- Gebruik alleen links die je echt hebt gezien.

## 3. Sturing
Scoor redactie en sprekers apart. Een krant kan een misleidende uitspraak netjes weergeven.

| Score | Betekenis |
|---|---|
| 0 | Geen signalen |
| 1 | Een los woord of kleine weglating |
| 2 | Meerdere signalen die de indruk kleuren |
| 3 | De kernboodschap leunt op beweringen zonder bewijs |

Let op: beeldende werkwoorden, angst, "iedereen doet het", naamloze experts, bewijs noemen maar niet tonen, duiding als feit, vergelijking zonder maat, kop die iets anders zegt dan de tekst, spreker met een belang, valse tegenstelling, weglating.
Elk signaal heeft een aanwijsbaar voorbeeld. Vind je niets, laat de lijst dan leeg.
Citeer per artikel hooguit één keer, korter dan tien woorden.

## 4. Wat ontbreekt
Noem hooguit drie dingen: een partij die niet aan het woord komt, een getal, of context die het beeld verandert.

## 5. Vraag
Eén vraag waarmee de lezer zelf verder denkt. Geen strikvraag en geen verborgen mening.

## 6. Achtergrond
Context die de lezer nodig heeft om het bericht te beoordelen, ook als die er niet in staat. Alleen pure feiten.

- Wel: gebeurtenissen, besluiten, wetten, afspraken en officiële cijfers, met datum.
- Niet: aannames, verwachtingen, verklaringen, motieven, analyses of meningen, ook niet van experts.
- Elk feit heeft twee verschillende, onafhankelijke sites, of één officiële bron over een eigen besluit of meting. Lukt dat niet, laat het weg.
- Een beursstuk van een bedrijf telt niet als officiële bron, want het bedrijf spreekt daar over zichzelf.
- Een uitspraak mag alleen als officieel besluit of standpunt: wie maakte wat op welke datum bekend.
- Neem ook feiten op die een andere kant van het verhaal belichten.
- Kort: hooguit 4, standaard 6 en diep 10 feiten, op volgorde van tijd.

## Diepgang

| Keuze | Feiten | Signalen | Extra |
|---|---|---|---|
| `kort` | 3 | 2 | |
| `standaard` | 5 | 4 | |
| `diep` | 8 | 6 | belangen, tegenbewijs, oorspronkelijke bron |

Zijn er minder controleerbare claims, neem er dan minder.

## Formaat van editie.json

```json
{
 "id": "2027-01-04", "datum": "2027-01-04", "tijd": "07:30",
 "teletekst": {"stand": "4 januari, 07:15", "koppen": [{"p": 104, "t": "kop in eigen woorden"}]},
 "berichten": [{
  "id": "korte-naam", "thema": "Nederland",
  "titel": "eigen neutrale kop", "samenvatting": "2 of 3 eigen zinnen",
  "bericht": "6 tot 9 eigen zinnen, alinea's gescheiden door \n\n",
  "bron": "", "auteur": "", "datum": "", "url": "https://...",
  "keuze": "alleen bij redactiekeuze: één zin waarom dit bericht ertoe doet",
  "achtergrond": [{"wanneer": "13 januari 2026", "feit": "", "bronnen": [{"naam": "", "url": "https://..."}]}],
  "analyse": {
   "model": "id van het model", "diepte": "standaard",
   "gelezen": "Hele artikel | Deel van het artikel",
   "oordeel": "1 of 2 zinnen",
   "echt": {"status": "in orde", "tekst": ""},
   "sturing": {"redactie": 1, "sprekers": 0},
   "feiten": [{"claim": "", "status": "bevestigd", "uitleg": "", "bronnen": [{"naam": "", "url": "https://..."}]}],
   "signalen": [{"techniek": "", "van": "redactie", "voorbeeld": "", "uitleg": ""}],
   "ontbreekt": [""], "belangen": [""], "vraag": ""
  }
 }]
}
```
`belangen` alleen bij `diep`.
