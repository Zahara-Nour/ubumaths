---
title: Outil case-ensemble — case jugée par appartenance à un ensemble (outil 90)
date: 2026-11-30
status: phase 0 de l'outil 90
---

# Outil case-ensemble

## Reprendre ici

_Mis à jour le 2026-11-30, à l'ouverture._

- **État** : lot réservé (`outils-lots.md`), phase 0 de l'outil 90 envoyée à David · **Prochaine action** : attendre
  sa réponse, puis tests rouges · **En attente de David** : réponse à la phase 0 · **Pièges en cours** : touche peut-être
  mathAST (règle 1 d'`outils-lots.md`) · **Worktree / branche** : `../ubumaths-wt-outil-case-ensemble`,
  `feat/outil-case-ensemble`

## Source

- `outils-manquants.md` § 1, ligne 90 ; points 2-336, 2-492 (Seconde).
- Relevé `docs/archive/wip/idees-2de-fonctions/idees-2de-fonctions-releve.md` (2F32-1 c, outil O1) : « donne une
  valeur entière de k telle que f(x) = k ait exactement n solutions », toute valeur qui convient est juste.

## Historique

- 2026-11-30 : session ouverte, outil 90 vérifié manquant, phase 0.

## Phase 0 de l'outil 90 (envoyée le 2026-11-30)

Constat dans le code : `rulesSuffice` + `validationRules` existent déjà (les règles jugent seules,
l'attendue n'est qu'« une réponse possible »). `range` (intervalle, ouvert ou fermé), `custom` (`answer != 0`)
et `predicate: isInteger` se cumulent en ET. Manquent : la réunion d'intervalles (aucun OU), et le
message d'erreur de `range` qui donne les bornes (« 5 n'est pas strictement compris entre -1 et 3 »).

Proposition : une règle `ensemble` écrite comme en classe, `]{{m}};{{M}}[ \ {{{a}}}` ou `]-1;0[ ∪ ]2;3[`,
message neutre par défaut, message de l'auteur possible. Questions à David : voir le message de session.
