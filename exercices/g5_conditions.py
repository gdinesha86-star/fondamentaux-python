# Logigramme 5.3 : voir exercices/logigramme_5_3.md
# --- Application 5.1 ---
stock = 12
seuil_alerte = 5

if stock < seuil_alerte:
    print("Alerte : réapprovisionner")
print(f"Stock actuel : {stock}")

# --- Application 5.2 ---
nombre = int(input("Nombre de produits : "))
if nombre % 2 == 0:
    print("Pair")
else:
    print("Impair")

# --- Application 5.3 ---
montant = float(input("Montant de la vente : "))
if montant < 10:
    categorie = "petite"
elif montant < 30:
    categorie = "moyenne"
elif montant < 60:
    categorie = "grosse"
else:
    categorie = "exceptionnelle"
print(f"Catégorie : {categorie}")

# Tests : 9.99 -> petite, 10 -> moyenne, 29.99 -> moyenne, 30 -> grosse, 60 -> exceptionnelle
# Si on inverse l'ordre (>= 10 d'abord), 75 € devient "moyenne" car Python s'arrête à la 1ère condition vraie.
#     
# --- Application 5.4 ---
montant_cmd = float(input("Montant commande : "))
ville = input("Ville : ").strip().lower().title()
# pour "clermont-ferrand " -> on nettoie, puis on compare en minuscule
ville_nettoyee = ville.lower().strip().replace(" ", "-")

if montant_cmd >= 60:
    livraison = 0
elif ville_nettoyee == "clermont-ferrand":
    livraison = 3
else:
    livraison = 6.50
print(f"Livraison : {livraison:.2f} €")
print(f"Total à payer : {montant_cmd + livraison:.2f} €")

# Tests : 75 € à Riom -> 0 € / 75 €, 40 € à Clermont-Ferrand -> 3 € / 43 €, 40 € à Issoire -> 6.50 € / 46.50 €

# --- Application 5.5 ---
prix_saisi = "   "
if prix_saisi:
    print("Prix rempli (sans nettoyage)")
else:
    print("Prix vide (sans nettoyage)")

if prix_saisi.strip():
    print("Prix rempli (avec strip)")
else:
    print("Prix vide (avec strip)")

# "   " est considéré comme rempli par Python car ce n'est pas "" - 3 espaces = 3 caractères. Il faut .strip() pour le voir comme vide. Piège classique dans les fichiers.

# --- Activité fin guide 5.6 ---
vente = {"id": "V053", "magasin": "Clermont", "produit": "Carottes", "quantite": "5", "prix": "2,10"}

raison = ""

if not (vente["id"].startswith("V") and len(vente["id"]) == 4):
    raison = "identifiant invalide"
elif vente["magasin"].strip() not in ["Clermont", "Riom", "Issoire"]:
    raison = "magasin inconnu"
elif not vente["quantite"].strip():
    raison = "quantité vide"
elif int(vente["quantite"]) <= 0:
    raison = "quantité non positive"
elif not vente["prix"].strip():
    raison = "prix vide"
elif not (0.10 <= float(vente["prix"].replace(",", ".")) <= 100):
    raison = "prix hors intervalle [0.10 - 100]"

if raison == "":
    quantite = int(vente["quantite"])
    prix = float(vente["prix"].replace(",", "."))
    montant = quantite * prix
    print(f"Vente {vente['id']} valide : montant {montant:.2f} €")
else:
    print(f"Vente {vente['id']} rejetée : {raison}")


    
