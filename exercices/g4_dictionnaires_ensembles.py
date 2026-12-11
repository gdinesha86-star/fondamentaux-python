# Guide 4 : dictionnaires et ensembles

# Guide 4 : dictionnaires et ensembles

# --- Application 4.1 ---
prix = {"Pommes": 3.20, "Carottes": 2.10, "Lentilles vertes": 4.20, "Miel de montagne": 9.90}
print(prix)
print(len(prix))

# Avec deux listes, il faut garder les deux dans le meme ordre. Avec un dictionnaire, on accede directement par le nom : prix["Pommes"].

# --- Application 4.2 ---
print(prix["Miel de montagne"])
# print(prix["Kiwi"])  # KeyError: 'Kiwi' car la cle n'existe pas
print(prix.get("Kiwi", "prix inconnu"))
print(4 * prix["Pommes"])

# get() avec une valeur par defaut evite que le script plante sur des milliers de ventes. On prefere l'erreur quand une cle absente est anormale et doit nous alerter.

# --- Application 4.3 ---
stock = {"Pommes": 40, "Carottes": 25, "Miel de montagne": 12}
stock["Jus de pomme"] = 30
stock["Pommes"] = stock["Pommes"] - 6
restait_miel = stock.pop("Miel de montagne")
print(restait_miel)
print(stock)

# Si on ecrit stock["Jus de pomme"] = 30 deux fois, il n'y a toujours qu'un seul "Jus de pomme" : la deuxieme ecriture ecrase la premiere, car les cles sont uniques.

# --- Application 4.4 ---
ca_categories = {"Crèmerie": 338.60, "Épicerie": 307.20, "Boissons": 152.70, "Fruits et légumes": 134.60}
print(list(ca_categories.keys()))
print(list(ca_categories.values()))
total = sum(ca_categories.values())
print(f"Total : {total:.2f} €")
print(max(ca_categories, key=ca_categories.get))
print(min(ca_categories, key=ca_categories.get))
print(f"{ca_categories['Crèmerie'] / total:.1%}")

# keys() = noms, values() = montants, items() = les deux ensemble.

# --- Application 4.5 ---
ventes = [
    {"id": "V001", "magasin": "Clermont", "produit": "Carottes", "quantite": 1, "prix": 2.10},
    {"id": "V005", "magasin": "Riom", "produit": "Yaourt nature", "quantite": 5, "prix": 1.50},
    {"id": "V009", "magasin": "Issoire", "produit": "Fromage de chèvre", "quantite": 4, "prix": 5.80},
]
ventes.append({"id": "V013", "magasin": "Clermont", "produit": "Miel de montagne", "quantite": 7, "prix": 9.90})
print(ventes[-1]["produit"])
ventes[0]["montant"] = ventes[0]["quantite"] * ventes[0]["prix"]
print(ventes[0])

# Pour toutes les ventes, il faudrait repeter la meme ligne pour chaque vente. Il nous manque une boucle, c'est le guide 6.

# --- Application 4.6 ---
clients = ["C12", "C07", "C12", "C33", "C07", "C12", "C41", "C33", "C05"]
print(len(clients))
clients_uniques = set(clients)
print(len(clients_uniques))
clients_uniques.add("C50")
clients_uniques.add("C12")
print(len(clients_uniques))
clients_uniques.discard("C99")
print(len(clients_uniques))
# clients_uniques.remove("C99")  # KeyError : C99 n'est pas dans l'ensemble, contrairement a discard() qui ne fait rien.

# "Nombre de lignes" = passages en caisse, "nombre distinct" = clients differents. Confondre les deux, c'est croire qu'on a 100 clients alors qu'on a 100 passages de 20 memes clients, et surestimer la clientele.

# --- Application 4.7 ---
clients_janvier = {"C05", "C07", "C12", "C33", "C41"}
clients_fevrier = {"C07", "C12", "C50", "C61"}
fideles = clients_janvier & clients_fevrier
perdus = clients_janvier - clients_fevrier
nouveaux = clients_fevrier - clients_janvier
print(sorted(fideles))
print(sorted(perdus))
print(sorted(nouveaux))
print(len(clients_janvier | clients_fevrier))
print(f"{len(fideles) / len(clients_janvier):.1%}")

# Non, janvier - fevrier != fevrier - janvier : la difference depend du sens, c'est "dans le premier mais pas dans le second".

# --- Activité de fin : dashboard Riom ---
stock_riom = {"Pommes": 30, "Yaourt nature": 48, "Jus de pomme": 24, "Eau gazeuse": 60}
prix = {"Pommes": 3.20, "Yaourt nature": 1.50, "Jus de pomme": 3.50, "Eau gazeuse": 0.90, "Miel de montagne": 9.90}
produits_vendus_riom = ["Yaourt nature", "Jus de pomme", "Pommes", "Eau gazeuse", "Yaourt nature",
                        "Pommes", "Jus de pomme", "Yaourt nature", "Eau gazeuse", "Pommes"]
stock_riom["Miel de montagne"] = 10
stock_riom["Yaourt nature"] = stock_riom["Yaourt nature"] - 5
stock_riom["Jus de pomme"] = stock_riom["Jus de pomme"] - 8
print(f"Valeur stock Pommes : {stock_riom['Pommes'] * prix['Pommes']:.2f} €")
print(f"Valeur stock Miel : {stock_riom['Miel de montagne'] * prix['Miel de montagne']:.2f} €")
print(len(produits_vendus_riom))
print(len(set(produits_vendus_riom)))
print(sorted(set(prix.keys()) - set(produits_vendus_riom)))
print(sorted(set(stock_riom.keys()) & set(produits_vendus_riom)))
print(stock_riom)
print(max(stock_riom, key=stock_riom.get))

# Pour 200 produits, il faudrait 200 lignes presque identiques. Dictionnaire pour stock/prix par nom, liste pour les ventes, ensemble pour les distincts / comparaisons.

