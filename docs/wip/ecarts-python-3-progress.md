---
title: Lot d'écarts python-3
date: 2026-12-26
status: en cours
---

# Lot d'écarts `python-3`

## Reprendre ici

- **État** : L230 et L231 corrigés ; revue de code et audit de sécurité faits, remarques traitées ; les voies restantes sont inscrites (L274).
- **Prochaine action** : PR ouverte, `pnpm pr:merger`, puis clore le lot (registre, `ecarts-lots.md`, archiver ce journal).
- **En attente de David** : rien (lot sans décision, même remède que L209).
- **Pièges** : les tests `*-real.svelte.test.ts` ne tournent pas en CI ordinaire, les jouer en local ; `judge-python-case.ts` (case « programme Python ») passe aussi par `reference_solution`, un appel par essai.
- **Worktree** : `../ubumaths-wt-ecarts-python-3`, branche `fix/ecarts-python-3`.

## Écarts

### L230 — la solution du prof et la valeur attendue à portée de l'élève

Remède : les réponses de la solution du prof sont calculées **avant** de charger le
programme de l'élève, dans une portée vidée ensuite ; elles sortent en JSON et la
comparaison se fait en JS. Cas fixes : même chemin que `unit_test` (L209).
En prod le 2026-12-26 : 19 exercices de ce type, arguments et résultats en nombres
et listes, générateurs en `__import__("random")` seulement.

### L231 — la portée du comparateur personnalisé survit à une erreur

Remède : portée vidée dans le `finally`, et erreur de `compare` attrapée en Python
(sinon la trace gardée par l'interpréteur donne encore ses variables locales).

## Revues (2026-12-26)

- Audit : la portée du générateur gardait `memo`, `@lru_cache`, listes de fonctions de la
  solution → elle ne reçoit plus que les imports. Comparateur observé par `isinstance`
  remplacé, et `JSON.stringify` remplacé par `import js` : hors lot, L274.
- Revue de code : arguments recopiés pour l'élève, calcul hors de la portée de la solution
  (qui peut redéfinir `str`), seuil relatif infini refusé. Accepté : un générateur qui cite
  une fonction ou une constante de la solution donne une erreur prof (aucun cas en prod).
- `destroyIfProxy` ne libérait pas les fonctions Python (type JS `function`) : corrigé.
- Contre-vérification : la valeur de la dernière ligne de la solution restait en mémoire → libérée,
  test ajouté ; rien d'autre trouvé.
