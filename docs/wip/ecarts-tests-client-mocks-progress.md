---
title: Lot d'écarts tests-client-mocks
date: 2026-12-21
status: en cours
---

# Lot `tests-client-mocks`

## Reprendre ici

- **État** : L207 corrigé sur la branche (test seul), PR à ouvrir puis merger.
- **Prochaine action** : après merge, barrer L207 au registre, `fait (#PR, date)` dans
  `ecarts-lots.md`, archiver ce journal.
- **En attente de David** : rien.
- **Pièges** : la cause n'était pas le mock de `$app/navigation` (25 fichiers) mais la
  fabrique `importOriginal` du catalogue dans `catalogue-apercus` (voir ci-dessous).
- **Worktree** : `../ubumaths-wt-ecarts-tests-client-mocks`, branche `fix/ecarts-tests-client-mocks`.

## Écarts du lot

L207.

## L207 : `route.fulfill: The object has been collected`

- Reproduit : les 9 fichiers de `src/routes/(public)/automaths/catalogue/__tests__/` ensemble
  → Unhandled Rejection, exit 1.
- Mesure (journal temporaire dans `@vitest/browser-playwright`, retiré ensuite) : les fabriques
  de `$app/state` et `$app/navigation` se résolvent en 15 à 750 ms ; celle de
  `#lib/questions/catalogue.ts` (`catalogue-apercus.svelte.test.ts`, `importOriginal`) en
  **5 472 ms**, juste avant le plantage.
- Cause : pour un mock à fabrique, `@vitest/browser-playwright` garde la requête du module
  (objet `Route` de Playwright) ouverte pendant que la fabrique tourne dans le navigateur.
  `importOriginal` charge tout le catalogue de questions ; pendant ce temps les 8 fichiers en
  parallèle envoient des milliers de requêtes. Playwright jette les plus vieux objets au-delà de
  10 000 par catégorie (`maxDispatchersForBucket`, playwright-core 1.65) : la `Route` en attente
  est jetée, `route.fulfill` échoue.
- Correctif : `vi.mock('#lib/questions/catalogue.ts', { spy: true })` (espion sur le vrai module,
  servi par une redirection, aucune attente) ; `vi.mocked(templatePreview)` dans le test.
- Vérifié : le fichier seul vert (5 tests) ; les 9 ensemble, 3 passages verts (88 tests, aucune
  erreur).
- Non touché (pas de chasse aux cas voisins) : 5 autres fichiers `.svelte.test.ts` utilisent
  `importOriginal` ; aucun ne plante aujourd'hui.
