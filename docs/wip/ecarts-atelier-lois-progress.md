# Lot d'écarts `atelier-lois` — journal

## Reprendre ici

_Mis à jour le 2026-12-06, avant la PR (doc : rien ne décrit l’écriture LaTeX des options)._

- **État** : L151 corrigé sur la branche (options de la ligne de loi passées par `eventText`,
  comme la probabilité tapée seule) ; test `src/lib/atelier/__tests__/loi-option-champ.test.ts`
  vérifié rouge sans le correctif. · **Prochaine action** : PR, CI, merge, clore le lot. ·
  **En attente de David** : rien. · **Pièges en cours** : `calculatrice` (K12c) touche aussi les
  lois (worktree `calculatrice-k12c`, sans commit à l'ouverture du lot) : conflit possible dans
  `law-commands.ts`, une fonction. · **Worktree / branche** : `../ubumaths-wt-ecarts-atelier-lois`,
  `fix/ecarts-atelier-lois`.

---

## L151 (2026-12-06)

- **Vérifié** : `binomiale X 10 0,3 ; P(X\le4)` au champ → refus « probabilités : écrire P(X = 3)… » ;
  idem `seuil P(X>k)\le 0,05`, et les options `P(…)` des lois géométrique et normale.
- **Cause** : `calcTextOf` laisse `\le`, `\geq`, `\leqslant`, `\left(` ; la probabilité tapée
  seule passe par `eventText` (`law-commands.ts`), les options d'une ligne de loi non.
- **Correctif** : `lawOptions` passe chaque option par `eventText` (toutes les lois d'un coup).
  Lot sans décision : la réponse est celle de la même ligne tapée en texte.
