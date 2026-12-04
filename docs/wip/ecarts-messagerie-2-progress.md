# Chantier `ecarts-messagerie-2` — lot d'écarts de la messagerie

## Reprendre ici

_Mis à jour le 2026-12-04, avant l'ouverture de la PR._

- **État** : L128, L129, L130 corrigés sur la branche (migration `20261204224351`, tests verts,
  revues faites) ; L136 à clore sans code. PR à ouvrir.
- **Prochaine action** : PR, CI, merge, `db:migrate` (4 conditions réunies), puis barrer
  L128, L129, L130, L136 au registre et clore le lot dans `ecarts-lots.md`.
- **En attente de David** : rien.
- **Pièges en cours** : la migration est déjà jouée sur la base LOCALE de dev (`db:a-jour`).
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

Validée par David le 2026-12-04 (« je valide ») : L128 option A (supprimer ne retire que chez
soi) ; L129 limites de l'envoi pour le brouillon ; L130 « Conversation » si le fil compte au
moins deux messages vus, sujet de réponse coupé à 200 ; L136 clos sans code. Sous-question non
tranchée (anciens messages supprimés : réapparaissent ?) sans objet : 0 message `deleted_by_sender`
en prod (compté en lecture seule le 2026-12-04).

## Fait

- Migration `20261204224351` : `get_user_inbox` ne filtre plus `deleted_by_sender` ;
  `get_message_thread` ne le filtre que pour l'expéditeur ; `in_conversation` rendu par la
  boîte, les envoyés et le détail (aide `messagerie_dans_une_conversation`, fermée aux clients).
  Preuve rouge : 5 tests rouges sans la migration, témoin vert ; 9 verts avec, et 84 tests de
  messagerie voisins verts (un premier essai a montré que j'avais repris une version périmée de
  `get_message_details`, sans la garde L133 : corrigé).
- `saveDraftSchema` : texte ≤ 10 000 (balises retirées), HTML ≤ 100 000 ; `replySubject`.
- Revues : `code-reviewer` et `security-auditor`, sans bloquant. Suites : deux tests de
  `in_conversation` après suppression, test de fermeture de l'aide (42501), note sur l'admin
  (il voit dans le fil les messages supprimés par leur expéditeur).
- Vu à l'écran (`pnpm voir --chrome`, base locale) : boîte du prof (message retiré par l'élève
  présent, « Conversation » seulement sur la question), boîte de l'élève, page d'un message
  (« Voir la conversation » présent ou absent comme attendu).

## Notes laissées (pas de cas réel, non inscrites)

- L'expéditeur qui a supprimé son message l'ouvre encore par son adresse (`get_message_details`),
  comme avant : c'est son message.
- Le compteur « Messages non lus » de la messagerie ne se charge qu'après l'ouverture d'un
  message (aucun appel à l'arrivée) : 0 affiché alors que la base en compte 3. Déjà sur `main`.
