# Lot d'écarts `export-messages`

## Reprendre ici

_Mis à jour le 2026-12-24._

- **État** : T44 vérifié dans le code, toujours vrai. Phase 0 posée à David, rien de codé.
- **Prochaine action** : réponse de David, puis test d'intégration rouge, puis correctif dans `src/routes/api/account/export/+server.ts`.
- **En attente de David** : l'export contient-il aussi les messages de chat **supprimés** (par l'élève ou par le prof), encore en base ? Et accord sur la phase 0 ci-dessous.
- **Pièges** : au client service, la RLS ne filtre plus rien : `sender_id` = identité de la **session**, et `deleted_at` à traiter explicitement. Le lot `messagerie-suppression` (V283) travaille en parallèle sur `ChatMessageList.svelte` : ne pas y toucher.
- **Worktree / branche** : `../ubumaths-wt-ecarts-export-messages`, `fix/ecarts-export-messages`.

## Vérification de T44 (2026-12-24)

- L'export lit `messages` avec le client de l'élève. La policy de lecture exige `deleted_at IS NULL` et une ligne dans `conversation_participants`.
- Cette ligne est effacée quand l'élève quitte une classe (`20260913090000_class_membership_leaves_chat_and_kanban.sql`) : ses messages de ce chat manquent alors à l'export.
- Même lecture, deux autres trous : `.limit(500)` coupe sans le dire ; une erreur de lecture donne une liste vide (`messagesResult.data || []`).
- `private_messages` : l'expéditeur lit toujours ses messages (policy « sent or received »), pas concerné par T44.

## Phase 0 (proposée, à valider)

- **Nominal** : l'export contient tous les messages de chat écrits par la personne, conversations quittées comprises.
- **Accès** : la personne relit ses propres messages, rien d'autre ; jamais ceux des autres, ni leurs noms.
- **Limite** : plus de coupure à 500 messages de chat (lecture par pages).
- **Erreur** : lecture des messages en panne → l'export échoue, au lieu d'annoncer « aucun message ».
- **Question** : messages supprimés, dedans ou non ?
- Sans migration : lecture au client service, déjà employé par cette route.
