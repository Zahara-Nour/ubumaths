---
title: Lot d'écarts gidouille-concurrence
date: 2026-12-21
status: phase 0 posée, attend David
---

# Lot `gidouille-concurrence` (L216)

## Reprendre ici

- **État** : L216 vérifié. La gidouille versée deux fois est **déjà corrigée** : verrou
  consultatif dans `credit_daily_game_reward` (migration `20261219210445_comptes_mere_ubu_recreation`,
  en prod), prouvé par `tests/integration/comptes-mere-ubu.test.ts` (12 connexions simultanées).
  `validate_riddle_attempt` l'appelle, donc les deux chemins du registre sont couverts.
- **Reste** : `validate_riddle_attempt` lit la tentative sans `FOR UPDATE` ; deux validations
  simultanées de la même tentative passent toutes les deux (plus de gidouille en trop, mais la
  seconde écrase le verdict et `gidouilles_awarded`).
- **Prochaine action** : selon la réponse de David à la phase 0 ci-dessous.
- **En attente de David** : phase 0 (corriger le reste ou clore L216).
- **Pièges** : l'index UNIQUE partiel suggéré au registre n'est plus utile (le verrou suffit) ;
  migration = question d'accès + test d'intégration rouge sans elle.
- **Worktree** : `../ubumaths-wt-ecarts-gidouille-concurrence`, branche `fix/ecarts-gidouille-concurrence`.

## Phase 0 (posée le 2026-12-21)

Cas : le prof clique « Juste » sur une réponse d'énigme, et un second clic (double clic, ou deux
onglets) part au même moment.

- Aujourd'hui : les deux validations passent ; l'élève ne reçoit qu'une gidouille, mais la fiche
  de la tentative peut finir à « 0 gidouille versée », ou à « faux » si le second clic était
  « Faux » alors que la gidouille est versée.
- Proposé : la seconde attend la première, puis échoue sur « tentative déjà validée » (message
  déjà existant). Migration additive : `FOR UPDATE` sur la lecture de la tentative, rien d'autre.
- Alternative : clore L216 sans code (le dommage décrit au registre, des gidouilles en trop,
  n'existe plus).
