---
title: Lot d'écarts conformite-purges
date: 2026-12-21
status: en cours
---

# Lot d'écarts `conformite-purges`

## Reprendre ici

- **État** : branche prête, revues faites (aucun bloquant) et traitées ; PR ouverte, merge
  après la fin du `deploy:prod` en cours. L235 (reste de L218, revue) inscrit au registre et à
  « Attend David » dans le dépôt principal, commit pas encore poussé (deploy en cours).
- **Prochaine action** : pousser le commit L235 sur `main`, merger la PR au vert, puis
  `db:migrate` depuis le dépôt principal (additive ; 4 index sur `audit_logs` : verrou d'écriture
  le temps de la construction, taille prod non mesurée, vacances scolaires = moment calme).
- **En attente de David** : rien. L217 A (TS) et L218 (1) (route) n'agissent qu'après le
  prochain `deploy:prod`.
- **Pièges** : `admin-suppression-eleve` (PR ouverte, en pause) déplace la route de suppression
  dans `src/lib/server/account-deletion.ts` : son rebase devra garder le second appel de
  `minimize_account_audit_logs` après `deleteUser` (et le faire aussi pour la suppression par
  l'admin).
- **Worktree** : `../ubumaths-wt-ecarts-conformite-purges`, branche `fix/ecarts-conformite-purges`.

## Phase 0 (validée par David le 2026-12-21, « je te suis »)

- L217 : A + B. A restreint ensuite (fait signalé à David) : une suppression `failed` qui
  nomme des fichiers vient d'un `deleteUser` en échec, le compte VIT encore ; la tâche ne la
  reprend que quand le compte n'existe plus. B : IP et navigateur vidés au-delà d'un an.
- L218 : second vidage après `deleteUser` ; `status_changed_by` remis à NULL par
  `delete_user_account`, lignes d'audit de ces profils qui le nomment vidées.
- L219 : `partial` dans `run_cleanup_all` ; effacement d'élèves en échec reste `failed`.
- L220 : index, même résultat.
- Question d'accès : personne ne gagne d'accès ; l'admin perd IP/navigateur des traces de plus
  d'un an et les valeurs des deux restes de L218.

## Journal

### 2026-12-21

- Session ouverte par `pnpm ecarts lancer` (lot réservé, worktree créé).
- L217 vrai : `src/lib/server/deleted-account-files.ts:112` ne reprend que `status = 'completed'` ;
  `cleanup_account_deletion_audit` (`20261218235423`) garde sans limite une ligne dont
  `cleanup_result` nomme des fichiers et `storage_removed_at` est nul.
- L218 vrai : `delete_user_account` vide les lignes d'audit à son appel ; rien après
  `auth.admin.deleteUser` (`src/routes/api/account/delete/+server.ts`).
- L219 vrai : `run_cleanup_all` (`20261219155650_polonais_effacement_nocturne.sql:157`) écrit
  encore `'success'  -- Partial success = success`.
- L220 vrai : balayage de toute `audit_logs` dans `delete_user_account`, sans index.
- Code : `minimize_account_audit_logs` (serveur seul) extrait de `delete_user_account` ;
  route : second appel après `deleteUser`, non bloquant ; cron : `in(status, completed|failed)`,
  compte lu dans `profiles`, compteur `kept`.
- Reste connu, écrit dans `rgpd.md` : une modification de `student_exercise_mastery` par l'élève
  entre les deux appels n'est pas vidée (seul `record_id` la rattache, la ligne part en cascade).
- Revues : `code-reviewer` (balayage affamé par les `failed` gardés → deux lectures ; test
  d'ordre ; limites dites) ; `security-auditor` (aucun accès gagné ; trace reprise anonymisée ;
  reste L218 → L235 ; verrou des index à noter au `db:migrate`).
