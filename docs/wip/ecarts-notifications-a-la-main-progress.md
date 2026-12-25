---
title: Écarts, lot notifications-a-la-main
date: 2026-12-25
status: pages supprimées, vérifications et revues en cours
---

# Chantier `ecarts-notifications-a-la-main`

## Reprendre ici

_Mis à jour le 2026-12-25._

- **État** : les deux pages d'envoi et le code qui ne servait qu'à elles sont supprimés sur la branche
- **Prochaine action** : vérifications, revues, PR, merge ; puis barrer L267 et D37, inscrire la policy
  d'insertion du prof devenue inutile (migration à présenter à part)
- **En attente de David** : rien
- **Pièges** : la policy « Teachers can create notifications for their classes » reste en base ; ses
  preuves restent dans `tests/integration/ecarts-messagerie.test.ts`
- **Worktree / branche** : `../ubumaths-wt-ecarts-notifications-a-la-main`, `fix/ecarts-notifications-a-la-main`

## Constats

- L267 est vrai dans le code : `createNotification` écrit une seule ligne avec tous les
  `target_user_ids`.
- **Mais le formulaire ne peut rien envoyer.** Dans les deux pages
  (`dashboard/teacher/notifications`, `dashboard/admin/notifications`), le message est un champ caché
  toujours vide ; `createNotificationSchema` le refuse (« Le message est requis »). Lu dans le code,
  pas essayé à l'écran. Côté prof, l'éditeur a été retiré par f72a1940a5 (2025-11-01).
- Prod (lecture seule, 2026-12-25) : 44 notifications, toutes système, chacune à un seul élève.
  Aucune écrite à la main.
- Aucun lien de l'interface ne mène à ces pages.
- D37 (envoi à un élève hors-classe, #3680) attend une vérification de David en prod : à revoir selon
  la réponse, le formulaire ne permettant pas l'envoi.

## Décision

David, 2026-12-25 : supprimer les deux pages d'envoi (prof et admin). La messagerie permet déjà
d'écrire à tout élève, hors-classe compris. D37 devient sans objet.
