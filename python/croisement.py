import os, requests

r = requests.get("https://etudelocale.fr/api/v1/croisement", params={
    "adresses": "12 rue Saint-Aubin, Angers|1 place de la Gare, Angers",
    "mode": "pied",
    "minutes": "10",
    "geometrie": "non",
}, headers={"Authorization": "Bearer " + os.environ["ETUDELOCALE_CLE"]}, timeout=240)
r.raise_for_status()
c = r.json()["croisement"]
print("Habitants des deux zones, chacun compté une fois :", c["reunion"]["habitants"])
print("Habitants communs aux deux zones :", c["communs"]["habitants"])
