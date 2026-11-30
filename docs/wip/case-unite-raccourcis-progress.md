---
title: Case à unité — raccourcis de MathLive dans les noms de durée
date: 2026-12-01
status: en cours
---

# Chantier `case-unite-raccourcis`

## Reprendre ici

_Mis à jour le 2026-12-01, à l'ouverture de la PR._

- **État** : correctif codé, revu (Sonnet, corrigé), vu au vrai clavier (ordi, iPhone), typecheck 0 erreur · **Prochaine action** : CI de la PR puis `pnpm pr:merger` ; « minutes » en minuscules reste `\min utes` (min droit + utes), laissé tel quel ·
  **En attente de David** : rien · **Pièges en cours** : aucun ·
  **Worktree / branche** : `../ubumaths-wt-case-unite-raccourcis`, `fix/case-unite-raccourcis`

## Le défaut

Demandé par David le 2026-12-01 (« corrige le problème avec Minutes »), relevé au lot `duree-ecritures`
(#3496) : taper « Minutes » dans une case à unité affichait « M ∈ utes » (raccourci `in` → `\in`), comme
« sema∈es », « a∩ées ». La correction lisait juste (`undoShortcuts`), seul l'affichage était faux.

## Correctif

`withoutDurationWordShortcuts` (`composite-duration.ts`) retire de la table du champ les raccourcis dont
les lettres se trouvent dans un nom de durée (minuscules, majuscule initiale, capitales), sauf `min` ;
`FillBlanksInput.svelte` le pose sur les champs qui portent une case à unité, au `pointerdown` / `focusin`
(avant l'ouverture du clavier, comme le `smartFence` des cases intervalles). Revue Sonnet : restaurer la table au
démontage réaffectait les raccourcis d'un champ focalisé à chaque relance de l'effet (clavier refermé, bug
du 2026-10-01) → la table n'est jamais rendue, et rien n'est affecté quand le filtre ne retire rien.

Vu : `e2e/verifs/durees-ecritures.spec.ts` (ordi Chrome et iPhone) : « 4 Heures 8 Minutes » rangé
`4\,Heures\,8\,Minutes` et affiché tel quel, juste.
