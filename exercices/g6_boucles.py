# --- Application 6.1 ---
produits = ["Pommes", "Carottes", "Miel de montagne", "Jus de pomme"]
for produit in produits:
    print(produit.upper())

print("---")

for lettre in "VOLCANS":
    print(lettre)

print("---")

prix = [3.20, 2.10, 9.90, 3.50]
for p in prix:
    print(f"{p * 1.055:.2f} €")

# Réflexion : si j'ajoute un 5e prix, je modifie 1 seule ligne (la liste).
# Avec "une ligne par produit", il aurait fallu ajouter une ligne de calcul + une ligne de print.

# --- Application 6.2 ---
prix_miel = 9.90
for nb_pots in range(1, 11):
    print(f"{nb_pots} pots : {nb_pots * prix_miel:.2f} €")

print("---")

top_produits = ["Fromage de chèvre", "Miel de montagne", "Jus de pomme"]
for rang, produit in enumerate(top_produits, start=1):
    print(f"{rang}. {produit}")

# --- Application 6.3 ---
quantites = [6, 2, 8, 3, 8, 1]
prix = [3.20, 2.10, 1.50, 4.20, 3.50, 9.90]

# 1. Quantité totale
total_qte = 0
for q in quantites:
    total_qte += q
print(f"Quantité totale : {total_qte} (vérif sum : {sum(quantites)})")

# 2. CA total
ca_total = 0
for i in range(len(quantites)):
    ca_total += quantites[i] * prix[i]
print(f"CA total : {ca_total:.2f} €")

# 3. Plus petite quantité sans min()
plus_petite = quantites[0]
for q in quantites:
    if q < plus_petite:
        plus_petite = q
print(f"Plus petite quantité : {plus_petite}")

# Réflexion : si prix a 1 élément de moins, range(len(quantites)) va jusqu'à
# un i qui n'existe pas dans prix -> IndexError: list index out of range
# --- Application 6.4 ---
quantites_brutes = ["6", "", "8", "deux", "3", "-5", "4"]

nb_vides = 0
quantites_valides = []
for q in quantites_brutes:
    if not q.strip():
        nb_vides += 1
    elif q.strip().isdigit() and int(q.strip()) > 0:
        quantites_valides.append(int(q.strip()))

nb_rejetees = len(quantites_brutes) - len(quantites_valides)
taux_rejet = nb_rejetees / len(quantites_brutes) * 100
print(f"Quantités vides : {nb_vides}")
print(f"Quantités valides : {quantites_valides}")
print(f"Rejetées : {nb_rejetees} / {len(quantites_brutes)}, taux de rejet : {taux_rejet:.1f} %")

# Réflexion : taux élevé -> en entreprise, on ne supprime pas direct,
# on alerte le métier / on vérifie le fichier source.
# isdigit() refuse "-5" et "3.0" : c'est limitant, guide 8 = solution plus souple (try/except).
# --- Application 6.5 ---
stock = {"Pommes": 34, "Carottes": 3, "Miel de montagne": 12, "Jus de pomme": 0, "Yaourt nature": 4}

a_commander = []
for produit, quantite in stock.items():
    print(f"{produit} : {quantite}")
    if quantite == 0:
        print("  RUPTURE")
        a_commander.append(produit)
    elif quantite < 5:
        print("  À COMMANDER")
        a_commander.append(produit)

print(f"À commander : {', '.join(a_commander)}")
# --- Application 6.6 ---
ventes = [
    {"produit": "Pommes", "categorie": "Fruits et légumes", "quantite": 6, "prix": 3.20},
    {"produit": "Miel de montagne", "categorie": "Épicerie", "quantite": 3, "prix": 9.90},
    {"produit": "Carottes", "categorie": "Fruits et légumes", "quantite": 2, "prix": 2.10},
    {"produit": "Lentilles vertes", "categorie": "Épicerie", "quantite": 8, "prix": 4.20},
    {"produit": "Pommes", "categorie": "Fruits et légumes", "quantite": 4, "prix": 3.20},
]

# 1. Nombre de ventes par catégorie
nb_par_categorie = {}
for vente in ventes:
    cat = vente["categorie"]
    nb_par_categorie[cat] = nb_par_categorie.get(cat, 0) + 1
print(f"Ventes par catégorie : {nb_par_categorie}")

# 2. Quantité par produit
qte_par_produit = {}
for vente in ventes:
    prod = vente["produit"]
    qte_par_produit[prod] = qte_par_produit.get(prod, 0) + vente["quantite"]
print(f"Quantité par produit : {qte_par_produit}")

# 3. CA par catégorie
ca_par_categorie = {}
for vente in ventes:
    cat = vente["categorie"]
    ca_par_categorie[cat] = ca_par_categorie.get(cat, 0) + vente["quantite"] * vente["prix"]
for cat, ca in ca_par_categorie.items():
    print(f"CA {cat} : {ca:.2f} €")

