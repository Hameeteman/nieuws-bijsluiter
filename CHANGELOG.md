# Wijzigingen

## Copilot-versie 2.0.0 - 2 januari 2027
- Nieuw in Copilot: de News Index als tekst in de chat, met Teletekst bovenaan en daaronder je eigen categorieën
- Het nieuwste nieuws staat voorop, met de tijd erbij. Koppen zijn genummerd: typ "bijsluiter bij 4" of "achtergrond bij 4"
- Verversen voegt nieuws toe en houdt de nummers gelijk. Je kunt ook één categorie verversen
- Strengere regels voor bronnen: de titel moet bij de kop passen, geen overzichtspagina's, en "(liveblog)" erbij als het om een liveblog gaat
- Instellingen in de chat, met advies over model en denkkracht per soort werk, en een prompt om de News Index op vaste tijden te laten maken
- Nog niet in Copilot zelf getest

## 2.5.2 - 2 januari 2027
- De uitleg "Zo werkt de bijsluiter" staat nu onder Instellingen. De link "Zo werkt het" bovenaan brengt je er direct naartoe. In de leesversie blijft de uitleg onderaan de pagina staan

## 2.5.1 - 2 januari 2027
- Heeft je zender een News Index, dan is "Mijn nieuws" weg: ook de instellingen en bronnen die er alleen voor waren. Zenders zonder News Index en de leesversie houden "Mijn nieuws"
- Bij de automatische ronde voor de dagelijkse editie staat dat je die dan kunt uitzetten

## 2.5.0 - 2 januari 2027
- Nieuw: een pagina Instellingen, met categorieën, bronnen, Mijn nieuws, Claude-model, budget en automatisch verversen. "Mijn zender" is daarin opgegaan
- Je kiest apart een model en een kracht voor nieuws ophalen, analyse en achtergrond. Bij elke keuze staat een schatting van tijd en kosten. De startwaarden zijn Sonnet laag, Opus gemiddeld en Sonnet gemiddeld
- Budget: kies hoeveel vragen per dag je hooguit aan Claude stelt. De pagina telt je andere apparaten mee. Automatische rondes tellen niet mee
- Automatisch verversen: zie en wijzig de tijden en het model van je eigen geplande taken voor deze site. Dat werkt alleen als je de pagina daar toestemming voor geeft

## 2.4.0 - 2 januari 2027
- Teletekst heeft een eigen knop om te verversen en doet mee met "Ververs nu". De pagina kan Teletekst niet zelf openen. De knop zoekt daarom het nieuwste van de NOS en zet dat boven de koppen van pagina 101, zonder paginanummer
- De koppen van pagina 101 blijven staan, met de tijd waarop ze zijn gelezen. Alleen als er over een onderwerp echt iets nieuws is, komt de nieuwe kop ervoor in de plaats. Een kop waar je al een bijsluiter van maakte, blijft altijd staan
- Verversen is sneller: kortere zoekrondes, vier categorieën tegelijk in plaats van twee, en je ziet de eerste koppen al terwijl Claude nog schrijft
- Valt de verbinding met Claude weg, dan probeert de pagina het nog twee keer, met een pauze ertussen

## 2.3.4 - 2 januari 2027
- Verversen voegt nieuws toe. Wat je al zag blijft staan tot het een dag oud is, tenzij het niet past of is achterhaald
- Opgelost: een brede categorie, zoals een land, kon leeg blijven terwijl er wel nieuws was. Claude zoekt daar nu door, ook in de taal van dat land, en doet zo nodig vanzelf een tweede zoekronde
- Valt de verbinding met Claude weg, dan probeert de pagina het eerst zelf één keer opnieuw

## 2.3.3 - 2 januari 2027
- Nieuws moet echt over de categorie gaan. Bij verversen haalt de pagina koppen weg die er niet bij horen
- Nieuws dat al in een andere categorie staat, komt er niet zomaar nog eens bij
- Overzichtspagina's, podcasts en nieuwsbrieven tellen niet meer als bron. Bij een liveblog staat "(liveblog)" achter de naam, omdat titel en foto daar anders kunnen zijn
- Heeft een smalle categorie vandaag geen nieuws, dan mogen er hooguit drie berichten van de laatste week staan, onder "Ouder nieuws"

