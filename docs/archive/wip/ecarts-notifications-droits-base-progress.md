---
title: Écarts, lot notifications-droits-base
date: 2026-12-25
status: clos, #4621 mergée et migration appliquée le 2026-12-25
---

# Chantier `ecarts-notifications-droits-base`

## Reprendre ici

_Mis à jour le 2026-12-25._

- **État** : lot fini. #4621 mergée, migration `20261225141639` appliquée en prod après la v0.180.0 ;
  droits relus en prod : `anon` et `authenticated` n'ont plus que SELECT, 44 notifications intactes
- **Prochaine action** : aucune. L267 et L268 clos ; relevé en passant : L269 (garde du bonus
  hebdomadaire), à ranger dans un lot
- **En attente de David** : rien
- **Worktree / branche** : retirés au merge

## Constats (2026-12-25)

- Prod, lecture seule : 44 notifications, toutes système, aucune écrite à la main.
- Policies d'écriture en trop : « Admins can create any notification » (INSERT), « Teachers can
  create notifications for their classes » (INSERT), « Admins can delete any notification » (UPDATE),
  « Users can delete their own notifications » (UPDATE).
- À garder : « Users can view notifications targeting them » (SELECT), « Users can create system
  notifications » (INSERT, `service_role`).
- Le code n'écrit que par le client service (`insertSystemNotification`). Les cinq fonctions SQL qui
  écrivent dans la table sont `SECURITY DEFINER`, propriétaire `postgres` : elles ne dépendent ni des
  policies ni des GRANT de `anon` et `authenticated`.
- #4614 (retrait des pages d'envoi) n'est pas encore dans `origin/production`.

## Question d'accès

David, 2026-12-25 : « oui ».

Le prof et l'admin perdent le droit d'écrire ou de modifier une notification depuis leur session ;
personne ne gagne rien, la lecture ne change pas.

## Plan

1. Tests d'abord : retourner les cas « le prof / l'admin écrit toujours » de
   `ecarts-messagerie.test.ts`, `securite-points-mineurs.test.ts` et
   `notifications-systeme-serveur.test.ts` ; ajouter un contrôle des GRANT.
2. Migration : retirer les quatre policies, et les droits d'écriture de `anon` et `authenticated`.
3. `code-reviewer` + `security-auditor`, PR.
