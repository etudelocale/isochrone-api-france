#!/bin/sh
# Zones à 5, 10 et 15 minutes à pied, enregistrées en GeoJSON
curl -G "https://etudelocale.fr/api/v1/isochrone" -H "Authorization: Bearer $ETUDELOCALE_CLE" \
  --data-urlencode "adresse=12 rue Saint-Aubin, Angers" -d "modes=pied" -d "minutes=5,10,15" -o zones.geojson

# Les mêmes zones en tableau CSV, avec les ménages et le niveau de vie
curl -G "https://etudelocale.fr/api/v1/isochrone" -H "Authorization: Bearer $ETUDELOCALE_CLE" \
  --data-urlencode "adresse=12 rue Saint-Aubin, Angers" -d "modes=pied" -d "minutes=5,10,15" -d "demographie=oui" -d "format=csv" -o zones.csv

# La liste des activités dont on peut compter les commerces (sans clé)
curl "https://etudelocale.fr/api/v1/activites"