## 2.3.2 - 2 januari 2027
- Opgelost: onder een kop kon de tekst van een ander bericht staan. Dat gebeurde bij sites die het nummer van een artikel achter het vraagteken zetten. Dat nummer telt nu mee
- Een kop krijgt alleen een bewaard bericht of een bewaarde bijsluiter als ook de titels op elkaar lijken. Zo gaat het ook goed als een liveblog bij ander nieuws terugkomt

## 2.3.1 - 2 januari 2027
- Het nieuws van Teletekst 102 (binnenland) en 103 (buitenland) staat nu ook in je eigen categorieën. Het blijft 12 uur staan, ook als je zelf ververst
- Verversen zoekt bij brede categorieën, zoals een land, ook apart op politiek, politie, verkeer, zorg, geld en weer
- Opgelost: een categorie kon leeg lijken doordat het nieuws al onder Teletekst stond

## 2.3.0 - 2 januari 2027
- De News Index zet vers nieuws voorop. Claude zoekt eerst naar de laatste 12 uur en daarna pas naar de rest van de dag. Nieuws met nog weinig bronnen valt niet meer af
- Claude krijgt mee welke koppen je al ziet. Die komen alleen terug als ze nog belangrijk zijn of als er iets nieuws is gebeurd
- Achter elke kop staat de tijd. De pagina controleert die zelf: bij verversen valt nieuws van meer dan 24 uur oud af, en wat ouder is dan 12 uur staat onder de knop "Ouder nieuws"
- Is er niets nieuws gevonden, dan blijft staan wat nog geen dag oud is

## 2.2.0 - 2 januari 2027
- Nieuw in de News Index: Teletekst als vaste eerste categorie, met alle onderwerpen van pagina 101. Hij staat los van je eigen categorieën, telt niet mee voor het maximum van 8 en wordt nooit verborgen
- Tik op een kop onder Teletekst en je ziet meteen het hele bericht, in eigen woorden, op basis van de Teletekst-pagina met dat nummer
- Teletekst gebruikt paginanummers steeds opnieuw. Een bijsluiter hoort daarom bij de pagina én de kop, zodat hij niet aan ander nieuws blijft hangen
- Een categorie mag een eigen tijd hebben (`stand`). Zo zie je het als een categorie ouder is dan de rest

## 2.1.1 - 1 januari 2027
- De ronde knoppen per categorie zijn weg, want je klapt categorieën nu open en dicht. Eén categorie verversen doe je onderaan die categorie

## 2.1.0 - 1 januari 2027
- Categorieën in de News Index kun je open- en dichtklappen. Achter elke categorie staat hoeveel koppen erin zitten
- Bij meer dan drie categorieën staat eerst alleen de bovenste open. Met één knop klap je alles open of dicht, en de pagina onthoudt je keuze

## 2.0.2 - 1 januari 2027
- De demo in je browser toont nu echt nieuws over Microsoft en AI, met bij elk bericht een bijsluiter en achtergrond
- De verzonnen voorbeelden in de skill blijven alleen het formaat laten zien

## 2.0.1 - 1 januari 2027
- In het voorbeeld van de News Index heeft nu elke kop een bericht, een bijsluiter en achtergrond. Eerst had alleen de eerste kop die

## 2.0.0 - 1 januari 2027
- Nieuw, als proef: de News Index. Eén scherm met de hoofdpunten per categorie, zoals je vroeger door teletekst bladerde
- Achter elke kop staan het aantal bronnen en een snelle schatting van de sturing door de redactie. Tik op een kop voor het bericht, de bijsluiter en de achtergrond
- Koppen met drie blokjes kun je verbergen. Je ziet altijd hoeveel er verborgen zijn
- Je kiest zelf je categorieën. Verversen kan met een knop of met een geplande taak op vaste tijden
- Je bestaande overzicht blijft staan, onder "Mijn nieuws"

## 1.9.1 - 31 december 2026
- Ook de items in de themarij hebben een kruisje. Je haalt er de berichten van dat thema mee weg, en ze komen niet terug als je vers nieuws ophaalt

## 1.9.0 - 31 december 2026
- Gezochte onderwerpen staan in een eigen rij, "Mijn onderwerpen". Met het kruisje verwijder je een onderwerp, met "Zet terug" haal je het laatste weer terug
- Haal je veel nieuws op, dan verdwijnt gewoon nieuws eerder dan je eigen onderwerpen en geplakte artikelen

## 1.8.0 - 31 december 2026
- Zelf een bericht controleren: ook daar staat nu de knop Achtergrond, met dezelfde feitenregels en de mogelijkheid om door te vragen
- Je kunt de achtergrond al laten zoeken terwijl de bijsluiter nog wordt gemaakt
- De skill biedt na een bijsluiter in het gesprek ook de achtergrond aan. Dat geldt ook voor de Copilot-versie (1.6.0)

