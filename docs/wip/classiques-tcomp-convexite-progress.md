---
title: Chantier classiques-tcomp-convexite — grands classiques de « Convexité » (Terminale complémentaires)
date: 2026-12-25
status: en cours
---

# Chantier classiques-tcomp-convexite — grands classiques de « Convexité » (Terminale complémentaires)

## Reprendre ici

- **État** : fiche rédigée et relue (2 exercices, guidés et autonomes, FR et EN), simulation et essai local réussis ; PR ouverte.
- **Prochaine action** : merger la PR une fois la CI verte, puis demander `--publier` à David ; après l'écriture, contrôle en base et PDF.
- **En attente de David** : après le merge, `! pnpm classiques:creer data/fiches/classiques-tcomp-convexite --publier`.
- **Pièges** : pas de logarithme (chapitre suivant), pas d'indice de Gini ni d'aire (chapitre d'intégration).
- **Worktree** : `ubumaths-wt-classiques-tcomp-convexite`, branche `feat/classiques-tcomp-convexite`.

## Décisions

- Contenu : [liste de la Terminale complémentaires](classiques-liste-tcomp.md), en entier, sans ajout : deux classiques, une seule fiche
  (pas de sujet « Pour aller plus loin »). Sources et plan : `data/fiches/classiques-tcomp-convexite/`.
- Lorenz : données réelles, Insee, [niveau de vie moyen par décile](https://www.insee.fr/fr/statistiques/2417897), année 2024. Contrôle de la
  méthode : pour 2023, les parts recalculées (8.5 % et 38.5 %) sont celles de l'Insee Première n° 2063.
- Assurance : satisfaction √x et non le logarithme de Bernoulli, pas encore vu à ce moment de l'année.

## Relevé en base (prod, 2026-12-25)

- Aucun exercice sur la courbe de Lorenz ni sur l'utilité ; rien à marquer. « Contrat d'assurance » (1re spé) ne traite que l'espérance.

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction (2 exercices, 2 variantes autonomes), pages relues
- [x] Simulation, essai local
- [ ] PR mergée
- [ ] `--publier` par David, contrôle en base et PDF
