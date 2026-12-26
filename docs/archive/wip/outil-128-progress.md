---
title: Outil 128 — un solide dans une boule
date: 2026-12-26
status: clos le 2026-12-26 (#4686)
---

# Chantier outil-128 — cylindre, cône ou cube inscrit dans une boule (` ```solide `)

## Reprendre ici

_Mis à jour le 2026-12-26 : chantier clos, #4686 mergée. Suite (exercice du cylindre) : chantier `aller-plus-loin`._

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

- 2026-12-26 : revue `code-reviewer` sans défaut à corriger. Hauteur plafonnée à 1000 comme toute dimension du bloc (boule de
  rayon supérieur à 500) : gardé, ce sont des proportions.
