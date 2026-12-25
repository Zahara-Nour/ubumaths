---
title: Chantier classiques-tcomp-convexite — grands classiques de « Convexité » (Terminale complémentaires)
date: 2026-12-25
status: en cours
---

# Chantier classiques-tcomp-convexite — grands classiques de « Convexité » (Terminale complémentaires)

## Reprendre ici

- **État** : #4647 mergée le 2026-12-25 ; fiche pas encore écrite en prod.
- **Prochaine action** : après `--publier`, contrôle en base (2 exercices, 1 section, brouillon), PDF par
  `scripts/fiches/regen-depuis-base.ts`, `fait (#4647, …)` et id de la fiche dans `classiques-lots.md`, ligne dans
  `docs/pratiques/fiches-exercices.md`, journal archivé.
- **En attente de David** : `! pnpm classiques:creer data/fiches/classiques-tcomp-convexite --publier`, depuis le dépôt principal.
- **Pièges** : pas de logarithme (chapitre suivant), pas d'indice de Gini ni d'aire (chapitre d'intégration).
- **Worktree** : retiré ; la suite se fait depuis le dépôt principal.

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
- [x] PR mergée (#4647)
- [ ] `--publier` par David, contrôle en base et PDF
