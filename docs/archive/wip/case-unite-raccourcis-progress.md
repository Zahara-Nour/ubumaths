---
title: Case à unité — raccourcis de MathLive dans les noms de durée
date: 2026-12-01
status: clos le 2026-12-01 (#3505)
---

# Chantier `case-unite-raccourcis`

## Reprendre ici

_Mis à jour le 2026-12-01, après #3505._

- **État** : chantier clos, correctif mergé (#3505), journal archivé · **Prochaine action** : aucune · **En attente de David** : dire s'il veut aussi « minutes » en minuscules en lettres (couper `min` : tout « min » tapé passerait en italique) · **Pièges en cours** : aucun · **Worktree / branche** : retirés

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
