import os, requests

r = requests.get("https://etudelocale.fr/api/v1/isochrone", params={
    "adresse": "12 rue Saint-Aubin, Angers",
    "modes": "pied",
    "minutes": "10",
    "detail": "oui",        # part de chaque âge et de chaque type de ménage
    "geometrie": "non",     # les chiffres seulement, sans le tracé
}, headers={"Authorization": "Bearer " + os.environ["ETUDELOCALE_CLE"]}, timeout=180)
r.raise_for_status()
zone = r.json()["features"][0]["properties"]
print(zone["nom"], zone["habitants"], "habitants")
for cle, part in zone["detail_habitants"].items():
    print(f"  {cle}: {part}")
