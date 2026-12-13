# Lot d'écarts `rgpd-acces`

## Reprendre ici

_Mis à jour le 2026-12-13, phase 0 validée, migration et tests écrits (pas de PR)._

- **État** : migration `20261213092758_ecarts_rgpd_acces.sql` écrite (T39, T40, L163, L174) ; tests `tests/integration/ecarts-rgpd-acces.test.ts` ; route `api/admin/users/[id]/status` (403 hors élève + `.select()` du update) et ses tests unitaires (9 verts) ; liste blanche DEFINER et 6 docs système à jour (garde `docs:check-a-jour` passée au pre-push). Preuve rouge (migration vidée) : 8 rouges sur 16, attendus pour T39, L163, L174.
- **Prochaine action** : (1) **T40 reste vert SANS la migration** : le prof ne voit sans doute pas la ligne de l'admin (lecture `profiles`), donc l'update rend 0 ligne de toute façon ; mesurer ce que le prof voit (`select` du profil admin par le client prof), trouver le cas rouge réel ou écrire au registre que T40 n'est pas atteignable aujourd'hui (la policy reste resserrée) ; (2) le test L174 compte désormais sa seule ligne (corrigé après la preuve rouge) ; (3) relancer la suite AVEC la migration (verte attendue) ; (4) `check:incremental`, `types:cliquet`, `docs:check-a-jour --depuis origin/main` ; (5) `code-reviewer` + `security-auditor` ; (6) PR, CI, `pr:merger`.
- **En attente de David** : rien. Avant `db:migrate` : mesure en prod (lecture seule) des `exercise_assignments` (`public` ou posées par un autre que l'auteur) — le MCP Supabase a répondu « Unauthorized » le 2026-12-13.
- **Pièges en cours** : pile de test partagée (verrou, exit 2 = attendre) ; la preuve rouge se fait en vidant le fichier de migration (empreinte) puis en le rétablissant depuis une copie (`mv`/`rm` sont dans la liste `ask`).
- **Worktree / branche** : `../ubumaths-wt-ecarts-rgpd-acces` · `fix/ecarts-rgpd-acces`.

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
