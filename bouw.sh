#!/bin/sh
# Controleert het voorbeeld en maakt het .skill-bestand, de Copilot-versie en de leesapp opnieuw.
set -e
cd "$(dirname "$0")"
S=skill/nieuws-bijsluiter
export PYTHONDONTWRITEBYTECODE=1
python3 $S/scripts/controleer_editie.py $S/assets/voorbeeld-editie.json
python3 $S/scripts/maak_app.py $S/assets/voorbeeld-editie.json docs "Bijsluiter"
rm -f nieuws-bijsluiter.skill
(cd skill && python3 -m zipfile -c ../nieuws-bijsluiter.skill nieuws-bijsluiter)
rm -f nieuws-bijsluiter-copilot.zip
(cd copilot && python3 -m zipfile -c ../nieuws-bijsluiter-copilot.zip nieuws-bijsluiter)
echo "Klaar"
