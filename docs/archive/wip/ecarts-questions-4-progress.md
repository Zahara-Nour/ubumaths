---
title: Écarts, lot questions-4 — journal
date: 2026-12-24
status: clos (#4566)
---

## Reprendre ici

_Mis à jour le 2026-12-24._

- **État** : lot clos, L253 et L254 corrigés (#4566 mergée). Reste inscrit au registre : L257.
- **Prochaine action** : aucune.
- **En attente de David** : rien (lot sans décision).
- **Pièges** : `createLogger` est muet en production ; code partagé qui doit laisser une trace →
  `createServerLogger`.
- **Worktree** : retiré.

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
