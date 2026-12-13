# Lot d'écarts `rgpd-acces`

## Reprendre ici

_Mis à jour le 2026-12-13, revues faites, PR à ouvrir._

- **État** : migration `20261213092758` complète (T39 + trigger `guard_message_report_immutable`, refus unique ; T40 ; L163 + policy d'insert élève réécrite ; L174). Intégration : 23 tests verts avec la migration, 10 rouges sans (un par restriction) ; suites voisines vertes (modération 81, exercices 625). `check:incremental`, `types:cliquet`, `docs:check-a-jour` verts. `code-reviewer` et `security-auditor` : aucun bloquant.
- **Prochaine action** : PR, CI, `pr:merger` ; puis `db:migrate` si la mesure prod est faite.
- **En attente de David** : (1) mesure prod en lecture des `exercise_assignments` « public » ou posées par un autre que l'auteur (MCP « Unauthorized ») avant `db:migrate` ; (2) T41 et T42 (registre) : questions d'accès sur la lecture des conversations par le prof et la suppression dans les chats de classe ; (3) à confirmer : le prof lit les lignes d'`audit_logs` de ses propres actions (« own data »).
- **Pièges en cours** : pile de test partagée (exit 2 = attendre) ; preuve rouge = vider la migration puis la rétablir depuis une copie ; un second prof est refusé par l'invariant mono-professeur (le cas rouge T40 passe par un admin « pending »).
- **Worktree / branche** : `../ubumaths-wt-ecarts-rgpd-acces` · `fix/ecarts-rgpd-acces`.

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
