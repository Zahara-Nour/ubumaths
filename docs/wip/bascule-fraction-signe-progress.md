---
title: Bascule de 2-249 v8 et 5-047 v6 sur la forme fraction irréductible
date: 2026-12-02
status: migration de contenu écrite, PR ouverte
---

# Chantier `bascule-fraction-signe`

## Reprendre ici

_Mis à jour le 2026-12-15, PR #3603 remise à jour._

- **État** : migration régénérée sur le contenu de la prod du 2026-12-15 (`20261215110605_…`), test d'intégration vert ; #3595 et #3598 sont dans `origin/production`
- **Prochaine action** : CI verte → merge, puis `migration list --linked` (aucune autre en attente), puis `db:migrate`
- **En attente de David** : rien
- **Pièges en cours** : d4f38d30 change aussi par d'autres lots (3e fonctions affines, 2026-12-15) : si la garde refuse au `db:migrate`, régénérer depuis la prod (`migration-contenu.ts`) plutôt que forcer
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

## 2. Remise à jour (2026-12-15)

PR restée ouverte après le `deploy:prod` qui a livré #3595/#3598. Entre-temps, la migration de la
série 3e fonctions affines (621fc744fa et suivants, jouée le 2026-12-15 vers 11 h 11) a changé
d4f38d30 en prod (erreurs attendues et specs de la variation 1) : la garde de l'ancienne migration
aurait refusé. Fichier source refait = contenu actuel de la prod + variation 6 et ses specs de ce
lot ; migration et fixture régénérées par `migration-contenu.ts`, test
`migrations-contenu-publie` vert (727).
