# Guide 1 - Variables, types et opérateurs

## --- Application 1.1 ---
produit = "Miel de montagne"
quantite = 3
prix_unitaire = 9.90
print(produit)
print(quantite)
print(prix_unitaire)

stock = 5
stock = stock + 12
print(stock)
### Pourquoi 9.90 s'affiche 9.9 ? Python enlève le 0 inutile, la valeur n'a pas changé, c'est juste l'affichage.
### Dans stock = stock + 12, Python calcule d'abord la droite (5 + 12 = 17) puis range le résultat à gauche dans stock.

## --- Application 1.2 ---
ville = "Issoire"
nb_clients = 54
panier_moyen = 17.28
objectif_atteint = False
code_postal = "63500"
print(type(ville))
print(type(nb_clients))
print(type(panier_moyen))
print(type(objectif_atteint))
print(type(code_postal))

### Code postal en str car 01000 en int deviendrait 1000, on perd le 0 du début.
### Téléphone en str aussi (on ne calcule pas avec), âge en int, note sur 20 en float.

## --- Application 1.3 ---
## 1. Vente de 4 fromages de chèvre à 5.80 €
print(4 * 5.80)

## 2. Prix TTC, 12 € HT, TVA 5.5%
print(12 * 1.055)

## 3. Cartons pour 50 bouteilles, 6 par carton
print(50 // 6)
print(50 % 6)

## 4. Moyenne des 3 magasins
print(round((377.50 + 279.10 + 276.50) / 3,2))

### % sert à savoir ce qu'il reste, et à tester si un nombre est pair : nombre % 2 == 0
### Sans parenthèses, Python fait d'abord les divisions, donc le résultat serait faux.

## --- Application 1.4 ---
ca_riom = 279.10
objectif_riom = 300
print(ca_riom >= objectif_riom)
print(ca_riom != 0)
print(12 % 6 == 0)

## --- Application 1.5 ---
quantite = 8
prix_unitaire = 5.80
categorie = "Crèmerie"
print((quantite * prix_unitaire > 40) and (categorie == "Crèmerie"))
print((quantite <= 0) or (quantite > 100))
print(categorie != "Boisson")

### On utilise or car une quantité ne peut pas être à la fois <= 0 ET > 100.

## --- Exercice rapide ---
print(8 % 2 == 0)
print(45 % 7)
print(3 ** 5)
print(12 + 15 + 7 > 30)
print(25 / 5 >= 6)
print(4 * 5 == 20)
print(6 + 9 < 20 - 10)
print(10 > 5 and 2 < 3)
print(2 * 3 > 5 or 20 / 4 < 6)
print(4 ** 2 != 2 * 8)

## --- Application 1.6 ---
magasin = "Issoire"
ca = 276.5
nb_ventes = 16
print(f"Magasin : {magasin}")
print(f"Chiffre d'affaires : {ca:.2f} €")
print(f"Montant moyen par vente : {ca / nb_ventes:.2f} €")

### On affiche 276.50 € et pas 276.5 € car un rapport pour un manager doit être propre et lisible, avec toujours 2 décimales pour les euros.

## --- Application 1.7 ---
prix_ht = float(input("Prix HT : "))
print(f"Prix TTC : {prix_ht * 1.055:.2f} €")

quantite_str = input("Quantité : ")
print(quantite_str * 2)
print(int(quantite_str) * 2)

### Avant correction, "4" * 2 donne "44" car input() retourne toujours du texte.
### int("3.5") plante, il faut float("3.5") puis int() pour avoir 3.
### input() retourne toujours du texte car l'utilisateur tape des caractères au clavier.

## --- Activité de fin de guide ---
produit = input("Produit : ")
quantite = int(input("Quantité : "))
prix_unitaire = float(input("Prix unitaire : "))

montant = quantite * prix_unitaire
remise = montant >= 50
montant_final = montant - montant * 0.1 * remise
ca_journee = float(input("CA déjà réalisé aujourd'hui : "))
ca_journee = ca_journee + montant_final

print("====================")
print(f"Produit : {produit}")
print(f"Quantité : {quantite}")
print(f"Prix unitaire : {prix_unitaire:.2f} €")
print(f"Montant : {montant:.2f} €")
print(f"Remise appliquée : {remise}")
print(f"À payer : {montant_final:.2f} €")
print(f"CA de la journée : {ca_journee:.2f} €")
print("====================")