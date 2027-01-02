# Nieuws met bijsluiter

**Een skill voor Claude waarmee je je eigen nieuwszender maakt. Bij elk bericht zie je wat bevestigd is, hoe de tekst je probeert te sturen en wat ontbreekt.**

De AI analyseert, jij oordeelt.

[Download de skill](https://github.com/Hameeteman/nieuws-bijsluiter/raw/main/nieuws-bijsluiter.skill) · [Versie voor Microsoft Copilot](#microsoft-copilot) · [Bekijk het voorbeeld](https://hameeteman.github.io/nieuws-bijsluiter/) · [Bronnenlijst](skill/nieuws-bijsluiter/references/bronnen.md)

## Wat krijg je per bericht?

| Onderdeel | Wat je ziet |
|---|---|
| **Bericht** | Het nieuws in eigen woorden, met een link naar het hele artikel |
| **Achtergrond** | Alleen feiten met twee bronnen of een officiële bron. Je ziet wat voor bron het is en kunt erop doorvragen |
| **Bijsluiter** | Welke feiten bevestigd zijn, of het bericht echt is, hoe het stuurt en wat ontbreekt |

Je kiest zelf je onderwerpen, je bronnen, het Claude-model en hoe uitgebreid de analyse is.

## Nieuw: de News Index (proef)

Eén scherm met de hoofdpunten van jouw onderwerpen, zoals je vroeger door teletekst bladerde. [Probeer het voorbeeld](https://hameeteman.github.io/nieuws-bijsluiter/) in je browser, met echt nieuws over Microsoft en AI van 1 januari 2027. De teksten en bijsluiters zijn gemaakt door AI. Controleer belangrijke punten bij de bron. De demo telt anoniem en zonder cookies hoe vaak hij wordt gebruikt. In de skill zelf zit geen teller.

- **Achter elke kop** staan het aantal bronnen en drie blokjes. De blokjes zijn een snelle schatting door AI van hoe sterk de redactie je een kant op stuurt. Ze zeggen niet of het nieuws klopt.
- **Vers nieuws staat voorop**, met de tijd erbij. Wat ouder is dan 12 uur vind je onder de knop "Ouder nieuws".
- **Klap een categorie open of dicht** om snel door je onderwerpen te gaan.
- **Tik op een kop** voor het bericht, de bijsluiter en de achtergrond. Die worden pas gemaakt als je erop tikt.
- **Verberg koppen met drie blokjes** als je die liever niet ziet. Je ziet altijd hoeveel er verborgen zijn.
- **Teletekst staat altijd bovenaan**, met alle onderwerpen van pagina 101 uitgewerkt. Je eigen categorieën komen daaronder. Claude leest de pagina's van Teletekst bij elke nieuwe News Index. Met de knop op de pagina zoekt hij ertussendoor het nieuwste van de NOS erbij; dat staat bovenaan, zonder paginanummer.
- **Alles instellen op één plek.** Onder Instellingen kies je categorieën, bronnen, budget en automatische rondes. Voor ophalen, analyse en achtergrond kies je apart het Claude-model en de kracht, met een schatting van tijd en kosten.
- **Verversen** doe je zelf met een knop, of je laat Claude het op vaste tijden doen: `Ververs mijn News Index elke dag om 7, 12 en 18 uur`.

De News Index is nog in ontwikkeling. [Vertel wat er beter kan](https://github.com/Hameeteman/nieuws-bijsluiter/issues). De website met knoppen werkt in de Claude-versie.

**Werk je met Microsoft Copilot?** Daar krijg je de News Index, de bijsluiter en de achtergrond als tekst in je chat. [Zo installeer je de Copilot-versie](#microsoft-copilot).

Er wordt ook gewerkt aan een app voor Android en iPhone. Eerst wordt het concept verder getest.

## Installeren

Je hebt een Claude-account nodig. Skills werken op elk abonnement, ook gratis. Doe de installatie op een computer.

1. Download [`nieuws-bijsluiter.skill`](https://github.com/Hameeteman/nieuws-bijsluiter/raw/main/nieuws-bijsluiter.skill). Pak het bestand niet uit.
2. Ga in Claude naar **Settings › Capabilities** en zet **Code execution and file creation** aan.
3. Open [claude.ai/plugins](https://claude.ai/plugins), kies **Add** en dan **Upload plugin**. Kies het gedownloade bestand.
   Zie je **Customize** in het menu? Kies dan **Customize › Skills** en upload het bestand daar.
4. Begin een nieuwe chat en typ: `Start mijn nieuwszender`.

Lukt uploaden niet op je werkaccount, vraag dan je beheerder of skills zijn toegestaan. Meer uitleg staat in het [Help Center van Claude](https://support.claude.com/en/articles/12512180).

**Lees een skill altijd voordat je hem installeert.** Alles staat open in de map [`skill`](skill/nieuws-bijsluiter).

## Gebruiken

Typ bijvoorbeeld:

- `Start mijn nieuwszender over Brabant, techniek en onderwijs`
- `Maak de editie van vandaag`
- `Zoek artikelen over warmtepompen en maak er een bijsluiter bij`
- `Maak een bijsluiter bij dit artikel` en plak de tekst erbij
- `Voeg Omroep Brabant en Teletekst toe aan mijn bronnen`
- `Maak elke ochtend om 7 uur een nieuwe editie`
- `Wat verbruikt mijn zender?`
- `Ververs mijn News Index`

Op je zender zelf tik je op **Onderwerp** om artikelen over een eigen onderwerp te zoeken. Ze komen onder **Mijn onderwerpen** te staan. Met het kruisje verwijder je een onderwerp weer. Dat werkt ook bij de thema's in de rij daaronder.

Ophalen en analyseren gebruikt je eigen Claude-tegoed.

### Wat verbruikt je zender?

Je zender houdt op de achtergrond bij wat Claude doet: per dag, soort werk, onderwerp en bericht. Onder **Instellingen › Budget** zie je hoeveel vragen je vandaag stelde en kies je een grens per dag. Voor een volledig overzicht vraag je het in Claude met `Wat verbruikt mijn zender?` en de link van je zender. Je krijgt dan een overzicht met opdrachten, minuten en geschatte tokens.

- **Alleen voor jou.** Deel je de zender, dan ziet niemand jouw verbruik en zie jij dat van anderen niet. Van zelf geplakte artikelen bewaart de telling geen titel.
- **Een schatting.** Claude geeft de pagina geen echte tokenaantallen. De telling gaat uit van de tekstlengte, zonder denkwerk en gelezen zoekresultaten. Het echte verbruik ligt hoger.
- **Edities uit een gesprek of geplande taak** tellen niet mee.
- **Werk je met een eigen API**, dan bewaart `analyse_ander_model.py` de echte aantallen in `verbruik.jsonl`.

Dit werkt in de Claude-versie, niet in Copilot.

## Bijwerken

Een nieuwe versie komt niet vanzelf op je account. Onderaan je zender staat welke versie je hebt. In de [lijst met wijzigingen](CHANGELOG.md) zie je wat er nieuw is.

1. Download de nieuwste [`nieuws-bijsluiter.skill`](https://github.com/Hameeteman/nieuws-bijsluiter/raw/main/nieuws-bijsluiter.skill) en installeer die zoals hierboven. Hij vervangt de oude.
2. Heb je al een zender? Begin een nieuwe chat en typ: `Werk mijn zender bij naar de nieuwste versie`, met de link van je zender erbij.

Je berichten, je keuzes en de link van je zender blijven hetzelfde. Staat er onderaan je zender geen versienummer, dan heb je een versie van voor 1.4.1.

## Bronnen

De [bronnenlijst](skill/nieuws-bijsluiter/references/bronnen.md) laat zien welke Nederlandse sites Claude kon openen, van de NOS en Teletekst tot regionale omroepen. Sommige sites laten dat niet toe. Heb je daar een abonnement, dan lees je het artikel zelf en plak je de tekst voor eigen gebruik. De skill zoekt geen omweg.

## Op je telefoon

### 1. In de Claude-app: alles werkt
Installeer de skill op een computer en laat Claude je zender maken. Open de zender daarna in de Claude-app op je telefoon. Hier kun je ook ophalen, analyseren en plakken.

### 2. Als leesapp op je startscherm
Een leesapp toont jouw editie, ook zonder internet. Zelf analyseren kan er niet mee.

1. Maak een kopie van deze repository met **Fork**.
2. Vraag Claude: `Maak een leesapp van mijn editie`. Je krijgt een map met bestanden.
3. Zet die bestanden in de map `docs` van jouw kopie, in plaats van het voorbeeld.
4. Ga op GitHub naar **Settings › Pages**. Kies **Deploy from a branch**, dan `main` en `/docs`.
5. Open het adres dat je krijgt op je telefoon:
   - **Android (Chrome):** menu › **Toevoegen aan startscherm** of **App installeren**
   - **iPhone (Safari):** deelknop › **Zet op beginscherm**

Voor een nieuwe editie vervang je alleen `docs/editie.json`.

> Je leesapp is openbaar. Kijk de editie eerst zelf na, en zet er nooit geplakte artikelen achter een betaalmuur in.

### 3. In de App Store of Google Play
Dat kan door de leesapp in te pakken met bijvoorbeeld [Capacitor](https://capacitorjs.com). Je hebt dan een ontwikkelaarsaccount nodig. Wil je ook analyses in die app, dan is een eigen server nodig die de API-sleutel bewaart en het gebruik begrenst. Zet een sleutel nooit in de app zelf.

## Microsoft Copilot

Er is een aparte versie voor Copilot Cowork. Die geeft de News Index, de bijsluiter en de achtergrond als tekst in de chat. De website en de leesapp zitten er niet in.

1. Download [`nieuws-bijsluiter-copilot.zip`](https://github.com/Hameeteman/nieuws-bijsluiter/raw/main/nieuws-bijsluiter-copilot.zip). Pak het bestand niet uit.
2. Open Cowork in Microsoft 365 Copilot en begin een nieuw gesprek.
3. Voeg het bestand toe en typ: `Installeer deze skill`.
4. Begin daarna een nieuw gesprek en typ: `Gebruik de skill nieuws-bijsluiter. Maak een bijsluiter bij dit bericht:` en plak de tekst erbij.

Dit kun je er ook mee doen:

- `Maak mijn News Index met Nederland, China en Economie`
- `Bijsluiter bij 4` of `Achtergrond bij 4`
- `Ververs Teletekst`
- `Toon mijn nieuwsinstellingen`
- `Welk model kan ik het best kiezen?`
- `Maak mijn News Index elke ochtend om 7 uur`

Heb je de skill al in Copilot? Voeg dan het nieuwe bestand toe en typ: `Vervang mijn skill nieuws-bijsluiter door deze versie`. Vraagt Copilot daarna om een bevestiging, typ dan `opslaan`. De huidige versie is 2.0.0.

Je hebt toegang tot Cowork nodig, en het gebruik telt mee voor je Copilot-tegoed. De skill is op 30 december 2026 in Cowork getest met een bericht vol ingebouwde fouten. Versie 2.0.0, met de News Index, is op 2 januari 2027 alleen met Claude getest en nog niet in Cowork. Alles staat open in de map [`copilot`](copilot/nieuws-bijsluiter).

## Een ander model dan Claude

`scripts/analyse_ander_model.py` werkt met elke dienst die een OpenAI-achtige chat-API heeft, ook met een lokaal model. Dit script zoekt niet op het web en zet daarom geen enkel feit op "bevestigd" of "onjuist".

## Grenzen

- Een taalmodel maakt fouten en heeft voorkeuren. Controleer belangrijke punten bij de bron.
- "Eén bron" betekent niet dat iets onwaar is.
- De skill beoordeelt tekst, geen bedoelingen van journalisten of media.
- Foto's, video en geluid worden niet gecontroleerd.
- Maak je een zender openbaar, dan ben jij verantwoordelijk voor de inhoud. Denk aan auteursrecht en aan wat je over anderen schrijft.

## Wat er nog komt

- [ ] Meer regionale en lokale bronnen
- [ ] Een vergelijking: hoe schrijven verschillende media over hetzelfde nieuws?
- [ ] Een terugblik: klopte het bericht een week later nog?
- [ ] Een Engelse versie

Heb je een idee of een bron? [Open een issue](https://github.com/Hameeteman/nieuws-bijsluiter/issues). Lees ook [hoe je kunt meewerken](CONTRIBUTING.md).

## In English

A Claude skill, currently in Dutch, that builds your own news channel. Each story comes with a fact-based "package leaflet": which claims are confirmed, how the text steers you, and what is missing. Download the `.skill` file, upload it in Claude under Plugins, and ask Claude to set it up in your language.

## Licentie

[MIT](LICENSE). Dit is een onafhankelijk project. Het is niet verbonden aan Anthropic, de NOS of een van de genoemde media.
