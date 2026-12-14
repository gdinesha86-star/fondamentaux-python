# --- Application 7.1 ---
def appliquer_remise(montant, taux=10):
    """Renvoie le montant après remise, arrondi à 2 décimales."""
    return round(montant * (1 - taux / 100), 2)

print(appliquer_remise(59.40))
print(appliquer_remise(59.40, 25))

def nettoyer_texte(texte):
    """Renvoie le texte sans espaces autour, avec majuscule au début."""
    return texte.strip().capitalize()

print(nettoyer_texte("  riom "))
print(nettoyer_texte("MIEL DE MONTAGNE"))

def evolution(avant, apres):
    """Renvoie l'évolution en % entre deux valeurs."""
    return round((apres - avant) / avant * 100, 2)

print(evolution(377.5, 412.0))
# --- Application 7.2 ---
def statut_objectif(ca, objectif):
    """Renvoie 'atteint', 'presque atteint' (>= 90 %) ou 'non atteint'."""
    if ca >= objectif:
        return "atteint"
    elif ca >= objectif * 0.9:
        return "presque atteint"
    else:
        return "non atteint"

for magasin, ca, objectif in [("Clermont", 377.50, 350), ("Riom", 279.10, 300), ("Issoire", 276.50, 320)]:
    print(f"{magasin} : {ca} € -> {statut_objectif(ca, objectif)}")

nb_atteints = 0
for ca, objectif in [(377.50, 350), (279.10, 300), (276.50, 320)]:
    if statut_objectif(ca, objectif) == "atteint":
        nb_atteints += 1
print(f"Magasins ayant atteint l'objectif : {nb_atteints}")

# Réflexion : si statut_objectif faisait print au lieu de return,
# on ne pourrait pas tester == "atteint" ni compter : print renvoie None.
# Une fonction qui return est réutilisable, une qui print ne sert qu'à afficher.
# --- Application 7.3 ---
TVA = 5.5

def prix_ttc(prix_ht):
    montant_tva = prix_ht * TVA / 100
    return prix_ht + montant_tva

print(prix_ttc(20))
print(TVA)
# print(montant_tva) -> NameError: name 'montant_tva' is not defined
# car montant_tva est locale à la fonction, elle n'existe pas dehors.

total = 0

def changer_total():
    total = 100
    return total

print(changer_total())
print(total)  # reste 0 : la fonction a créé son propre total local

# Réflexion : la fonction ne peut pas modifier par accident les variables
# du reste du programme -> protection, chaque fonction est isolée.
# --- Application 7.4 ---
def compter_par(ventes, cle):
    """Renvoie un dictionnaire {groupe: nombre de ventes}."""
    resultat = {}
    for vente in ventes:
        groupe = vente[cle]
        resultat[groupe] = resultat.get(groupe, 0) + 1
    return resultat

def valeurs_distinctes(ventes, cle):
    """Renvoie l'ensemble des valeurs distinctes d'une colonne."""
    return {vente[cle] for vente in ventes}

ventes_g6 = [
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

print(compter_par(ventes_g6, "magasin"))
print(compter_par(ventes_g6, "jour"))
print(compter_par(ventes_g6, "produit"))
print(valeurs_distinctes(ventes_g6, "magasin"))
print(valeurs_distinctes(ventes_g6, "produit"))

# Réflexion : une fois la fonction écrite, le calcul "par jour" coûte 1 ligne.
# En guide 6, il fallait réécrire toute la boucle à chaque fois.
# --- Activité finale : boîte à outils ---
def calculer_montant(quantite, prix):
    """Renvoie le montant arrondi à 2 décimales."""
    return round(quantite * prix, 2)

def ajouter_montants(ventes):
    """Ajoute la clé 'montant' à chaque vente et renvoie la liste."""
    for vente in ventes:
        vente["montant"] = calculer_montant(vente["quantite"], vente["prix"])
    return ventes

def ca_total(ventes):
    """Renvoie la somme des montants d'une liste de ventes."""
    total = 0
    for vente in ventes:
        total += vente["montant"]
    return round(total, 2)

def ca_par(ventes, cle):
    """Renvoie un dictionnaire {groupe: CA} regroupé selon la colonne cle."""
    resultat = {}
    for vente in ventes:
        groupe = vente[cle]
        resultat[groupe] = resultat.get(groupe, 0) + vente["montant"]
    return resultat

def top(dictionnaire, n=3):
    """Renvoie les n plus grands couples (clé, valeur), triés par valeur décroissante."""
    return sorted(dictionnaire.items(), key=lambda couple: couple[1], reverse=True)[:n]

def afficher_rapport(ventes, objectifs):
    """Affiche le CA total, le CA par magasin avec statut, et le top 3 produits."""
    print(f"CA total : {ca_total(ventes):.2f} €")
    for magasin, ca in ca_par(ventes, "magasin").items():
        print(f"{magasin} : {ca:.2f} € ({statut_objectif(ca, objectifs[magasin])})")
    print("Top 3 produits :")
    for rang, (produit, ca) in enumerate(top(ca_par(ventes, "produit")), start=1):
        print(f"{rang}. {produit} : {ca:.2f} €")

def main():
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
    objectifs = {"Clermont": 120, "Riom": 28, "Issoire": 80}
    ventes = ajouter_montants(ventes)
    afficher_rapport(ventes, objectifs)

main()

# Réflexion : main() appelle ajouter_montants -> calculer_montant,
# puis afficher_rapport -> ca_total, ca_par, statut_objectif, top.
# C'est comme l'algorithme du guide 0 : un enchaînement d'étapes.
# CA par catégorie demain = 1 ligne : print(ca_par(ventes, "categorie"))
# si la clé "categorie" existe, sinon il faut l'ajouter aux données.
