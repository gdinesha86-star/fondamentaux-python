# --- Application 9.1 ---
import math
import statistics
import random
from datetime import datetime

ca_journalier = [62.5, 48.0, 71.2, 55.9, 80.3, 59.6]
print(f"Moyenne : {statistics.mean(ca_journalier):.2f}")
print(f"Médiane : {statistics.median(ca_journalier)}")
print(f"Écart-type : {statistics.stdev(ca_journalier):.2f}")

print(f"Cartons de 12 pour 70 pots : {math.ceil(70 / 12)}")

jour = datetime.strptime("2026-02-07", "%Y-%m-%d").date()
print(jour.strftime("%d/%m/%Y"))
jours = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]
print(jours[jour.weekday()])

random.seed(6)
print(f"Magasin à auditer : {random.choice(['Clermont', 'Riom', 'Issoire'])}")
# --- Application 9.2 ---
import csv
from pathlib import Path

# Essaie : donnees/ à la racine, puis exercices/donnes/, puis à côté du script
candidats = [
    Path("donnees/catalogue_produits.csv"),
    Path("exercices/donnees/catalogue_produits.csv"),
    Path(__file__).parent / "donnees" / "catalogue_produits.csv",
    Path(__file__).parent.parent / "donnees" / "catalogue_produits.csv",
    Path("catalogue_produits.csv"),
]

chemin = None
for c in candidats:
    print(f"Test : {c} -> existe ? {c.exists()}")
    if c.exists():
        chemin = c
        break

produits = []
if chemin is None:
    print("Fichier catalogue introuvable partout")
else:
    print(f"Fichier trouvé : {chemin}")
    with open(chemin, encoding="utf-8", newline="") as fichier:
        lecteur = csv.DictReader(fichier)
        produits = list(lecteur)

print(f"Nombre de produits : {len(produits)}")
prix_liste = []
origines = set()
for p in produits:
    prix = float(p["prix_unitaire"])
    prix_liste.append(prix)
    origines.add(p["origine"])
    print(f"{p['produit']} : {prix:.2f} €")

if prix_liste:
    print(f"Prix moyen catalogue : {statistics.mean(prix_liste):.2f} €")
print(f"Origines : {origines}")
# --- Application 9.3 ---
resume = [
    {"indicateur": "nombre_produits", "valeur": len(produits)},
    {"indicateur": "prix_moyen", "valeur": round(statistics.mean(prix_liste), 2) if prix_liste else 0},
    {"indicateur": "prix_max", "valeur": max(prix_liste) if prix_liste else 0},
]

with open("resume_catalogue.csv", "w", encoding="utf-8", newline="") as fichier:
    ecrivain = csv.DictWriter(fichier, fieldnames=["indicateur", "valeur"])
    ecrivain.writeheader()
    ecrivain.writerows(resume)

print("Fichier resume_catalogue.csv créé !")

# Réflexion : on écrit en CSV pour que le fichier soit réutilisable
# dans Excel / pandas, pas juste affiché dans le terminal.
