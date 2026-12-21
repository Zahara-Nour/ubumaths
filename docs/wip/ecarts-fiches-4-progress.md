---
title: Lot d'écarts fiches-4 (V339, V343)
date: 2026-12-21
status: en cours
---

# Lot d'écarts `fiches-4`

## Reprendre ici

- **État** : V339 et V343 corrigés sur la branche, revus (code-reviewer, security-auditor sans finding bloquant), vus à l'écran ; PR ouverte, CI en cours.
- **Prochaine action** : merger la PR une fois la CI verte, puis clore le lot (registre barré, « fait » dans `ecarts-lots.md`, journal archivé).
- **En attente de David** : rien.
- **Pièges** : `measure` de Typst borne la largeur à la place offerte, d'où le test V339 sur la hauteur ; la base locale a été remise comme avant (`shuffle_exercises` faux sur « Second degré · Applications »).
- **Worktree** : `../ubumaths-wt-ecarts-fiches-4`, branche `fix/ecarts-fiches-4`.

## Écarts

- V339 · fiches (PDF) · bloc collection qui déborde de sa colonne dans une fiche à deux colonnes (`collection-typst.ts`, largeurs fixes en cm).
- V343 · fiches (lot) · ZIP des corrigés de l'onglet Lot sans l'ordre mélangé de chaque élève (`generateBatchPdfs`).

## Journal

### 2026-12-21

- Lot ouvert.
- Phase 0 validée par David : collection trop large réduite en entier dans sa colonne (bloc à construire compris) ; « Copies par élève » en quatre formes (Énoncés par défaut, Réponses, Corrigé, Fiche + corrigé).
- V339 : vérifié au PDF (`pdftoppm`) : trois blocs débordaient d'une colonne ; corrigé par `fitToColumn` (`layout` + `scale(reflow: true)`). Test compilé `collection-typst-colonne.test.ts`.
- V343 : l'onglet Lot (hors affectation) donne à tous la même copie, cohérente avec son corrigé général : le manque était sur « Copies par élève ». Paramètre `corrections=toutes` de l'aperçu (route réservée à l'auteur et à l'admin, rien de neuf lu), option `form`, nom de l'élève sur ses réponses et son corrigé (`namedCorrections`).
- Revue : course entre deux formes corrigée (`buildToken`), colonne de largeur nulle, test du 403 ajouté.
- Vu à l'écran (base locale, affectation mise en mélange le temps du test) : Réponses d'Élève 01 et d'Élève 04, chacune à son nom et dans son ordre.
