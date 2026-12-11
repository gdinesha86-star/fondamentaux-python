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