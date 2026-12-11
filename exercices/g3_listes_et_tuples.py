# Guide 3 : listes et tuples

# --- Application 3.1 ---
produits = ["Pommes", "Carottes", "Miel de montagne", "Jus de pomme"]
quantites = [6, 2, 3, 8]
print(produits)
print(quantites)
print(len(produits))
print(len(quantites))

# Si on retire un element d'une seule liste, les deux listes ne sont plus alignees : le produit n correspond plus a la quantite n.

# --- Application 3.2 ---
jours = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi"]
ca_journalier = [62.5, 48.0, 71.2, 55.9, 80.3, 59.6]
print(ca_journalier[2])
print(ca_journalier[-3:])
print(f"{jours[-1].capitalize()} : {ca_journalier[-1]} €")

# jours[2] et ca_journalier[2] concernent le meme jour car les deux listes ont ete construites dans le meme ordre.

# --- Application 3.3 ---
rayon = ["Pommes", "Carottes", "Lentilles vertes"]
rayon.append("Miel de montagne")
print(rayon)
rayon.insert(1, "Fromage de chèvre")
print(rayon)
rayon[rayon.index("Carottes")] = "Carottes bio"
print(rayon)
rayon.remove("Lentilles vertes")
print(rayon)
retire = rayon.pop()
print(rayon)
print(f"Retiré : {retire}")

# rayon.remove("Kiwi") planterait : ValueError, il faut verifier avec "Kiwi" in rayon d'abord.
# --- Application 3.4 ---
montants = [19.2, 4.2, 59.4, 33.6, 23.2, 7.5]
print(sorted(montants))
print(montants)
montants.sort(reverse=True)
print(montants[:3])
print(23.2 in montants)
print(montants.index(23.2))

# sort() modifie la liste et retourne None. Donc ventes = ventes.sort() met None dans ventes, la liste est perdue.
# --- Application 3.5 ---
quantites = [4, 2, 5, 2, 6, 2, 8, 1]
print(len(quantites))
print(sum(quantites))
print(f"{sum(quantites) / len(quantites):.2f}")
print(min(quantites))
print(max(quantites))
print(quantites.count(2))
triees = sorted(quantites)
print((triees[3] + triees[4]) / 2)

# Moyenne = 3.75, mediane = 3.0. Si on ajoute 60, la moyenne explose mais la mediane bouge a peine. Pour un manager, la mediane decrit mieux une vente typique.
# --- Application 3.6 ---
produit = ("Pommes", 2.5, "France")
print(produit[1])
nom, prix, origine = produit
print(nom)
print(prix)
print(origine)

# On ne peut pas modifier un tuple, il est immuable. On le choisit pour des donnees qui ne doivent pas bouger : une position GPS, une date de creation, un identifiant.
# --- Application 3.7 ---
jours = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]
ca_journalier = [62.5, 48.0, 71.2, 55.9, 80.3, 59.6, 42.1]
print(ca_journalier[:5])
print(ca_journalier[-2:])
print(jours[::2])
print(sum(ca_journalier[:5]) / 5)

# Un pas negatif inverse l'ordre, il ne donne pas la fin de la liste. Pour la fin, on utilise un indice negatif de depart : ca_journalier[-3:].
# --- Application 3.8 ---
produits = ["Pommes", "Carottes", "Miel de montagne", "Jus de pomme"]
ventes = [62.5, 48.0, 71.2, 55.9]
noms = produits[:]
noms.append("Carottes")
noms.sort()
print(noms)
print("Miel de montagne" in produits)
print(produits.index("Miel de montagne"))
ventes_totales = sum(ventes)
print(ventes_totales)
print(f"{max(ventes) - min(ventes):.1f}")

# Un tableau a deux colonnes avec produits et ventes dans le meme ordre est mieux que deux listes separees : les lignes restent liees, on ne peut pas oublier de mettre a jour l'une des deux.
# --- Application 3.9 ---
ventes_produits = ["Pommes", "Miel", "Pommes", "Carottes", "Miel", "Pommes", "Fromage"]
print(ventes_produits.count("Pommes"))
print(ventes_produits.count("Miel"))
print(len(set(ventes_produits)))

# set() supprime les doublons. C'est pratique pour compter les produits differents, mais on perd l'ordre et on ne peut plus compter combien de fois chaque produit a ete vendu.
# --- Application 3.10 ---
prix = [1.5, 2.5, 3.5]
prix.append(4.5)
prix.pop(1)
print(prix)
print(max(prix) - min(prix))
prix.sort()
print(prix)

# Le plus petit prix devient l'indice 0 apres le tri, donc son indice d'origine est perdu. Si on a besoin de le retrouver, il faut le chercher avant de trier.
