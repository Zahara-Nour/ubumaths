---
title: Écarts, lot calc-plein-ecran (E121) — journal
date: 2026-12-22
status: en cours
---

## Reprendre ici

_Mis à jour le 2026-12-22, avant toute PR._

- **État** : lot ouvert, E121 à voir à l'écran (ordinateur et téléphone) · **Prochaine action** : spec `e2e/verifs/calc-plein-ecran.spec.ts`, rouge si le défaut est vrai · **En attente de David** : rien · **Pièges en cours** : aucun · **Worktree / branche** : `../ubumaths-wt-ecarts-calc-plein-ecran`, `fix/ecarts-calc-plein-ecran`

---

## Lecture du code (avant l'écran)

- Panneau large en z-40, calque `.series-fullscreen` en z-50 : le panneau serait dessous.
- La page se décale par `padding-right` sur `body`, sans effet sur un calque `fixed` : remonter le panneau seul couvrirait la question (contraire à la décision 8 de la calculatrice).
- Barre repliée du téléphone : z-40 aussi, donc même doute, et sa place en bas est un `padding-bottom` sur `body`.
