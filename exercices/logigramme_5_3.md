```mermaid
flowchart TD
    A[Début] --> B{ca >= objectif ?}
    B -- Oui --> C[statut = atteint]
    B -- Non --> D{ca >= 0.9 * objectif ?}
    D -- Oui --> E[statut = presque atteint]
    D -- Non --> F{ca >= 0.5 * objectif ?}
    F -- Oui --> G[statut = en retard]
    F -- Non --> H[statut = alerte]
    C --> I[Fin]
    E --> I
    G --> I
    H --> I
```