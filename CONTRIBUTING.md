# Meewerken

**Een bron voorstellen:** open een issue met de naam, het adres en het gebied. Vermeld of de site openbaar leesbaar is.

**Een fout melden:** beschrijf wat je vroeg, wat je kreeg en wat je verwachtte. Zet er geen tekst van achter een betaalmuur in.

**Iets aanpassen:**

1. Maak een fork en pas de bestanden in `skill/nieuws-bijsluiter` aan.
2. Verander je de regels voor feiten, pas dan alle drie de plekken aan: `references/methode.md`, `scripts/controleer_editie.py` en de functies `schoon` en `feitelijk` in `assets/index.html`. Pas ook de Copilot-versie aan: `copilot/nieuws-bijsluiter/references/methode.md`.
3. Draai `./bouw.sh`. Dat controleert het voorbeeld en maakt het `.skill`-bestand, de Copilot-versie en de leesapp opnieuw.
4. Zet je wijziging in `CHANGELOG.md` en open een pull request.

**Vaste uitgangspunten:** de mens oordeelt, alle politieke kleuren krijgen dezelfde maat, en een feit zonder bron laten we weg.
