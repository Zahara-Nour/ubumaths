---
title: Chantier classiques-tcomp-primitives — grands classiques de « Primitives et équations différentielles » (Terminale complémentaires)
date: 2026-12-26
status: en cours
---

# Chantier classiques-tcomp-primitives — grands classiques de « Primitives et équations différentielles » (Terminale complémentaires)

## Reprendre ici

- **État** : fiche rédigée et relue page par page (français et anglais), simulation sur la prod et essai local réussis.
  Pas encore écrite en prod.
- **Prochaine action** : après la commande de David, contrôler en base et régénérer les PDF
  (`scripts/fiches/regen-depuis-base.ts`), puis clore le lot dans [classiques-lots.md](classiques-lots.md).
- **En attente de David** : après le merge, depuis le dépôt principal à jour,
  `! pnpm classiques:creer data/fiches/classiques-tcomp-primitives --publier`.
- **Pièges** : ni intégrale ni aire (chapitre suivant), ni y′ = ay + f ; `fiche:verifier` depuis le worktree :
  `PYTHON_FICHES=<dépôt principal>/scripts/fiches/.venv/bin/python` ; ne jamais `git add -f` un dossier entier (PDF et PNG).
- **Worktree** : `../ubumaths-wt-classiques-tcomp-primitives`, branche `feat/classiques-tcomp-primitives`.

## Décisions

- Contenu : [liste de la Terminale complémentaires](classiques-liste-tcomp.md), en entier, sans ajout : deux classiques, une seule
  fiche (pas de sujet « Pour aller plus loin »), « Charge d'un condensateur » `02952476` à marquer.

## Relevé en base (prod, 2026-12-26)

- Aucun des deux sujets n'existe. Voisins, à ne pas refaire : « La chute des corps » `c579ee0f` (2de), « Galilée et la bille » `a6731eae`
  (1re), « La goutte de pluie et sa vitesse limite » `8d85ef85` (Tle spé).

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction (2 exercices, 2 variantes autonomes), pages relues
- [x] Simulation, essai local
- [ ] PR mergée
- [ ] `--publier` par David, contrôle en base et PDF

## À regarder à la relecture (David)

- « Galilée » guidé est le plus long (5 situations, 21 sous-questions, sans doute plus de 45 minutes). À couper d'abord : questions 4) c) et 4) d), ou 5) c).
- « Galilée » autonome : les questions 4 et 5 posent beaucoup de demandes dans un seul paragraphe.
- « La lumière sous l'eau » : coefficients simplifiés (dit dans l'énoncé) ; la règle k = 1.7/s du disque de Secchi est approchée. La
  méthode d'Euler n'est que dans la version guidée.