## 1.7.0 - 31 december 2026
- Je zender houdt op de achtergrond bij hoeveel hij Claude gebruikt: per dag, soort werk, onderwerp en bericht. Vraag in Claude: "Wat verbruikt mijn zender?"
- Het overzicht staat niet op de pagina en is alleen voor jezelf te lezen
- Tokens zijn een schatting uit de tekstlengte, want Claude geeft de pagina geen echte aantallen. Met een eigen API worden ze wel gemeten

## 1.6.0 - 31 december 2026
- Bovenaan staan de drie belangrijkste berichten, compact en aan te tikken. Het grote blok met één bericht is weg
- De keuze voor model en diepgang staat onder "Mijn zender"
- Gezochte onderwerpen staan na het nieuws van vandaag

## 1.5.1 - 31 december 2026
- Veel sneller bij een lange lijst berichten: de pagina kon zo traag worden dat hij leek vast te lopen
- Knop om ontbrekende bijsluiters af te maken, bijvoorbeeld na een onderbreking
- Antwoordt Claude niet meer, dan stopt de pagina zelf met een duidelijke melding
- Lange lijsten tonen tien berichten tegelijk

## 1.5.0 - 30 december 2026
- Zoeken op een eigen onderwerp: Claude zoekt artikelen en maakt bij elk artikel een bijsluiter. Ze blijven staan tot je ze verwijdert
- Dezelfde mogelijkheid in de Copilot-versie

## Copilot-versie 1.4.1 - 30 december 2026
- Zelfde bronregels als de Claude-versie: de oorspronkelijke bron eerst, en sites die elkaar overnemen tellen als één
- Bij elk feit staat de soort bron
- De achtergrond wordt per onderdeel opgezocht

## 1.4.1 - 30 december 2026
- Het versienummer staat onderaan de pagina
- Uitleg om een bestaande zender bij te werken, met behoud van je berichten en keuzes

## 1.4.0 - 30 december 2026
- Zoekt voor de achtergrond eerst bij de oorspronkelijke bron, zoals de toezichthouder, de wet of de fabrikant
- Bij elk feit staat wat voor bron eronder ligt: officieel, nieuwsredactie of overige bron
- Meer officiële Nederlandse sites herkend, zoals RDW, politie, NVWA en Belastingdienst

## 1.3.1 - 30 december 2026
- De achtergrond wordt in vier losse stappen opgezocht. Wat gevonden is blijft staan, en je kunt alleen de rest opnieuw laten zoeken
- Duidelijke melding als een analyse te lang duurt
- Overzichtelijke keuze: redactiekeuze, alles of bronnen op één rij. De bronnen klappen open als je erop tikt
- Teletekst staat onder het nieuws

## 1.3.0 - 30 december 2026
- Vers nieuws ophalen gaat in stappen: elk bericht verschijnt zodra het klaar is, en bij een storing blijft bewaard wat al af is
- Knop "Haal vers nieuws op" bovenaan het overzicht
- Het voorbeeld verdwijnt zodra je zelf nieuws hebt opgehaald
- Je keuzes en opgehaalde berichten gaan mee naar je andere apparaten
- Duidelijkere foutmeldingen

## 1.2.1 - 30 december 2026
- Spelfout verbeterd: "één bron" in de telling boven een bericht

## 1.2.0 - 30 december 2026
- Nieuwe status `onjuist`, alleen met een officiële bron of twee andere sites
- Eén claim per feit, de oorspronkelijke bron eerst en bij lopend nieuws de nieuwste versie
- Aparte versie voor Microsoft Copilot Cowork

## 1.1.0 - 30 december 2026
- Doorvragen in de achtergrond, met dezelfde regels voor feiten
- Achtergrond in groepen: begrippen, techniek, partijen en wat eraan voorafging
- Reformatorisch Dagblad verplaatst: artikelen zijn niet te openen

## 1.0.0 - 30 december 2026
- Bijsluiter per bericht: echtheid, feiten, sturing en wat ontbreekt
- Achtergrond met alleen controleerbare feiten
- Keuze uit Claude-model en diepgang
- Redactiekeuze en zelf bronnen kiezen
- Geteste lijst met Nederlandse en regionale bronnen, en Teletekst
- Zelf een artikel plakken en controleren
- Leesapp voor op de telefoon
