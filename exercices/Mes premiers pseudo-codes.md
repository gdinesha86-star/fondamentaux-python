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