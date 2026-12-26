---
title: Écarts, lot journaux-droits-base
date: 2026-12-26
status: en cours, question d’accès tranchée
---

# Chantier `ecarts-journaux-droits-base`

## Reprendre ici

_Mis à jour le 2026-12-26._

- **État** : tests rouges puis verts (19 du fichier neuf, 766 avec les suites voisines), migration
  `20261226183612` et doc écrites sur la branche
- **Prochaine action** : revues, PR, merge, `db:migrate`, relire les droits en prod, barrer D65
- **En attente de David** : rien (question d’accès tranchée le 2026-12-26)
- **Pièges** : `anon` n'a déjà plus aucun droit sur ces tables, ne pas lui rendre SELECT ;
  `service_role` garde tout
- **Worktree / branche** : `../ubumaths-wt-ecarts-journaux-droits-base`, `fix/ecarts-journaux-droits-base`

## Constats (2026-12-26)

- Droits en prod de `authenticated` sur `gidouilles_activity`, `reward_events` et
  `vip_cards_activity` : SELECT, INSERT, UPDATE, DELETE, REFERENCES, TRIGGER, MAINTAIN.
  `anon` : aucun.
- Policies de `authenticated` : SELECT seulement (l'élève les siennes, le prof ses élèves, l'admin
  tout). Les deux policies INSERT sont pour `service_role`.
- Les fonctions SQL qui écrivent dans ces tables sont toutes `SECURITY DEFINER`, propriétaire
  `postgres` : elles ne dépendent pas des droits de `authenticated`.
- Dans `src`, les accès directs à ces tables sont tous des lectures.

## Question d'accès

Personne ne pourra lire plus ni moins qu'avant. Élèves, prof et admin perdent un droit d'écriture
directe dont rien ne se sert. Réponse de David, 2026-12-26 : « oui », avec application en prod après le merge si les tests et l’audit sont bons.

## Plan

1. Test d'intégration rouge : `authenticated` n'a que SELECT, `anon` rien, `service_role` écrit ;
   témoins : lecture par l'élève, gain par une fonction du serveur toujours journalisé.
2. Migration : `revoke all … from authenticated`, puis `grant select`.
3. Doc (`audit-trail.md`, `base-de-donnees.md`), `code-reviewer` + `security-auditor`, PR.
4. Après le merge : `db:migrate`, droits relus en prod, D65 barré.
