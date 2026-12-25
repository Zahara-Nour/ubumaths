---
title: Lot d'écarts tests-instables (L262, L263)
date: 2026-12-25
status: en cours
---

# Lot d'écarts `tests-instables`

## Reprendre ici

- **État** : L262 et L263 corrigés sur la branche, vérifiés ; PR à ouvrir puis à merger.
- **Prochaine action** : après le merge, barrer L262 et L263 au registre, clore le lot dans `ecarts-lots.md`, archiver ce journal.
- **En attente de David** : rien (lot sans décision).
- **Pièges** : le nom du navigateur (`test.info().project.name`) ne se lit que dans un test ou un hook, pas au chargement du fichier.
- **Worktree** : `../ubumaths-wt-ecarts-tests-instables`, branche `fix/ecarts-tests-instables`.

## L262

- Cause : le troisième test rendait chaque saisie du corpus jusqu'à quatre fois.
- Correctif : chaque rendu (PDF, écran) est calculé une seule fois par saisie et par sens ; mêmes
  affirmations, délai de 5 s inchangé. Mesuré seul en local : 604 ms avant, 143 ms après.
- Le deuxième test, qui calcule deux rendus par saisie, reste à 340 ms environ.

## L263

- Preuve : anciennes specs jouées sur `ordi-chrome` et `android` en parallèle, un `beforeAll`
  rouge et deux tests non joués. Nouvelles specs, mêmes navigateurs : 10 verts sur 10.
- Correctif : titres et adresses du décor portent le nom du navigateur, le ménage du `beforeAll`
  n'efface que ceux du navigateur courant (comme `exercices-hors-programme.spec.ts`).
