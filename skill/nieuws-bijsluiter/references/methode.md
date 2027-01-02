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
| `onjuist` | Een officiële bron of twee onafhankelijke sites laten zien dat de claim niet klopt. Zeg wat wel klopt |
| `betwist` | Bronnen spreken elkaar tegen, of het is een juridisch of moreel oordeel |
| `onbewezen` | Beweerd zonder getal, bron of bewijs |

- Media die hetzelfde persbericht of persbureau overnemen, zijn samen één bron.
- Een ontkenning maakt een claim betwist, niet onwaar.
- Zet één claim per feit. Een zin met twee claims splits je, zodat elke claim een eigen status krijgt.
- Begin bij de oorspronkelijke bron: de wet, het besluit, het rapport of de meting. Een site die dat samenvat is tweede keus.
- Open bij lopend nieuws en liveblogs de nieuwste versie en noem het tijdstip. Een waarneming van de ochtend zegt niets over de middag.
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

Loop vier onderdelen na en geef elk een eigen `groep`. Sla over wat niet speelt.

1. **Begrippen en regelingen:** waar gaat het precies om, welke wet geldt, voor wie en hoeveel mensen. Bij "uitkeringen" leg je dus uit welke.
2. **Techniek of werking:** welke systemen of processen spelen een rol, en wat is officieel bekend over de oorzaak.
3. **Partijen:** wie zijn het, van wie zijn ze en wat is hun formele rol.
4. **Wat eraan voorafging:** gebeurtenissen en besluiten.

- Wel: gebeurtenissen, besluiten, wetten, regelingen, werking van techniek, afspraken en officiële cijfers.
- Is iets nog niet bekend of betwist, noem dan welke instantie dat zegt. Vul een oorzaak nooit zelf in.
- Zet bij een landelijk cijfer dat het niet het aantal getroffen mensen is.
- Niet: aannames, verwachtingen, verklaringen, motieven, analyses of meningen, ook niet van experts.
- Elk feit heeft twee verschillende, onafhankelijke sites, of één officiële bron over een eigen besluit of meting. Lukt dat niet, laat het weg.
- Begin bij de oorspronkelijke bron: de toezichthouder, de wet, het meetinstituut of bij techniek de handleiding van de fabrikant. Zoek daarna bij bekende nieuwsredacties. Gebruik blogs, fansites en onbekende sites alleen als er niets beters is. Sites die elkaar overnemen, tellen samen als één.
- De pagina toont bij elk feit de soort bron: officieel, nieuwsredactie of overige bron, zoals een bedrijf of een kleine site. Dat label zegt niets over waar of onwaar. Rust een feit alleen op overige bronnen, zoek dan eerst verder naar een sterkere bron.
- Een beursstuk van een bedrijf telt niet als officiële bron, want het bedrijf spreekt daar over zichzelf.
- Een uitspraak mag alleen als officieel besluit of standpunt: wie maakte wat op welke datum bekend.
- Neem ook feiten op die een andere kant van het verhaal belichten.
- Kort: hooguit 6, standaard 10 en diep 16 feiten.
- Geef drie `vragen` mee waarmee de lezer kan doorvragen. Ze zijn concreet en met feiten te beantwoorden.

**Doorvragen:** beantwoord een vervolgvraag met dezelfde regels, zonder te herhalen wat er al staat. Is er geen controleerbaar antwoord, zeg dat dan.

## Diepgang

| Keuze | Feiten | Signalen | Extra |
|---|---|---|---|
| `kort` | 3 | 2 | |
| `standaard` | 5 | 4 | |
| `diep` | 8 | 6 | belangen, tegenbewijs, oorspronkelijke bron |

Zijn er minder controleerbare claims, neem er dan minder.

## Formaat van newsindex.json

`{"stand":"2027-01-02T06:55:00+01:00","gemaakt":"model-id","categorieen":[{"naam":"","koppen":[{"kop":"","kort":"","sturing":0,"waarom":"","tijd":"","bronnen":[{"naam":"","url":"https://..."}]}]}]}`

- Hooguit 8 eigen categorieën en 8 koppen per categorie, alleen nieuws van de laatste 24 uur, het nieuwste eerst. Vul nooit op.
- De categorie `Teletekst` is een vaste extra en staat altijd als eerste. Zet er alle onderwerpen van pagina 101 in, in dezelfde volgorde en hooguit 15, elk met een `bericht`. De eerste bron is `{"naam":"NOS Teletekst 130","url":"https://nos.nl/teletekst/130"}`. Blijft hetzelfde nieuws op dezelfde pagina staan, houd dan precies dezelfde `kop`, want daar hangt de bijsluiter van de lezer aan.
- `tijd`: wanneer het nieuws bekend werd, met tijdzone. De pagina zet koppen van de laatste 12 uur bovenaan en de rest, ook koppen zonder tijd, onder "Ouder nieuws". Zag je alleen een datum, schrijf dan `JJJJ-MM-DD`. Verzin nooit een tijd. Een leesapp toont alles bij elkaar, omdat die niet kan verversen.
- Zet de onderwerpen van Teletekst 102 (binnenland) en 103 (buitenland) in de eigen categorie waar ze bij horen, ook als ze al op pagina 101 staan. Geef ze `gezien`: de tijd waarop je die pagina las. De pagina laat ze dan 12 uur staan, ook als de lezer zelf ververst. Ze hebben net als de categorie `Teletekst` een `bericht` en een Teletekst-pagina als eerste bron, en tellen niet mee voor de 8 koppen.
- Elke kop gaat rechtstreeks over de categorie, niet over een verwant onderwerp. Een brede categorie, zoals een land of een groot thema, heeft altijd nieuws: zoek dan door, ook in de taal van dat land en bij media daar. Een smalle categorie mag leeg blijven of hooguit 3 koppen van de laatste 7 dagen hebben.
- Geen overzichtspagina's, podcasts of nieuwsbrieven als bron. Een liveblog mag alleen als er geen los artikel is; zet er dan "(liveblog)" achter.
- Neem het adres van een bron precies over, ook het nummer achter een vraagteken. Controleer dat de titel bij dat adres over jouw kop gaat.
- `stand` mag ook bij een categorie staan, als die op een ander moment is ververst dan de rest.
- `kop`: eigen neutrale kop van hooguit 9 woorden. `kort`: twee eigen zinnen met alleen wat de bronnen melden.
- `sturing`: snelle schatting van de sturing door de redactie in kop en inleiding. 0 geen, 1 een los woord of accent, 2 meerdere signalen, 3 de boodschap leunt op geladen taal of beweringen zonder bewijs. Uitspraken van geciteerde sprekers tellen niet mee. `waarom`: één zin, vanaf 1.
- Laat een kop met 3 staan. De lezer verbergt die zelf met het filter.
- `bronnen`: alleen artikelen die je echt zag en die de kop ondersteunen, de belangrijkste eerst.
- Mag erbij als het al is uitgewerkt: `bericht`, `verschil`, `analyse`, `achtergrond` en `vragen`, in hetzelfde formaat als in editie.json.
- Met `"alleen": true` toont een leesapp alleen de News Index, zonder de knop "Mijn nieuws".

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
  "vragen": ["Welke gemeenten betalen via een andere bank?"],
  "achtergrond": [{"groep": "De techniek", "wanneer": "13 januari 2026", "feit": "", "bronnen": [{"naam": "", "url": "https://..."}]}],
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
