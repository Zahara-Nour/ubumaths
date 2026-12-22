---
title: Écarts, lot calc-plein-ecran (E121) — journal
date: 2026-12-22
status: en cours
---

## Reprendre ici

_Mis à jour le 2026-12-22, PR ouverte._

- **État** : E121 vrai, corrigé, PR ouverte (CI) · **Prochaine action** : merger, puis clore le lot (barrer E121, `ecarts-lots.md`, archiver ce journal) · **En attente de David** : rien · **Pièges en cours** : aucun · **Worktree / branche** : `../ubumaths-wt-ecarts-calc-plein-ecran`, `fix/ecarts-calc-plein-ecran`

---

## Lecture du code (avant l'écran)

- Panneau large en z-40, calque `.series-fullscreen` en z-50 : le panneau serait dessous.
- La page se décale par `padding-right` sur `body`, sans effet sur un calque `fixed` : remonter le panneau seul couvrirait la question (contraire à la décision 8 de la calculatrice).
- Barre repliée du téléphone : z-40 aussi, donc même doute, et sa place en bas est un `padding-bottom` sur `body`.

## Vu à l'écran (Chrome, Contrôle blanc, Flash-cards, Saisie)

- Avant : ordinateur, le bouton s'enfonce et rien n'apparaît ; téléphone, la barre repliée est invisible (le plein écran, lui, se voyait).
- Attendu déjà validé par David (décisions 6 et 8, K3-N3 et K3-N4 de [calculatrice-progress.md](../archive/wip/calculatrice-progress.md)) : pas de nouvelle phase 0.
- Correction (`QuestionCalculatorPanel.svelte`, styles seuls) : le calque s'arrête au bord du panneau, ou garde la place de la barre ; barre en z-50. Le panneau reste en z-40, le calque ne le couvre plus.
- Après : 6 vérifications vertes ; images à 1024 px, 1280 px sombre et 390 px, copie dans la réponse comprise. Deux tests navigateur en CI, rouges sans la correction.
- Pas un défaut : un script qui tape moins de 60 ms après l'ouverture referme la calculatrice (le champ n'a pas encore le focus, Entrée va au bouton).
