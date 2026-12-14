# --- Application 8.1 ---
# 1. print(chiffre_affaires) -> NameError: name 'chiffre_affaires' is not defined
# Cause : code (variable jamais créée / faute de frappe)

# 2. int("deux") -> ValueError: invalid literal for int() with base 10: 'deux'
# Cause : données (texte au lieu d'un nombre)

# 3. "Total : " + 12 -> TypeError: can only concatenate str (not "int") to str
# Cause : code (on mélange str et int)

# 4. ["Riom", "Issoire"][5] -> IndexError: list index out of range
# Cause : code/données (position qui n'existe pas)

# 5. {"Riom": 279.1}["Clermont"] -> KeyError: 'Clermont'
# Cause : données (clé absente) / code (mauvais nom de colonne)

# 6. open("donnees/inexistant.csv") -> FileNotFoundError: [Errno 2] No such file or directory
# Cause : données/environnement (mauvais chemin, mauvais dossier)
# --- Application 8.2 ---
while True:
    saisie = input("Entrez un prix : ").strip().replace(",", ".")
    try:
        prix = float(saisie)
    except ValueError:
        print("Ce n'est pas un prix valide, recommencez")
        continue
    break
print(f"Prix validé : {prix:.2f} €")

# Réflexion : try/except accepte "5.80", "5,80", "5", "5.5"...
# isdigit() (guide 6.7) refusait tout ça sauf les entiers.
# try/except est plus souple et plus lisible pour les nombres décimaux.
# --- Activité finale ---
def valider_quantite(texte):
    """Convertit une quantité en entier positif, ou lève une ValueError."""
    if texte.strip() == "":
        raise ValueError("quantité manquante")
    try:
        quantite = int(texte)
    except ValueError:
        raise ValueError("quantité non numérique")
    if quantite <= 0:
        raise ValueError("quantité négative ou nulle")
    return quantite

def valider_prix(texte):
    """Convertit un prix en float positif, ou lève une ValueError."""
    if texte.strip() == "":
        raise ValueError("prix manquant")
    try:
        prix = float(texte.replace(",", "."))
    except ValueError:
        raise ValueError("prix non numérique")
    if prix <= 0:
        raise ValueError("prix négatif ou nul")
    return prix

def nettoyer_ligne(ligne):
    """Renvoie un dictionnaire propre avec id, quantite, prix, montant."""
    quantite = valider_quantite(ligne["quantite"])
    prix = valider_prix(ligne["prix"])
    return {"id": ligne["id"], "quantite": quantite, "prix": prix, "montant": round(quantite * prix, 2)}

lignes = [
    {"id": "V010", "quantite": "5", "prix": "0.90"},
    {"id": "V012", "quantite": "", "prix": "3.50"},
    {"id": "V027", "quantite": "deux", "prix": "1.50"},
    {"id": "V036", "quantite": "6", "prix": "5,80"},
    {"id": "V040", "quantite": "3", "prix": ""},
    {"id": "V053", "quantite": "-5", "prix": "2.10"},
    {"id": "V058", "quantite": "5", "prix": "5.80"},
]

ventes_valides = []
rejets = []
for ligne in lignes:
    try:
        ventes_valides.append(nettoyer_ligne(ligne))
    except ValueError as erreur:
        rejets.append((ligne["id"], str(erreur)))

ca_valide = sum(v["montant"] for v in ventes_valides)
print(f"Lignes valides : {len(ventes_valides)} sur {len(lignes)}")
print(f"CA des lignes valides : {ca_valide:.2f} €")
print("Rejets :")
for id_ligne, raison in rejets:
    print(f"- {id_ligne} : {raison}")

# Réflexion : V036 "5,80" corrigée (règle claire : virgule -> point),
# pas rejetée. Corriger = appliquer une règle décidée par le métier.
# Rejeter = on ne sait pas corriger sans deviner.
# Compter les rejets = traçabilité, on ne perd pas de données en silence.