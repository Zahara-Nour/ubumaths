---
title: Outil 128 — un solide dans une boule
date: 2026-12-26
status: en cours
---

# Chantier outil-128 — cylindre, cône ou cube inscrit dans une boule (` ```solide `)

## Reprendre ici

_Mis à jour le 2026-12-26, code et tests écrits, rendu vu à l'écran (clair, sombre) et au PDF._

- **État** : phase 0 validée par David le 2026-12-26 (ci-dessous). Code, tests, revue faits ; PR ouverte.
- **Prochaine action** : merger la PR (CI verte), clore le lot 128, puis demander à David la mise en prod.
- **En attente de David** : rien.
- **Pièges** : l'exercice « Le plus grand cylindre dans une sphère » (chantier `aller-plus-loin`) ne se corrige en base
  qu'**après** la mise en prod de l'outil.
- **Worktree** : `../ubumaths-wt-outil-128`, branche `feat/outil-128`.

## Phase 0 (validée le 2026-12-26)

- `dedans: cylindre h`, `dedans: cone h` ou `dedans: cube`, avec `forme: boule R` seulement ; le reste est calculé pour que le
  solide touche la sphère.
- `sommets:` cylindre `O H A` (centre de la boule, centre de la base du haut, point de son bord) ; cône `S O H A` (H et A sur
  la base, en bas) ; cube : ses huit sommets, puis le centre de la boule si on veut.
- `marquer: triangle OHA` (cylindre, cône) colorie le triangle.
- Boule : contour noir, équateur gris fin. Solide : bleu, plus épais, traits cachés en tirets. Le cube est vu sous l'angle de
  la boule, pas en cavalière (sinon ses sommets ne tomberaient pas sur la sphère).
- Erreurs : hauteur ≥ diamètre, solide trop plat ou trop fin, `dedans:` sans boule ou avec un autre solide.
- `cotes:`, `section:`, `tourner:` refusés dans cette version. Les blocs existants ne changent pas.

## Journal

- 2026-12-26 : revue `code-reviewer` sans défaut à corriger. Hauteur plafonnée à 1000 comme toute dimension du bloc (boule de rayon
  > 500) : gardé, ce sont des proportions.
