import os, requests

r = requests.get("https://etudelocale.fr/api/v1/isochrone", params={
    "adresse": "12 rue Saint-Aubin, Angers",
    "modes": "pied,voiture",
    "minutes": "10,20",
}, headers={"Authorization": "Bearer " + os.environ["ETUDELOCALE_CLE"]}, timeout=180)
r.raise_for_status()
for zone in r.json()["features"]:
    print(zone["properties"]["nom"], zone["properties"]["habitants"])