# 4. Catégorie qui rapporte le plus
meilleure_cat = None
meilleur_ca = 0
for cat, ca in ca_par_categorie.items():
    if ca > meilleur_ca:
        meilleur_ca = ca
        meilleure_cat = cat
print(f"Catégorie top : {meilleure_cat} ({meilleur_ca:.2f} €)")

# Réflexion : 1 compte, 2 additionne des quantités, 3 additionne des montants.
# Ce qui change = la clé (catégorie/produit) et la valeur ajoutée.
# Ce qui reste = le motif regrouper : dict vide + .get(clé, 0) + +=
# = GROUP BY en SQL / TCD en Excel.
# --- Application 6.7 ---
epargne = 0
semaine = 0
while epargne < 480:
    epargne += 35
    semaine += 1
    print(f"Semaine {semaine} : {epargne} € épargnés")
print(f"Objectif atteint en {semaine} semaines : {epargne} €")

# 2. Demander une quantité jusqu'à nombre entier positif
quantite = ""
while not quantite.isdigit() or int(quantite) <= 0:
    quantite = input("Entrez une quantité (entier positif) : ").strip()
print(f"Quantité validée : {quantite}")

# Réflexion : for ne convient pas car on ne sait pas à l'avance
# combien de tentatives l'utilisateur va faire.
# --- Application 6.8 ---
montants = [19.2, 4.2, 59.4, 33.6, 73.2, 7.5]
trouvee = False
for i, montant in enumerate(montants):
    if montant > 50:
        print(f"Première grosse vente : position {i}, montant {montant} €")
        trouvee = True
        break
if not trouvee:
    print("Aucune grosse vente")

# Réflexion : break évite de parcourir tout le fichier pour rien.
# Sur 1 million de lignes, si la grosse vente est au début,
# on gagne énormément de temps.
# --- Activité finale ---
ventes = [
    {"id": "V001", "jour": "lundi", "magasin": "Clermont", "produit": "Carottes", "quantite": 1, "prix": 2.10},
    {"id": "V002", "jour": "lundi", "magasin": "Clermont", "produit": "Miel de montagne", "quantite": 3, "prix": 9.90},
    {"id": "V005", "jour": "lundi", "magasin": "Riom", "produit": "Yaourt nature", "quantite": 5, "prix": 1.50},
    {"id": "V009", "jour": "lundi", "magasin": "Issoire", "produit": "Fromage de chèvre", "quantite": 4, "prix": 5.80},
    {"id": "V013", "jour": "mardi", "magasin": "Clermont", "produit": "Miel de montagne", "quantite": 7, "prix": 9.90},
    {"id": "V016", "jour": "mardi", "magasin": "Riom", "produit": "Yaourt nature", "quantite": 5, "prix": 1.50},
    {"id": "V019", "jour": "mardi", "magasin": "Issoire", "produit": "Fromage de chèvre", "quantite": 8, "prix": 5.80},
    {"id": "V021", "jour": "mercredi", "magasin": "Clermont", "produit": "Pommes", "quantite": 7, "prix": 3.20},
    {"id": "V026", "jour": "mercredi", "magasin": "Riom", "produit": "Fromage de chèvre", "quantite": 2, "prix": 5.80},
    {"id": "V030", "jour": "mercredi", "magasin": "Issoire", "produit": "Carottes", "quantite": 4, "prix": 2.10},
]

# 1. Ajouter montant
for vente in ventes:
    vente["montant"] = round(vente["quantite"] * vente["prix"], 2)

# 2. CA total + moyenne
ca_total = 0
for vente in ventes:
    ca_total += vente["montant"]
print(f"CA total : {ca_total:.2f} €")
print(f"Montant moyen : {ca_total / len(ventes):.2f} €")

# 3. CA par magasin et par jour
ca_par_magasin = {}
ca_par_jour = {}
for vente in ventes:
    ca_par_magasin[vente["magasin"]] = ca_par_magasin.get(vente["magasin"], 0) + vente["montant"]
    ca_par_jour[vente["jour"]] = ca_par_jour.get(vente["jour"], 0) + vente["montant"]
print(f"CA par magasin : {ca_par_magasin}")
print(f"CA par jour : {ca_par_jour}")

# 4. Produits Clermont vs Issoire
produits_clermont = set()
produits_issoire = set()
for vente in ventes:
    if vente["magasin"] == "Clermont":
        produits_clermont.add(vente["produit"])
    if vente["magasin"] == "Issoire":
        produits_issoire.add(vente["produit"])
print(f"Communs Clermont / Issoire : {produits_clermont & produits_issoire}")

# 5. Plus grosse vente
plus_grosse = ventes[0]
for vente in ventes:
    if vente["montant"] > plus_grosse["montant"]:
        plus_grosse = vente
print(f"Plus grosse vente : {plus_grosse['id']} ({plus_grosse['montant']} €)")

# 6. Classement magasins
classement = sorted(ca_par_magasin.items(), key=lambda couple: couple[1], reverse=True)
for rang, (magasin, ca) in enumerate(classement, start=1):
    print(f"{rang}. {magasin} : {ca:.2f} €")
    