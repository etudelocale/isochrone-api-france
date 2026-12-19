import os, requests

contour = {"type": "Polygon", "coordinates": [[
    [-0.56, 47.466], [-0.549, 47.466], [-0.549, 47.4735], [-0.56, 47.4735], [-0.56, 47.466],
]]}
r = requests.post("https://etudelocale.fr/api/v1/zone", params={"demographie": "oui"}, json=contour,
                  headers={"Authorization": "Bearer " + os.environ["ETUDELOCALE_CLE"]}, timeout=180)
r.raise_for_status()
zone = r.json()["features"][0]["properties"]
print(zone["habitants"], "habitants,", zone["menages"], "ménages sur", zone["surface_km2"], "km²")
