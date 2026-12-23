---
title: Écarts, lot atelier-test-vitesse (T57) — journal
date: 2026-12-23
status: en cours
---

## Reprendre ici

_Mis à jour le 2026-12-23._

- **État** : T57 corrigé sur la branche · **Prochaine action** : merger la PR, clore le lot · **En attente de David** : rien · **Pièges en cours** : aucun · **Worktree / branche** : `../ubumaths-wt-ecarts-atelier-test-vitesse`, `fix/ecarts-atelier-test-vitesse`

---

## T57

- Test de durée (< 400 ms, 446 ms vus en CI) remplacé par un comptage : `ecartype-moyenne-une-fois.test.ts` (un seul `evaluate`, arbre rendu qui grandit comme n). Aucun code du site changé.
- Preuve rouge, régression remise à la main : moyenne recopiée → arbre × 15,4 (plafond 5) ; moyenne recalculée → 201 appels au lieu de 1.
- `formules-tableur.test.ts` garde les valeurs des trois écritures (`A:A`, `A1:A200`), sans chronomètre.
