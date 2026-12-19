# Isochrone and population API for France

Code examples for the [Étude Locale isochrone API](https://etudelocale.fr/en/isochrone-api/): send an address in mainland France, get back the areas reachable on foot, by bike, by public transport or by car, with the number of residents in each.

- **Four travel modes.** Walking street by street (IGN BD TOPO), cycling with slopes (OpenStreetMap, IGN BD ALTI), public transport on official timetables, driving with free-flowing, daytime or rush-hour traffic (IGN Géoplateforme).
- **Residents in every area**, from the Insee 200 m population grid, with optional households and standard of living, age and housing breakdown, and the number of businesses of a trade (Insee Sirene).
- **Isochrones and isodistances**, from or towards the address, 1 to 60 minutes (180 by car).
- **Hand-drawn polygons** (`POST /api/v1/zone`) and **overlap of two to eight addresses** (`GET /api/v1/croisement`), each resident counted once.
- **Shops around an address** (`GET /api/v1/commerces`): name, address and distance, for 139 trades (Insee Sirene). 20 rows by default, up to 500.
- **Openings and closures** since a date (`GET /api/v1/mouvements`).
- **Business sale prices** (`GET /api/v1/prix-fonds`) and **trade benchmarks** (`GET /api/v1/reperes`): density, survival, median revenue and net income.
- **GeoJSON, KML or CSV**, under the French Open Licence 2.0.

100 zones free every month, then pay as you go. [Get a free key](https://etudelocale.fr/carte-isochrone/api/compte/) (GitHub sign-in or email code), then set it as `ETUDELOCALE_CLE`.

## Ten lines of Python

```python
import os, requests

r = requests.get("https://etudelocale.fr/api/v1/isochrone", params={
    "adresse": "12 rue Saint-Aubin, Angers",
    "modes": "pied,voiture",
    "minutes": "10,20",
}, headers={"Authorization": "Bearer " + os.environ["ETUDELOCALE_CLE"]}, timeout=180)
r.raise_for_status()
for zone in r.json()["features"]:
    print(zone["properties"]["nom"], zone["properties"]["habitants"])
```

Parameter names are French: `adresse` (address), `modes` (`pied` on foot, `velo` bike, `transports` public transport, `voiture` car), `minutes`, `habitants` (residents).

## Examples

| File | What it does |
|---|---|
| [`python/isochrone.py`](python/isochrone.py) | Areas at 10 and 20 minutes on foot and by car, with their residents |
| [`python/population_detail.py`](python/population_detail.py) | Residents within 10 minutes on foot, broken down by age and household type |
| [`python/croisement.py`](python/croisement.py) | Two addresses compared, residents they share |
| [`python/zone_dessinee.py`](python/zone_dessinee.py) | Residents and households of a polygon you draw |
| [`python/commerces.py`](python/commerces.py) | Shops around an address, recent openings and closures, sale prices of the trade |
| [`javascript/isochrone.mjs`](javascript/isochrone.mjs) | The same call in Node 18 |
| [`curl/exemples.sh`](curl/exemples.sh) | GeoJSON and CSV downloads from the command line |
| [`qgis/console.py`](qgis/console.py) | Isochrones straight into a QGIS layer |

## Packages

- [etudelocale-python](https://github.com/etudelocale/etudelocale-python), a Python client
- [etudelocale-js](https://github.com/etudelocale/etudelocale-js), a JavaScript client for Node 18 and later
- [n8n-nodes-etudelocale](https://github.com/etudelocale/n8n-nodes-etudelocale), a node for n8n workflows

## Documentation

- [Isochrone API for France](https://etudelocale.fr/en/isochrone-api/) and [Population around an address API](https://etudelocale.fr/en/population-api/), in English
- [Places API for France](https://etudelocale.fr/en/places-api-france/): shops around an address
- [Full documentation](https://etudelocale.fr/carte-isochrone/api/), in French: every parameter, field and error
- [OpenAPI 3.1 description](https://etudelocale.fr/api/v1/openapi.json), for Postman, Insomnia, Swagger or code generators
- [Isochrone map](https://etudelocale.fr/carte-isochrone/), to try it by hand

---

## En français

Exemples de code pour l'[API isochrone d'Étude Locale](https://etudelocale.fr/api-isochrone/) : une adresse de France métropolitaine en entrée, les zones atteintes à pied, à vélo, en transports en commun ou en voiture en sortie, avec les habitants de chacune. En option, les ménages et le niveau de vie, le détail des habitants par âge et par logement, le nombre de commerces d'une activité, les habitants d'une zone dessinée et le croisement de deux à huit adresses. Quatre appels portent sur les commerces : ceux d'un secteur avec leur nom et leur distance, les ouvertures et fermetures, les prix de vente des fonds, les repères de chiffre d'affaires.

100 zones gratuites chaque mois, puis un prix par zone. [Créez une clé gratuite](https://etudelocale.fr/carte-isochrone/api/compte/), puis placez-la dans la variable `ETUDELOCALE_CLE`. Le [mode d'emploi complet](https://etudelocale.fr/carte-isochrone/api/) décrit chaque paramètre. Voir aussi l'[API population autour d'une adresse](https://etudelocale.fr/api-population/).

## Licence

Code examples under the MIT licence. Data returned by the API under the [Licence Ouverte 2.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence), with the attribution given in each answer.

Contact: contact@etudelocale.fr
