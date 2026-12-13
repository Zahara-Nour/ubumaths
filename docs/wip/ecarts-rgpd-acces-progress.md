# Lot d'écarts `rgpd-acces`

## Reprendre ici

_Mis à jour le 2026-12-13, ouverture du lot._

- **État** : 4 écarts vérifiés dans le code, tous encore vrais (T39, T40, L163, L174). Rien de codé.
- **Prochaine action** : réponses de David à la phase 0 (questions d'accès ci-dessous), puis tests d'intégration rouges, migration, revue `code-reviewer` + `security-auditor`.
- **En attente de David** : questions 1 à 3 de la phase 0 (L174 tranché le 2026-12-13).
- **Pièges en cours** : aucun.
- **Worktree / branche** : `../ubumaths-wt-ecarts-rgpd-acces` · `fix/ecarts-rgpd-acces`.

## Vérification des écarts (2026-12-13)

- **T39** : `get_message_context_for_moderation` (baseline, jamais redéfinie ; seul `search_path` changé par `20261003210000`) ne teste que `is_teacher_or_admin()` et accepte tout identifiant de message. Seul appelant : `ReviewReportDialog.svelte` (message signalé), par `/api/moderation/messages/[id]/context`.
- **T40** : policy « Teachers and admins can update user status » (baseline) inchangée. Usage légitime du prof : approbation de comptes (`/api/admin/users/[id]/status`, statut, prénom, nom, école) et remise à zéro de la réponse d'âge de ses élèves (`teacher/consent`).
- **L163** : `student_has_exercise_access(uuid, uuid)` pas redéfinie depuis `20261003230000` (les migrations suivantes ne touchent que la version à un argument).
- **L174** : policy de lecture de `audit_logs` inchangée ; **aucun fichier de `src/` ne lit `audit_logs`** (grep du 2026-12-13) → question en miroir mesurée : aucune page du prof non admin ne le lit.

## Phase 0

Questions posées à David le 2026-12-13 (voir message de session).
