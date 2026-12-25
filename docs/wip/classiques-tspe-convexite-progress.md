---
title: Chantier classiques-tspe-convexite — grands classiques de « Convexité » (Tle spé)
date: 2026-12-25
status: rédigé, à écrire en prod
---

# Chantier classiques-tspe-convexite — grands classiques de « Convexité » (Tle spé)

## Reprendre ici

- **État** : les deux fiches sont rédigées et relues (énoncés, corrigés, deux langues), simulation et essai local réussis.
- **Prochaine action** : après le merge et l'écriture en prod, contrôle en base et PDF
  (`scripts/fiches/regen-depuis-base.ts`), « fait » dans `classiques-lots.md`, journal archivé.
- **En attente de David** : après le merge, depuis le dépôt principal à jour,
  `! pnpm classiques:creer data/fiches/classiques-tspe-convexite --publier`.
- **Pièges** : `\varepsilon` et `\varphi` font échouer le PDF ; pas de logarithme (chapitre suivant).
- **Worktree** : `../ubumaths-wt-classiques-tspe-convexite`, branche `feat/classiques-tspe-convexite`.

## Décisions

- Contenu : [liste de Tle spé](classiques-liste-tspe.md), en entier, sans ajout : trois classiques, deux sujets « Vers le
  supérieur ». Sources et plan : `data/fiches/classiques-tspe-convexite/`.
- Une seule notion pour les deux fiches : « Convexité ».

## Relevé en base (prod, 2026-12-25)

- Aucun des cinq titres n'existe ; rien à marquer « grand classique » dans ce chapitre.
- « La méthode de Newton » (1re spé) montre la méthode ; P02 en démontre la vitesse, sans la refaire.

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction « Grands classiques » (3 exercices, 3 variantes autonomes), pages relues
- [x] Rédaction « Pour aller plus loin » (2 exercices, 1 variante autonome), pages relues
- [x] Simulation, essai local
- [ ] PR mergée
- [ ] `--publier` par David, contrôle en base et PDF
