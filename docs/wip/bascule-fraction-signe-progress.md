---
title: Bascule de 2-249 v8 et 5-047 v6 sur la forme fraction irréductible
date: 2026-12-02
status: migration de contenu écrite, PR ouverte
---

# Chantier `bascule-fraction-signe`

## Reprendre ici

_Mis à jour le 2026-12-02, PR ouverte._

- **État** : migration `20261202115852_questions_bascule_fraction_signe_publies_contenu.sql` écrite, test d'intégration vert
- **Prochaine action** : merge, puis **`deploy:prod` par David** (forme `reducedFraction`, #3595/#3598, absente de la prod 0.127.0), puis vérifier `merge-base --is-ancestor` et `migration list --linked`, puis `db:migrate`
- **En attente de David** : le `deploy:prod`
- **Pièges en cours** : NE PAS jouer `db:migrate` avant que #3598 soit dans `origin/production`
- **Worktree / branche** : `../ubumaths-wt-bascule-fraction-signe`, `feat/bascule-fraction-signe`

## 1. Travail (2026-12-02)

Demandé par David (« fais le ») après la clôture du lot `fraction-signe` (journal archivé
`docs/archive/wip/outil-fraction-signe-progress.md`).

- Export prod des deux modèles (`scripts/questions/bascule-fraction-signe-publies/`), identiques au dépôt.
- `requiredForm` : `exactReduced` → `reducedFraction` sur a692569a v8 (case unique) et d4f38d30 v6 (deux cases).
- Specs ajoutées : décimal refusé (−1,4 ; 1,5), signe au dénominateur ½ point, −7 ÷ 5 refusé. Spec existante
  « signe au numérateur ½ point » : la remarque attendue passe de `reducedFractions` à `form` (même statut).
- `migration-contenu.ts` : 2 modèles migrés, 1 variation corrigée chacun, 0 ajoutée ; test
  `migrations-contenu-publie.test.ts` vert. Accès : aucune policy ne change.
