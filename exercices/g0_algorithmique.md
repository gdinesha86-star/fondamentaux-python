# Application 0.1 - The Everyday Algorithm
## Algorithme : Préparer un thé

1. Prendre une boite de thé et vérifier qu'il reste un sachet
2. Sortir un sachet de thé de la boite
3. Prendre un contenant (une tasse)
4. Mettre le sachet de thé dans la tasse
5. Remplir une bouilloire d'eau froide
6. Faire bouillir l'eau
7. Verser l'eau chaude dans la tasse
8. Laisser infuser durant 3 à 5 minutes
9. Retirer le sachet de thé et ajouter 1 cuillère de sucre si besoin
10. Déguster !

## Thought-provoking questions

### 1. Exchange your algorithm with your neighbor
Oui, mon voisin peut le suivre sans deviner, car chaque étape est précise.
L'étape la plus ambiguë au départ était "Laisser infuser durant plusieurs minutes".
"Plusieurs" n'est pas précis. Je l'ai corrigée en "3 à 5 minutes".
Aussi "sucrer au besoin" était ambigu, je l'ai corrigée en "1 cuillère de sucre".

### 2. What happens if we reverse two steps?
Si on inverse "Verser l'eau" (7) et "Faire bouillir l'eau" (6) :
On verse de l'eau froide sur le sachet, puis on fait bouillir l'eau seule.
Résultat : le thé ne s'infuse pas, on a juste de l'eau froide avec un sachet dedans.
Conclusion : l'ordre des étapes est très important dans un algorithme.

### 3. Does your algorithm still work if there are no more tea bags?
Non, l'algorithme s'arrête à l'étape 1.
J'ajouterais une condition au début :
SI il n'y a plus de sachet, ALORS arrêter et acheter une nouvelle boite,
SINON continuer l'algorithme.


## 2. Entrées, traitement, sorties

| Entrées | Traitement | Sorties |
| --- | --- | --- |
| Prix hors taxe | Multiplication par la TVA | Prix avec TVA |
| Toutes les ventes de la semaine | Tri des produits suivant la quantité vendue | Produit le plus vendu |
| Liste des magasins, objectifs du mois, chiffres réels | Comparaison objectif du mois avec chiffre réel | Atteinte de l'objectif ou non |

**Question de réflexion : dans le besoin n°2, de quelle information avez-vous besoin pour chaque vente ?**
Pour chaque vente, j'ai besoin de la quantité de produit vendu, pas seulement du nombre de ventes.
Problème dans les données réelles : il peut y avoir plusieurs produits différents dans chaque commande, et beaucoup de données à traiter (par exemple 1 million de commandes par semaine).

## 3. Écrire vos premiers pseudo-codes

### 1 : Le prix TTC (TVA 5,5 %)
Entrée : prix_HT
Traitement : multiplier par 1,055 (5,5% TVA)
Sortie : prix_TTC

Exemple : 100€ HT -> 100 x 1,055 = 105,50€ TTC

### 2. Le nombre de grandes ventes
DÉBUT
  compteur <- 0
  POUR CHAQUE montant DANS liste FAIRE
    SI montant > 20 ALORS
      compteur <- compteur + 1
    FIN SI
  FIN POUR
  AFFICHER compteur
FIN

### 3. La vente la plus élevée
DÉBUT
  maximum <- liste[0]
  POUR CHAQUE montant DANS liste FAIRE
    SI montant > maximum ALORS
      maximum <- montant
    FIN SI
  FIN POUR
  AFFICHER maximum
FIN

## Traces - Je vérifie à la main

### Trace 1 : TTC avec prix_HT = 100
| Étape | prix_HT | prix_TTC |
| --- | --- | --- |
| DÉBUT | ? | ? |
| LIRE | 100 | ? |
| Calcul | 100 | 105,50 |
| AFFICHER | 100 | 105,50 |

Résultat : 105,50€ TTC

### Trace 2 : Grandes ventes avec liste = [10, 25, 30]
| montant | montant > 20 ? | compteur |
| --- | --- | --- |
| Début | - | 0 |
| 10 | NON | 0 |
| 25 | OUI | 1 |
| 30 | OUI | 2 |

Résultat : 2 grandes ventes

### Trace 3 : Maximum avec liste = [10, 25, 30]
| montant | montant > maximum ? | maximum |
| --- | --- | --- |
| Début | - | 10 (premier élément) |
| 10 | NON (10 > 10 = NON) | 10 |
| 25 | OUI | 25 |
| 30 | OUI | 30 |

Résultat : maximum = 30

## 4. Dessiner un logigramme

À faire : logigramme livraison
![Logigramme livraison](logigramme.png)
```
DÉBUT
    LIRE montant_commande
    AFFICHER "Saisir lieu de livraison"
    LIRE lieu_livraison
    SI montant_commande >= 60 ALORS
        livraison ← 0
    SINON SI lieu_livraison = "Clermont-Ferrand" ALORS
        livraison ← 3
    SINON
        livraison ← 6,50
    FIN SI
    AFFICHER montant_commande + livraison
FIN

```mermaid
flowchart TD
    A[Calcul des frais de livraison] --> B{Montant de la commande >= 60 € ?}
    B -- Oui --> C[Livraison gratuite : 0 €]
    B -- Non --> D{Habite à Clermont-Ferrand ?}
    D -- Oui --> E[Livraison : 3 €]
    D -- Non --> F[Livraison : 6,50 €]

```

 ## 5. Vérifier un algorithme avec un tableau de suivi
## Exercice - L'algorithme mystère

### Algorithme
quantites <- [5, 0, 12, 3, 0, 7]
compteur <- 0
somme <- 0

### Table de suivi

| Tour | q | compteur | somme |
| --- | --- | --- | --- |
| Init | - | 0 | 0 |
| 1 | 5 | 1 | 5 |
| 2 | 0 | 1 | 5 |
| 3 | 12 | 2 | 17 |
| 4 | 3 | 3 | 20 |
| 5 | 0 | 3 | 20 |
| 6 | 7 | 4 | 27 |

**Valeur affichée :** 27 / 4 = 6.75

**Ce que ça calcule :** La moyenne des quantités en ignorant les zéros.

**Pourquoi SI q > 0 est important :** Un 0 veut dire "pas de vente / donnée manquante". Si on l'inclut, la moyenne est fausse : 27 / 6 = 4.5 au lieu de 6.75.

**Si toutes les quantités = 0 :** compteur reste à 0, donc 0 / 0 = erreur division par zéro, le programme plante.