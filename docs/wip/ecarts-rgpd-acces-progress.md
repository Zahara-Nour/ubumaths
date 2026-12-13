# Lot d'écarts `rgpd-acces`

## Reprendre ici

_Mis à jour le 2026-12-13, après le `db:migrate` de #3979 et les décisions T41 / T42._

- **État** : #3979 mergée, migration `20261213092758` jouée en prod le 2026-12-13 (avec 20261213095016 et 20261213110924, accord de David, `--include-all`) ; mesure prod préalable : 0 assignation « public », 0 posée par un autre que l'auteur. T39, T40, L163, L174 barrés au registre.
- **Prochaine action** : seconde PR du chantier, T41 + T42 (worktree neuf `ubumaths-wt-ecarts-rgpd-acces-messages`, branche `fix/ecarts-rgpd-acces-messages`) : (1) T41 — mesurer d'abord quels écrans / requêtes du prof lisent des conversations à deux entre élèves (grep `from('messages')`, `get_messages_paginated`, onglet modération), puis resserrer « Users can view messages in their conversations » ; (2) T42 — rôle élève exigé dans « Teachers can delete messages in their class chats » et `soft_delete_message` ; tests rouges d'abord, revues code + sécurité. Puis archiver ce journal.
- **En attente de David** : rien. **Décisions de David (2026-12-13, « je suis tes recos »)** : T41 = le prof ne lit plus directement une conversation à deux entre élèves (seulement par un signalement, T39), garde les chats de groupe de ses classes, mesure d'abord ; T42 = le prof ne supprime qu'un message d'élève, partout ; `audit_logs` « own data » gardé (droit d'accès RGPD).
- **Pièges en cours** : aucun.
- **Worktree / branche** : aucun.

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
