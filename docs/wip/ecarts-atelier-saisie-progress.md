---
title: Lot d'écarts atelier-saisie — journal
date: 2026-12-04
status: en cours
---

# Lot d'écarts `atelier-saisie`

## Reprendre ici

_Mis à jour le 2026-12-04, lot pris._

- **État** : écarts vérifiés à la sonde ; E96, E97 clos (périmés). Phase 0 posée à David pour
  V136, V179, V180, V181, V183, V184, V185, V186, V211 ; V182 déjà tranché (phrase).
- **Prochaine action** : attendre les réponses de phase 0 ; pendant ce temps, V182 (sans
  question). · **En attente de David** : la phase 0 (§ « Phase 0 »).
- **Pièges** : `registre-reference` travaille aussi dans `mathAST/cli` (C10b-4) ; sonde par
  `runInput` (fichier `tests/ecarts/sonde-atelier-saisie.test.ts`, local, jamais commité).
- **Worktree / branche** : `../ubumaths-wt-ecarts-atelier-saisie`, `fix/ecarts-atelier-saisie`.

## Historique

- 2026-12-04 : L144 rangé dans `fiches-2`, V210 dans `mathast-integrales`, V211 dans
  `atelier-saisie`, V212 dans un lot neuf `mathast-limites-2` ; lot `atelier-saisie` pris.
- Sonde (`runInput`, une session par cas) :
  - V136 : `.résoudre sin(x) = 2sin(10°) dans [0;360]` → `S = {arcsin(2sin(10°)) ; π − arcsin(…)}`
    (radians, intervalle en degrés). Confirmé.
  - V179 : `f(x) = x^2 sur [0;+∞[` puis `f(-1)` refusé, mais `f\left(-1\right)` et `f((-1))`
    rendent 1. Confirmé.
  - V180 : `g` par morceaux, `k(x) = g(x) + 1`, `.domaine k` → « Je n'ai pas su lire cette
    expression » ; `.domaine g` répond « ℝ (réunion des conditions) ». Confirmé.
  - V181 : `L = 1/3 ; 2 ; 3` passe désormais ; `L = 1e-7 ; 2 ; 3` → `.stats L` FAUX
    (minimum ≈ −4,28 : `1e-7` relu comme `1e − 7`). Confirmé, pire que la ligne.
  - V182 : `.stats L + 1`, `2L`, `L(2)` → « L est une liste : utilise .stats L ». Confirmé.
  - V183 : `A\left(1;2\right)` → « Il manque \right… » ; `A(1 ; 2)` en texte → phrase du point.
  - V184 : `.simplifier 90° + 1` → `90° + 1` ; la ligne `90° + 1` est refusée. Confirmé.
  - V185 : `C(10 ; 3)` → phrase du point ; `3 parmi 10` non lu ; `binom(10 ; 3)` = 120.
  - V186 : `.stats 1 ; 2 : 1,5 ; 3` → effectif 4,5 ; `.stats 1, 2, 3` lue, `.stats 1 2 3`
    refusée. Confirmé.
  - V211 : `u(n) = (-1)^n 2^n` → carte en erreur. Confirmé.
  - E96, E97 : vérifications `#1305` et « un point tapé » vertes (Chrome, Safari) : attendus mis
    à jour le 2026-12-01 avec David → clos sans code.
