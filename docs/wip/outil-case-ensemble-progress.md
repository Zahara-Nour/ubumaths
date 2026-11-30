---
title: Outil case-ensemble — case jugée par appartenance à un ensemble (outil 90)
date: 2026-11-30
status: phase 0 de l'outil 90
---

# Outil case-ensemble

## Reprendre ici

_Mis à jour le 2026-11-30, avant la PR de l'outil 90._

- **État** : règle `ensemble` codée (`ensemble-rule.ts`), tests verts, revue Opus faite et corrigée
  (valeur négative entre parenthèses, nombre `12\ 000`, repli `numericAnswer`) · **Prochaine action** : PR →
  `pnpm pr:merger`, puis ligne 90 au § 4 « Livré » d'`outils-manquants.md` et lot clos (`fait (#PR, date)`)
  · **En attente de David** : rien · **Pièges en cours** : en `rulesSuffice`, une racine (`\sqrt{5}`) reste
  refusée comme forme (règle existante, inchangée) · **Worktree / branche** : `../ubumaths-wt-outil-case-ensemble`,
  `feat/outil-case-ensemble`

## Source

- `outils-manquants.md` § 1, ligne 90 ; points 2-336, 2-492 (Seconde).
- Relevé `docs/archive/wip/idees-2de-fonctions/idees-2de-fonctions-releve.md` (2F32-1 c, outil O1) : « donne une
  valeur entière de k telle que f(x) = k ait exactement n solutions », toute valeur qui convient est juste.

## Historique

- 2026-11-30 : session ouverte, outil 90 vérifié manquant, phase 0.
- 2026-11-30 : David valide les recommandations (« go ») : règle `ensemble` avec le « ou » ; message neutre
  pour elle seule (les règles actuelles inchangées ; en `rulesSuffice` seule la description de l'auteur est
  montrée, comme avant) ; corrigé écrit par l'auteur, la case garde « une réponse possible ».
- 2026-11-30 : codé. Lecture par `readExpectedIntervals` (réponses « intervalles »), appartenance exacte
  `containsNode`, aucun changement dans mathAST. Message neutre retenu : « Cette valeur ne convient pas. »
  (le nom de l'inconnue, k, n'est pas connu de la règle). Pas de changement d'affichage : rien de neuf à voir
  à l'écran, verdicts testés de bout en bout (`generateInstance` → `validateAnswer`).

## Phase 0 de l'outil 90 (envoyée le 2026-11-30)

Constat dans le code : `rulesSuffice` + `validationRules` existent déjà (les règles jugent seules,
l'attendue n'est qu'« une réponse possible »). `range` (intervalle, ouvert ou fermé), `custom` (`answer != 0`)
et `predicate: isInteger` se cumulent en ET. Manquent : la réunion d'intervalles (aucun OU), et le
message d'erreur de `range` qui donne les bornes (« 5 n'est pas strictement compris entre -1 et 3 »).

Proposition : une règle `ensemble` écrite comme en classe, `]{{m}};{{M}}[ \ {{{a}}}` ou `]-1;0[ ∪ ]2;3[`,
message neutre par défaut, message de l'auteur possible. Questions à David : voir le message de session.
