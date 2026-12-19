"""Shops around an address, openings and closures since a date, and what the trade sells for."""
import os

import requests

API = "https://etudelocale.fr/api/v1/"
ADRESSE = "12 rue Saint-Aubin, Angers"
s = requests.Session()
s.headers["Authorization"] = "Bearer " + os.environ["ETUDELOCALE_CLE"]


def appel(chemin, **parametres):
    r = s.get(API + chemin, params=parametres, timeout=180)
    r.raise_for_status()
    return r.json()


shops = appel("commerces", activite="boulangerie", adresse=ADRESSE, rayon=500)
print(shops["etablissements"], "bakeries within 500 metres")
for f in shops["features"]:
    print(f["properties"]["distance_m"], "m", f["properties"]["nom"], f["properties"]["adresse"])

moves = appel("mouvements", activite="boulangerie,restaurant", adresse=ADRESSE, rayon=800, depuis="2025-12-01")
print(moves["ouvertures"], "opened,", moves["fermetures"], "closed")

prices = appel("prix-fonds", activite="boulangerie", departement="49")
print("Median sale price in Maine-et-Loire:", prices["departement"]["prix_median_eur"], "euros")
