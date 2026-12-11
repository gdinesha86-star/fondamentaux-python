# Guide 2 : chaines de caracteres

# --- Application 2.1 ---
produit = "Fromage de chèvre"
print(produit[0])
print(produit[-1])
print(produit[8])

# Le caractere a l'index 8 est "e" : F(0) r(1) o(2) m(3) a(4) g(5) e(6) espace(7) d(8)... 
# Attends, recompte : l'espace compte comme un caractere !
# d de "de" est a l'index 8.

# --- Application 2.2 ---
code = "CLE-2026-02-04-V021"
print(code[0:3])
print(code[4:14])
print(code[-4:])
print(code[9:11])

# fin - debut = nombre de caracteres extraits. Ex: [4:14] donne 10 caracteres.
# Si un magasin avait 4 lettres, le slicing par position casserait tout : la date ne serait plus au meme endroit.

# --- Application 2.3 ---
libelle = "Jus de pomme bio 1L"
print(len(libelle))
print("bio" in libelle)
print("Bio" in libelle)
print(libelle.endswith("1L"))
print(libelle.startswith("Jus"))

# "Bio" est False car Python est sensible aux majuscules.
# La methode pour le debut est startswith().

# --- Application 2.4 ---
m1 = "ISSOIRE"
m2 = " issoire"
m3 = "Issoire  "
print(m1 == m2)

m1 = m1.strip().capitalize()
m2 = m2.strip().capitalize()
m3 = m3.strip().capitalize()
print(m1 == m2 == m3)
print(f"[{m1}] [{m2}] [{m3}]")
print(" issoire".capitalize().strip())

# Si on fait capitalize() d'abord, on obtient " issoire" car le 1er caractere est un espace, pas une lettre.
# Il faut donc strip() d'abord, puis capitalize().
# On utilise capitalize() et pas title() pour "lentilles vertes" car title() donnerait "Lentilles Vertes" avec 2 majuscules.

# --- Application 2.5 ---
prix_brut = "9,90"
# float(prix_brut)  # plante : ValueError, Python veut un point, pas une virgule
prix = float(prix_brut.replace(",", "."))
print(prix * 3)

# Les virgules viennent d'Excel en francais, qui affiche les decimales avec une virgule.

# --- Application 2.6 ---
date_vente = "2026-02-04"
morceaux = date_vente.split("-")
print(morceaux)
print(f"{morceaux[2]}/{morceaux[1]}/{morceaux[0]}")

# split() est plus robuste que le slicing : si l'annee passe a 2 chiffres ou le mois a 1 chiffre, les positions changent mais le separateur "-" reste.

# --- Activite de fin de guide ---
ligne = "V047;  riom ;  JUS DE POMME ;8;3,50"
morceaux = ligne.split(";")

id_vente = morceaux[0].strip()
magasin = morceaux[1].strip().capitalize()
produit = morceaux[2].strip().capitalize()
quantite = int(morceaux[3].strip())
prix_unitaire = float(morceaux[4].strip().replace(",", "."))

montant = quantite * prix_unitaire

print(f"Vente {id_vente} | {magasin} | {produit} | {quantite} x {prix_unitaire:.2f} € = {montant:.2f} €")
print(f"Identifiant valide : {id_vente.startswith('V')}")

# 5 transformations : split, strip, capitalize, int, replace + float.
# Pour 10 000 lignes, il faudrait une boucle pour repeter le meme traitement.
