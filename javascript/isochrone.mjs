// Node 18 ou plus : node isochrone.mjs
const url = new URL("https://etudelocale.fr/api/v1/isochrone");
url.search = new URLSearchParams({ adresse: "12 rue Saint-Aubin, Angers", modes: "pied", minutes: "5,10,15" });
const r = await fetch(url, { headers: { Authorization: `Bearer ${process.env.ETUDELOCALE_CLE}` } });
if (!r.ok) throw new Error(`${r.status} ${await r.text()}`);
for (const zone of (await r.json()).features) console.log(zone.properties.nom, zone.properties.habitants);
