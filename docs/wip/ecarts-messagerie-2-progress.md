# Chantier `ecarts-messagerie-2` — lot d'écarts de la messagerie

## Reprendre ici

_Mis à jour le 2026-12-04, à l'ouverture._

- **État** : 4 écarts vérifiés dans le code (L128, L129, L130 confirmés ; L136 sans effet).
  Phase 0 posée à David, rien codé.
- **Prochaine action** : lire les réponses de David (§ Phase 0), puis tests rouges.
- **En attente de David** : les 4 questions de la phase 0.
- **Pièges en cours** : L128 touche à l'accès (le destinataire relirait ce que l'expéditeur a
  supprimé) → question d'accès, migration, intégration, `security-auditor`.
- **Worktree / branche** : `../ubumaths-wt-ecarts-messagerie-2` · `fix/ecarts-messagerie-2`.

## Vérification des écarts (2026-12-04)

- **L128** confirmé. `DELETE /api/messages/[id]` par l'expéditeur pose `deleted_by_sender` ; les
  RPC `get_user_inbox` et `get_message_thread` filtrent ce drapeau, donc le message disparaît
  chez le destinataire. `get_private_messages_unread_count`
  (`20261003210000_rpc_lot4_hygiene.sql`) ne le filtre pas : non-lu fantôme.
- **L129** confirmé. `saveDraftSchema.content` = `z.string().max(10000)` sur le HTML de
  l'éditeur ; l'envoi mesure le texte (`messageDocumentProblem`, 10 000 caractères de texte,
  100 000 de JSON).
- **L130** confirmé, et plus large que la ligne : `send_private_message` donne à un message
  racine son propre `thread_root_id`, donc `thread_root_id` n'est jamais nul. Page d'un message :
  « Voir la conversation » sur tous. Boîte de réception (et archives) : `get_user_inbox` ne rend
  ni `thread_root_id` ni `parent_message_id`, la mention « Conversation » n'apparaît jamais.
  Sujet : `Re: ` + 197 caractères = 201 > 200 (`sendMessageSchema.subject`).
- **L136** sans effet : la recherche (store, route) a été retirée en #3328 (M41) ;
  `search_private_messages` n'a plus aucun appelant dans `src`. L'index est écrit, jamais lu.

## Phase 0

Questions posées le 2026-12-04 (réponses à reporter ici).
