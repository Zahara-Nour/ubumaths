# Lot d'écarts `rgpd-acces`

## Reprendre ici

_Mis à jour le 2026-12-13, après #3979 (mergée)._

- **État** : #3979 mergée (T39, T40, L163, L174 + trigger de signalement). Migration `20261213092758` **pas encore jouée en prod**. Worktree retiré.
- **Prochaine action** : `pnpm db:migrate` depuis le dépôt principal (après `migration list --linked` : une seule en attente), une fois la mesure prod faite ; puis barrer T39, T40, L163, L174 au registre (#3979) et archiver le journal.
- **En attente de David** : mesure prod en lecture (MCP « Unauthorized ») : `select count(*) filter (where ea.assigned_to_type = 'public'), count(*) filter (where ea.assigned_to_type <> 'public' and ea.assigned_by is distinct from e.created_by) from exercise_assignments ea join exercises e on e.id = ea.exercise_id where ea.is_active;` ; T41 et T42 (questions d'accès, registre) ; confirmer que le prof garde la lecture de ses propres lignes d'`audit_logs`.
- **Pièges en cours** : `db:migrate` pousse TOUTES les migrations en attente.
- **Worktree / branche** : aucun (dépôt principal).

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
