# Lot d'écarts `evaluations` : D22, D23

## Reprendre ici

_Mis à jour le 2026-12-05, à l'ouverture de la PR._

- **État** : D22 et D23 codés, revus (`code-reviewer` + `security-auditor` sans bloquant), points de
  revue (a)-(f) corrigés (§ « Corrections après revue »). PR ouverte, `pnpm pr:merger` en fond.
- **Prochaine action** : PR mergée → avant `db:migrate` : `migration list --linked` (rien d'autre en
  attente), plus les lectures prod de l'audit (fonctions qui appellent `student_can_read_evaluation`,
  policies sur `student_can_read_*`, nombre d'évaluations par statut ; MCP lecture seule) →
  `db:migrate` → barrer D22, D23 → clore le lot.
- **En attente de David** : rien (phase 0 validée le 2026-12-05).
- **Pièges en cours** : base LOCALE déjà migrée ; écart L147 (RPC sans filtre des membres archivés)
  au registre, hors de ce lot.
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

## Corrections après revue (2026-12-05)

Chaque test vu rouge sans le code, vert avec.

- (a) `submitEvaluationAttempt` relit le statut sous RLS (`assertStillPublished`) : archivé → 403,
  rien d'écrit, la copie reste ouverte et s'envoie si le prof désarchive
  (`evaluation-notee-serveur.test.ts`, 2 tests ; 52/52 verts).
- (b) Suivi d'un élève : `StudentEvaluation.archived` ; un archivé non rendu affiche « Non rendu,
  contrôle archivé » au lieu de « date limite passée ».
- (c) Action `publish` filtrée sur `draft`.
- (d) Le finding se trompait de cause : la fonction SQL des classes rend toutes les classes actives
  au prof comme à l'admin, et chargement comme action lisaient le même mode test. Le 400 n'arrivait
  donc pas. Vrai défaut : l'admin voyait et nommait les élèves de SON mode test. Les deux lisent
  maintenant le mode du propriétaire (`evaluation.created_by` ; l'admin lit toutes les préférences
  sous RLS).
- (e) `setEvaluationStatus` : statut changé entre-temps → déjà celui voulu = succès sans écriture,
  sinon 409 « recharge la page » ; invisible → 404.
- (f) En-tête de la migration et `evaluations.md` : un élève nommé sorti de sa classe garde le
  contrôle (comme avant au publié).
