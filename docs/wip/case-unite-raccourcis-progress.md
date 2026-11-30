---
title: Case à unité — raccourcis de MathLive dans les noms de durée
date: 2026-12-01
status: en cours
---

# Chantier `case-unite-raccourcis`

## Reprendre ici

_Mis à jour le 2026-12-01, avant la PR._

- **État** : correctif codé, vu au vrai clavier (ordi, iPhone) · **Prochaine action** : `pnpm check:incremental` (verrou pris par une autre session au dernier essai), relire la revue Sonnet (relancer `code-reviewer` si elle est perdue), regarder « minutes » en minuscules (`\min utes`, laissé tel quel), puis push, PR, `pnpm pr:merger` ·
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
(avant l'ouverture du clavier, comme le `smartFence` des cases intervalles), et rend la table d'origine au
démontage.

Vu : `e2e/verifs/durees-ecritures.spec.ts` (ordi Chrome et iPhone) : « 4 Heures 8 Minutes » rangé
`4\,Heures\,8\,Minutes` et affiché tel quel, juste.
