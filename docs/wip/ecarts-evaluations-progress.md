# Lot d'écarts `evaluations` : D22, D23

## Reprendre ici

_Mis à jour le 2026-12-05, avant l'ouverture de la PR (aucune PR encore)._

- **État** : D22 et D23 codés, testés (rouges sans le code), vus à l'écran, commités et poussés sur la
  branche. `code-reviewer` : aucun bloquant, 3 mineurs à traiter (ci-dessous). `security-auditor` :
  lancé mais son résultat est perdu au `/clear`, **à relancer**.
- **Prochaine action** : (1) traiter les 3 mineurs ; (2) relancer `security-auditor` (Opus) sur
  `git diff origin/main...HEAD` ; (3) ouvrir la PR (commit avec `Doc-inchangée: questions.md, la
correction ne change pas`) → CI verte → `pnpm pr:merger` → `db:migrate` (`migration list --linked`
  avant ; 4 conditions réunies si l'audit n'a pas de bloquant) → barrer D22, D23 → clore le lot.
- **Mineurs de la revue** : (a) `src/lib/server/stats/student-follow-up.ts` ~393-407
  (`getStudentEvaluations`, suivi d'un élève côté prof) : un archivé non composé y paraît « expiré »,
  et le commentaire dit « contrôles publiés » → décider (filtrer ou libellé « Archivé ») ; (b) action
  `publish` sans `from: 'draft'` ; (c) 404 « Contrôle introuvable » quand le statut attendu ne va pas
  (deux onglets) → message plus juste.
- **En attente de David** : rien (phase 0 validée le 2026-12-05).
- **Pièges en cours** : base LOCALE déjà migrée (`db:a-jour` fait) ; serveur de dev arrêté ; écart
  L147 (RPC sans filtre des membres archivés) inscrit au registre, hors de ce lot.
- **Worktree / branche** : `../ubumaths-wt-ecarts-evaluations` · `fix/ecarts-evaluations`.

## Constat (2026-12-05)

- **D22** : `setEvaluationStatus` savait écrire `archived`, mais seule l'action `publish` l'appelait.
  La carte (`EvaluationCard.svelte`) n'avait de boutons que pour `draft` et `published` : un contrôle
  archivé n'avait plus aucun bouton, pas même « Résultats ». Un contrôle archivé disparaissait pour
  l'élève, note comprise (`student_can_read_evaluation` exigeait `published`).
- **D23** : la base et `assignEvaluation` savaient déjà donner un contrôle à un élève
  (`evaluation_assignments.student_id`, policy `evaluation_assignments_insert_owner`). Seuls
  manquaient le choix des élèves à l'écran et l'action `assign`, qui ne lisait que `class_ids`.

## Phase 0 : décisions de David (2026-12-05, « je valide tes propositions »)

1. Archivé : l'élève **garde** le contrôle et sa note, sans pouvoir le commencer ni le refaire
   (migration : lecture élève `published` ou `archived`). Question d'accès : l'élève destinataire
   relit ce qu'il lisait avant l'archivage ; personne ne gagne d'autre accès.
2. Le prof garde « Résultats » sur un archivé ; bouton « Désarchiver ».
3. On n'archive qu'un contrôle publié.
4. Élèves hors-classe : non proposés (pas de seconde migration).
5. D23 : élèves des classes du prof, rangés par classe ; un élève qui a déjà le contrôle par sa classe
   n'est pas ajouté, et l'écran le dit.

## Fait (2026-12-05)

- Migration `20261205072436_controle_archive_lisible_eleve.sql` (fonction + policy élargies,
  rollback en commentaire) ; `tests/integration/evaluation-archivee-eleve.test.ts` : 2 rouges sans
  la migration, 6 verts avec ; `series-evaluations` et `acces-evaluation-eleve-archive` verts.
- Serveur : `setEvaluationStatus(…, from)`, actions `archive` / `unarchive`, 403 « archivé » dans
  `resolveAssignmentAccess`, `getStudentAssignments` garde les archivés, `getAssignableClasses`,
  `planStudentAssignments`, `assignTargetsFieldSchema` (classes et/ou élèves).
- Écran : carte (Archiver, Résultats + Désarchiver, « Archivé » côté élève), page « Assigner » (bloc
  « Des Galopins précis »). Vus par `pnpm voir` (prof : liste et page Assigner ; élève : contrôle
  archivé non composé), 0 erreur de console.
- Limite connue : une tentative déjà ouverte au moment de l'archivage peut encore être envoyée
  (`submitEvaluationAttempt` ne lit pas le statut, comme avant) ; on ne peut plus la reprendre.
