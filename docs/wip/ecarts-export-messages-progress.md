# Lot d'écarts `export-messages`

## Reprendre ici

_Mis à jour le 2026-12-24._

- **État** : T44 corrigé, sans migration (tests rouges avant, verts après) ; revues faites, aucun finding bloquant ; PR à ouvrir.
- **Prochaine action** : merge, puis barrer T44, inscrire les deux défauts ci-dessous au registre et clore le lot.
- **En attente de David** : rien.
- **Pièges** : au client service, la RLS ne filtre plus rien : `sender_id` = identité de la **session**, et `deleted_at` à traiter explicitement. Le lot `messagerie-suppression` (V283) travaille en parallèle sur `ChatMessageList.svelte` : ne pas y toucher.
- **Worktree / branche** : `../ubumaths-wt-ecarts-export-messages`, `fix/ecarts-export-messages`.

## Vérification de T44 (2026-12-24)

- L'export lit `messages` avec le client de l'élève. La policy de lecture exige `deleted_at IS NULL` et une ligne dans `conversation_participants`.
- Cette ligne est effacée quand l'élève quitte une classe (`20260913090000_class_membership_leaves_chat_and_kanban.sql`) : ses messages de ce chat manquent alors à l'export.
- Même lecture, deux autres trous : `.limit(500)` coupe sans le dire ; une erreur de lecture donne une liste vide (`messagesResult.data || []`).
- `private_messages` : l'expéditeur lit toujours ses messages (policy « sent or received »), pas concerné par T44.

## Phase 0 (validée par David le 2026-12-24 : « je te suis »)

- **Nominal** : l'export contient tous les messages de chat écrits par la personne, conversations quittées comprises.
- **Accès** : la personne relit ses propres messages, rien d'autre ; jamais ceux des autres, ni leurs noms.
- **Limite** : plus de coupure à 500 messages de chat (lecture par pages).
- **Erreur** : lecture des messages en panne → l'export échoue, au lieu d'annoncer « aucun message ».
- **Messages supprimés** : dedans, avec leur date de suppression, sans dire qui a supprimé (choix A).
- Sans migration : lecture au client service, déjà employé par cette route.

## Revues (2026-12-24)

- `code-reviewer` : aucun finding. `security-auditor` : aucun bloquant ; identité de la session, `sender_id` et `content` non réécrivables (triggers lus en prod).
- Laissé tel quel : pages de 1 000 messages sans borne de volume (prod : 76 messages au plus par auteur).
- Antérieurs, hors lot, à inscrire au registre : `private_messages` coupé à 500 et panne de lecture rendue en liste vide ; quota d'un export par heure consommé même quand l'export échoue.
