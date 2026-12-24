---
title: Écarts, lot questions-4 — journal
date: 2026-12-24
status: en cours
---

## Reprendre ici

_Mis à jour le 2026-12-24._

- **État** : L253 et L254 vérifiés vrais, correction en cours (une seule PR).
- **Prochaine action** : tests rouges, correctif, revues (`code-reviewer`, `security-auditor`), PR.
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
