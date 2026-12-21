---
title: Lot d'écarts fiches-4 (V339, V343)
date: 2026-12-21
status: en cours
---

# Lot d'écarts `fiches-4`

## Reprendre ici

- **État** : lot pris le 2026-12-21 (par `pnpm ecarts lancer`) ; vérification des deux écarts en cours.
- **Prochaine action** : reproduire V339 (collection qui déborde d'une colonne) et V343 (ZIP des corrigés sans l'ordre mélangé), puis phase 0 de chacun.
- **En attente de David** : rien pour l'instant.
- **Pièges** : PDF à regarder avec `pdftoppm` ; bug visible = phase 0 avant tout code.
- **Worktree** : `../ubumaths-wt-ecarts-fiches-4`, branche `fix/ecarts-fiches-4`.

## Écarts

- V339 · fiches (PDF) · bloc collection qui déborde de sa colonne dans une fiche à deux colonnes (`collection-typst.ts`, largeurs fixes en cm).
- V343 · fiches (lot) · ZIP des corrigés de l'onglet Lot sans l'ordre mélangé de chaque élève (`generateBatchPdfs`).

## Journal

### 2026-12-21

- Lot ouvert.
