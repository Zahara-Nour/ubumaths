---
title: Écarts, lot bonus-semaine-garde
date: 2026-12-25
status: en cours, migration écrite, PR à ouvrir
---

# Chantier `ecarts-bonus-semaine-garde`

## Reprendre ici

_Mis à jour le 2026-12-25._

- **État** : test, migration `20261225153130` et doc faits sur la branche ; revue de code passée
- **Prochaine action** : PR, merge, `pnpm db:migrate`, relire la garde en prod, clore L269 et le lot
- **En attente de David** : rien
- **Pièges** : la tâche planifiée appelle la fonction sans utilisateur (`auth.uid()` NULL) : elle
  doit continuer à passer. Partir de la version de `20261223215719_epures_achras_gidouilles.sql`,
  la dernière
- **Worktree / branche** : `ubumaths-wt-ecarts-bonus-semaine-garde`, `fix/ecarts-bonus-semaine-garde`

## Constats (2026-12-25)

- Prod, lecture seule : la garde est toujours `v_caller_role != 'admin'` ; `authenticated` peut
  exécuter la fonction, `anon` non. Aucun compte sans profil, aucun profil sans rôle.
- Aucun appel depuis `src/`. Seul appelant : `run_weekly_best_bonuses`, lancée par la tâche
  planifiée `weekly-best-bonuses` (utilisateur `postgres`).
- Dégât possible : verser trop tôt les bonus d'une semaine à tous les élèves. Pas de double
  versement (`bonus_awarded_at`).

## Question d'accès

David, 2026-12-25 : « oui » (migration appliquée en prod après le merge comprise).

Un compte connecté sans profil ne pourra plus déclencher les bonus de la semaine. Personne ne gagne
rien, personne d'autre ne perd rien : la tâche planifiée et l'admin gardent leur accès.

## Plan

1. Test rouge dans `tests/integration/`, avec témoins : admin et appel sans utilisateur passent.
2. Migration : `is distinct from 'admin'`, rien d'autre ne change dans la fonction.
3. `code-reviewer` + `security-auditor`, PR, `db:migrate` après le merge.

## Revues (2026-12-25)

- `code-reviewer` et `security-auditor` : rien de bloquant. Repris : nettoyage des notifications du
  test, refus d'un visiteur non connecté.
- Même forme de garde dans `create_tournament`, `soft_delete_warning`, `use_2048_power` et
  `use_mathemo_power`, vérifiée sans effet : sans profil, les deux premières butent sur la clé
  étrangère vers `profiles`, les deux autres sur l'absence de classe active. Rien au registre.
