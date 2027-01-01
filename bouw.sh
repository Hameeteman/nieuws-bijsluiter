#!/bin/sh
# Controleert het voorbeeld en maakt het .skill-bestand, de Copilot-versie en de leesapp opnieuw.
set -e
cd "$(dirname "$0")"
S=skill/nieuws-bijsluiter
export PYTHONDONTWRITEBYTECODE=1
V=$(sed -n 's/^## \([0-9.]*\) .*/\1/p' CHANGELOG.md | head -1)
grep -q "versie $V\." $S/assets/index.html || { echo "Zet versie $V onderaan assets/index.html"; exit 1; }
python3 $S/scripts/controleer_editie.py $S/assets/voorbeeld-editie.json
python3 $S/scripts/controleer_index.py $S/assets/voorbeeld-newsindex.json
# De demo op GitHub Pages toont echt nieuws uit de map demo; de voorbeelden in de skill zijn verzonnen.
python3 $S/scripts/maak_app.py demo/editie.json docs "Bijsluiter" demo/newsindex.json
python3 demo/afmaken.py
rm -f nieuws-bijsluiter.skill
(cd skill && python3 -m zipfile -c ../nieuws-bijsluiter.skill nieuws-bijsluiter)
rm -f nieuws-bijsluiter-copilot.zip
(cd copilot && python3 -m zipfile -c ../nieuws-bijsluiter-copilot.zip nieuws-bijsluiter)
echo "Klaar"
