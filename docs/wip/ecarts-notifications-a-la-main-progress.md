---
title: Écarts, lot notifications-a-la-main
date: 2026-12-25
status: phase 0, question posée à David
---

# Chantier `ecarts-notifications-a-la-main`

## Reprendre ici

_Mis à jour le 2026-12-25._

- **État** : phase 0. L267 vérifié dans le code, rien de codé
- **Prochaine action** : attendre la réponse de David, puis coder
- **En attente de David** : garder les deux pages d'envoi (et réparer leur formulaire) ou les supprimer ?
- **Pièges** : le destinataire lit toute la ligne de sa notification (`target_user_ids` compris) ;
  si on garde les pages, reste à trancher la liste des envois (une carte par envoi ou par élève)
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
