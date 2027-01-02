# Nederlandse bronnen

Getest op 30 december 2026. "Geopend" betekent dat Claude de site zelf kon lezen. "Gevonden" betekent dat berichten in de zoekresultaten stonden, maar dat de site niet apart is geopend. Sites kunnen hun beleid wijzigen, dus test opnieuw als iets niet werkt.

Openbaar leesbaar is niet hetzelfde als vrij te kopiëren. Schrijf altijd in eigen woorden en link naar het artikel.

## Landelijk

| Bron | Adres | Test |
|---|---|---|
| NOS | nos.nl | Geopend |
| NOS Teletekst | nos.nl/teletekst/101 | Geopend |
| BNR | bnr.nl | Geopend |
| Hart van Nederland | hartvannederland.nl | Geopend |
| Binnenlands Bestuur | binnenlandsbestuur.nl | Geopend |
| Weeronline | weeronline.nl | Geopend |
| NL Times (Engels) | nltimes.nl | Gevonden |

## Regionaal en lokaal

| Bron | Gebied | Adres | Test |
|---|---|---|---|
| NH Nieuws | Noord-Holland | nhnieuws.nl | Geopend |
| AT5 | Amsterdam | at5.nl | Geopend |
| Omroep Brabant | Noord-Brabant | omroepbrabant.nl | Geopend |
| Omroep Flevoland | Flevoland | omroepflevoland.nl | Geopend |
| RTV Focus Zwolle | Zwolle | rtvfocuszwolle.nl | Gevonden |
| NoorderNieuws | Noord-Nederland | noordernieuws.nl | Gevonden |
| OldambtNu | Oldambt | oldambtnu.nl | Gevonden |
| WijZuid-Holland | Zuid-Holland | wbn.nl | Gevonden |

## Overheid en cijfers

| Bron | Adres | Test |
|---|---|---|
| Rijksoverheid | rijksoverheid.nl | Gevonden |
| KNMI | knmi.nl | Gevonden |
| Eerste Kamer | eerstekamer.nl | Gevonden |
| Officiële bekendmakingen | officielebekendmakingen.nl | Gevonden |

## Alleen zelf plakken
Deze sites kon Claude niet openen. Lees het artikel zelf en plak de tekst voor eigen gebruik.

- **Landelijk:** FD, NRC, de Volkskrant, Trouw, De Telegraaf, NU.nl, RTL Nieuws, Reformatorisch Dagblad (voorpagina wel, artikelen niet)
- **Regionaal:** Omroep West, Rijnmond, RTV Utrecht, Omroep Gelderland, L1, Omroep Zeeland, Oost, RTV Drenthe, RTV Noord, Omrop Fryslân

## Teletekst
Lees `https://teletekst-data.nos.nl/page/101` voor het overzicht en open daarna de genoemde pagina's op hetzelfde adres, zoals `/page/130`. Dat is platte tekst met bovenaan een klok. Vergelijk die klok met de tijd nu: bij meer dan 30 minuten verschil is het een oude kopie. `https://nos.nl/teletekst/101` gaf op 2 januari 2027 een kopie van bijna een dag oud; gebruik die alleen als hij aantoonbaar vers is. Claude kan ook van `teletekst-data.nos.nl` een bewaarde kopie krijgen. Staat dat domein in Claude bij de toegestane domeinen (Settings > Capabilities), haal de pagina dan op met `curl`: die is altijd vers. Link voor de lezer wel naar `https://nos.nl/teletekst/<nummer>`. De inhoud van een pagina verandert steeds. Noteer daarom het tijdstip en noem Teletekst nooit als enige bewijs. Teletekst en NOS zijn samen één bron. Zet de koppen in eigen woorden in `teletekst` in `editie.json`, en in de News Index als vaste eerste categorie.

## Nieuwsfeeds voor de News Index

Getest op 1 januari 2027. Een feed geeft titel, tijd en link van veel berichten tegelijk. Claude krijgt soms een bewaarde kopie. Kijk dus eerst naar de tijden en gebruik een kopie van meer dan 24 uur oud niet.

- NOS: `https://feeds.nos.nl/nosnieuwsalgemeen`, `nosnieuwsbuitenland`, `nosnieuwseconomie` en `nosnieuwstech` op hetzelfde adres
- NL Times: `https://nltimes.nl/rssfeed2`
- Omroep Brabant: `https://www.omroepbrabant.nl/rss`
- Euronews: `https://www.euronews.com/rss?level=theme&name=news`
- Al Jazeera: `https://www.aljazeera.com/xml/rss/all.xml`
- CBS News: `https://www.cbsnews.com/latest/rss/main`
- South China Morning Post: `https://www.scmp.com/rss/91/feed`
- TechCrunch: `https://techcrunch.com/feed/`
