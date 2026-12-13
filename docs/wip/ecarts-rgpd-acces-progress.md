# Lot d'écarts `rgpd-acces`

## Reprendre ici

_Mis à jour le 2026-12-13, après #3987._

- **État** : #3987 (T41 + T42, migration `20261213112931`) mergée ; migration **pas encore jouée en prod**. Worktree retiré.
- **Prochaine action** : `db:migrate` de `20261213112931` (4 conditions réunies) — **bloqué** : 3 autres migrations d'autres sessions attendent aussi (`20261213113034` grand-prix, `20261213113114` et `20261213113603` questions) et `db:migrate` pousse tout ; attendre leur `db:migrate` ou l'accord de David pour `--include-all`. Avant : mesure prod (MCP sans jeton). Puis barrer T41 / T42 au registre, archiver ce journal.
- **En attente de David** : (1) jouer les 4 migrations ensemble ? (2) hors lot : un marquage automatique (onglet « Messages marqués », conversation à deux entre élèves) vaut-il un signalement pour T41 ? ; bouton « Supprimer » montré au prof sur un message d'admin (403) ; export RGPD sans les messages d'une conversation quittée.
- **Pièges en cours** : branche « à deux » des policies déjà morte (RLS de `conversation_participants`) ; UPDATE direct de `deleted_at` refusé à tous (policy SELECT).
- **Worktree / branche** : aucun.

## Seconde PR : T41 + T42 (2026-12-13)

- Mesure code (T41) : aucun écran ne lit une conversation à deux entre élèves pour le prof. Chat : `get_user_conversations` / `get_messages_paginated` (participant exigé) ; modération : fonctions `SECURITY DEFINER` (`get_flagged_messages_for_teacher`, `get_message_context_for_moderation`, `review_report`) ; pièces jointes, réactions, signalements : policies par participation. Seule `DELETE /api/moderation/messages/[id]` avait une branche « à deux », morte (message lu par le client du prof → 404) : retirée.
- Rouges sans migration : policy UPDATE (le prof marquait le message de l'admin), `soft_delete_message` (prof sur message d'admin ; auteur NULL : `NULL != uid` sautait la garde, tout compte supprimait). T41 : verts sans migration (branche morte), gardés comme verrou.
- `anon-preparation.test.ts` : empreintes des deux policies SELECT mises à jour.
- Revues : security-auditor sans finding bloquant ; code-reviewer signalait `anon` sur `soft_delete_message` (droit du schéma de base) — faux : `anon` n'a plus EXECUTE, test anon ajouté et vert. Hors lot, à signaler à David : `get_flagged_messages_for_teacher` rend au prof les messages **marqués automatiquement** d'une conversation à deux entre élèves (décision du 2026-11-25) — un marquage vaut-il un signalement pour T41 ? ; bouton « Supprimer » de `ChatMessageList` montré au prof sur un message d'admin (403, antérieur) ; dans `soft_delete_message`, l'admin ne supprime que dans un groupe qu'il a créé (plus étroit que « tout », inchangé) ; export RGPD (`account/export`) sans les messages d'une conversation quittée.
- Route : le prof non participant → 403 ; message sans auteur → 403 pour le prof (T42 « partout »).

## Revues et corrections (2026-12-13)

- T40 rouge réel trouvé : le prof lit tout profil `pending` (« Teachers can view pending users for approval ») et pouvait l'écrire ; test sur un admin en attente.
- L163 restait ouvert par une seconde policy d'insert qui recopiait l'ancienne règle (OU) : réécrite pour appeler la garde.
- security-auditor : réécriture de `message_id` d'un signalement par le prof contournait T39 → trigger ; « Message not found » révélait l'existence d'un message → même refus. Hors lot, inscrits : T41 (lecture directe des conversations), T42 (suppression dans les chats de classe).
- code-reviewer : docstring `studentHasAccess` corrigé ; en-tête « hors fiche » ; tests classe, update et insert du prof ajoutés.

## Vérification des écarts (2026-12-13)

- **T39** : `get_message_context_for_moderation` (baseline, jamais redéfinie ; seul `search_path` changé par `20261003210000`) ne teste que `is_teacher_or_admin()` et accepte tout identifiant de message. Seul appelant : `ReviewReportDialog.svelte` (message signalé), par `/api/moderation/messages/[id]/context`.
- **T40** : policy « Teachers and admins can update user status » (baseline) inchangée. Usage légitime du prof : approbation de comptes (`/api/admin/users/[id]/status`, statut, prénom, nom, école) et remise à zéro de la réponse d'âge de ses élèves (`teacher/consent`).
- **L163** : `student_has_exercise_access(uuid, uuid)` pas redéfinie depuis `20261003230000` (les migrations suivantes ne touchent que la version à un argument).
- **L174** : policy de lecture de `audit_logs` inchangée ; **aucun fichier de `src/` ne lit `audit_logs`** (grep du 2026-12-13) → question en miroir mesurée : aucune page du prof non admin ne le lit.

## Phase 0

Questions posées à David le 2026-12-13 (voir message de session).

### Décisions de David (2026-12-13, « je valide »)

1. **T39** : le contexte de modération ne se lit que pour un message **signalé** ; plafond de 50 dans la fonction. `review_report` : un prof ne supprime que des messages d'élèves ; l'admin supprime tout.
2. **T40** : un prof ne modifie que des profils d'**élèves** ; l'admin tout. Approuver un compte de prof = admin seul.
3. **L163** : `student_has_exercise_access(uuid, uuid)` suit la règle de la version à un argument (assignation posée par l'auteur, pas de `public`) ; vérifier en prod (lecture seule) qu'aucune assignation ne perd l'accès.
4. **L174** : `audit_logs` lisible par l'admin seul ; mesure faite, aucun lecteur dans `src/`.
