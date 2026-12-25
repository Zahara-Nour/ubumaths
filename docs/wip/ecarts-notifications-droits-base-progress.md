---
title: Écarts, lot notifications-droits-base
date: 2026-12-25
status: migration et tests écrits, PR à ouvrir, merge en attente de David
---

# Chantier `ecarts-notifications-droits-base`

## Reprendre ici

_Mis à jour le 2026-12-25._

- **État** : question d'accès tranchée (oui). Tests, migration `20261225141639` et doc écrits
- **Prochaine action** : PR ouverte, CI verte, puis attendre David ; après son go : merge,
  `db:migrate`, barrer L268
- **En attente de David** : (1) `pnpm deploy:prod` de #4614, **avant** la migration ; (2) son go pour
  merger et appliquer
- **Pièges** : migration de type `DROP POLICY` : ne pas merger sans le go de David (`db:migrate`
  pousse toutes les migrations en attente)
- **Worktree / branche** : `../ubumaths-wt-ecarts-notifications-droits-base`,
  `fix/ecarts-notifications-droits-base`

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
