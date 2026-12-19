# Console Python de QGIS (Extensions > Console Python). Remplacez el_votre_cle par votre clé.
# La couche est recalculée à chaque ouverture du projet : exportez-la dans un fichier pour la garder.
cle = "el_votre_cle"
url = ("https://etudelocale.fr/api/v1/isochrone?adresse=12+rue+Saint-Aubin+Angers"
       "&modes=pied,velo&minutes=5,10,15&cle=" + cle)
iface.addVectorLayer(url, "Isochrones", "ogr")
