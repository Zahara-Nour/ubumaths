---
title: Écarts, lot questions-4 — journal
date: 2026-12-24
status: en cours
---

## Reprendre ici

_Mis à jour le 2026-12-24._

- **État** : L253 et L254 vérifiés vrais, correction en cours (une seule PR).
- **Prochaine action** : PR ouverte, CI verte puis merge ; ensuite clore le lot au registre.
- **En attente de David** : rien (lot sans décision, bugs latents).
- **Pièges** : `RangeError` et `SyntaxError` portent aussi des raisons d'auteur ; ne pas les fermer.
- **Worktree** : `../ubumaths-wt-ecarts-questions-4`, branche `fix/ecarts-questions-4`.

---

## Conception (2026-12-24)

- **L253** : `PGRST116` → 404 ; toute autre erreur de lecture → journal et 500 (corps fixe de L211).
- **L254** : `TypeError` et `ReferenceError` ne sont lancées à la main nulle part dans `src/lib` : dans
  le catch global de `generateInstance`, c'est toujours un bug. Il est journalisé (pile comprise), le
  résultat porte `internal: true` et un message fixe, la route rend 500. Tout le reste (`Error`,
  `RangeError` de `statistics/`, `SyntaxError`) reste une raison lisible par l'auteur, en 400.

## Revues (2026-12-24)

- `code-reviewer` et `security-auditor` : même défaut, corrigé. `createLogger` est muet en production,
  donc la trace du bug n'y existait pas → `createServerLogger`, test joué avec `dev: false`.
- Laissé hors lot, inscrit au registre : les `catch` internes du générateur (variables, erreurs
  prévues, bloc choix) réemballent encore un bug en raison d'auteur.
