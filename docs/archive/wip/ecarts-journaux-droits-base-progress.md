---
title: Écarts, lot journaux-droits-base
date: 2026-12-26
status: clos, #4692 mergée et migration appliquée le 2026-12-26
---

# Chantier `ecarts-journaux-droits-base`

## Reprendre ici

_Mis à jour le 2026-12-26._

- **État** : lot fini. #4692 mergée, migration `20261226183612` appliquée en prod ; droits relus :
  `authenticated` n'a plus que SELECT sur les trois tables, `anon` rien, `service_role` inchangé
- **Prochaine action** : aucune. D65 clos ; relevé en passant : M83 (`checkCardsUnused`, code mort)
- **En attente de David** : rien
- **Worktree / branche** : retirés au merge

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
