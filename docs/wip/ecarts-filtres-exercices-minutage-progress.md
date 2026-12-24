---
title: Lot d'écarts filtres-exercices-minutage (L250)
date: 2026-12-24
status: en cours
---

# Lot `filtres-exercices-minutage`

## Reprendre ici

_Mis à jour le 2026-12-24, avant la PR._

- **État** : L250 corrigé sur la branche, preuves faites · **Prochaine action** : PR, merge, puis clore le lot (registre, `ecarts-lots.md`, archivage de ce journal) · **En attente de David** : rien · **Pièges en cours** : aucun · **Worktree / branche** : `../ubumaths-wt-ecarts-filtres-exercices-minutage`, `fix/ecarts-filtres-exercices-minutage`

## L250 : le test qui dépendait du temps réel

Test « fermer juste après avoir tapé : ni requête ni adresse après coup »
(`ExerciseSelector-filtres.svelte.test.ts`), rouge une fois en CI.

- **Cause confirmée** : la recherche part 400 ms après la frappe. Avec un clic sur « Annuler »
  retardé de 500 ms, l'ancien test échoue comme en CI (2 requêtes au lieu de 1). Le composant est
  juste : « Annuler » arrête bien le minuteur. Aucun code du site ne change.
- **Correction** : `setTimeout` et `clearTimeout` simulés pendant ce test, rendus dans `afterEach`.
- **Preuves** (copies temporaires, non commitées) : vert avec un clic retardé de 1,5 s ; rouge
  quand « Annuler » n'arrête plus le minuteur.
