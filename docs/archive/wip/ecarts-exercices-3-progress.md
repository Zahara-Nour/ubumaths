---
title: Lot d'écarts exercices-3
date: 2026-12-19
status: fini
---

## Reprendre ici

_Mis à jour le 2026-12-19, lot fini et archivé._

- **État** : #4302 mergée ; migrations `20261219162725` et `20261219162941` en prod
  (`db:migrate`, 2026-12-19, seules en attente). L223 clos (tout en base). L222 « en attente de
  David » jusqu'au `deploy:prod` (code de la recherche). L225 suspendu par David.
- **Prochaine action** : au `deploy:prod`, barrer L222 au registre.
- **En attente de David** : `deploy:prod`.
- **Worktree / branche** : aucun.

## Journal

### 2026-12-19 : vérification des écarts

- **L222** confirmé dans le code : `getExercises` et `getTeacherExercises`
  (`src/lib/server/exercises.ts`) passent l'expression `to_tsvector(…)` comme nom de colonne à
  `textSearch` ; PostgREST la refuse. Le champ dit « Titre ou source... ».
- **L223** confirmé : les policies d'écriture de `exercise_completions`
  (`20260912150000_archived_members_lose_exercise_access.sql`) ne contrôlent que `student_id` et
  l'accès à l'exercice, jamais `assignment_id`.
- **L225** : `view_count` n'est affiché nulle part (ni élève, ni prof) ; seul l'export RGPD le
  rend.

### 2026-12-19 : phase 0, décisions de David (« je suis tes recos »)

- **L222** : (a) titre ou source qui contient le texte, sans majuscules ni accents.
- **L223** : la base refuse une affectation d'un autre exercice ou qui ne vise pas l'élève ;
  contrôle seulement quand le rattachement change.
- **L225** : rangé dans « Suspendus » (`view_count` affiché nulle part).

### 2026-12-19 : L222 et L223

- **L222** : test `tests/integration/exercices-recherche.test.ts` rouge 6/6 (`42703`), vert après
  la colonne générée `exercises.search_text` (`search_fold`, translittération à la main comme
  `tag_slug` : `unaccent` n'est pas IMMUTABLE) et `ilike` (`searchTextPattern`, `%` `_` `\`
  échappés). Zod sur `?search=` ajouté dans la page de la banque et `/api/teacher/exercises`.
- **L223** : test `tests/integration/exercice-completion-affectation-visee.test.ts` rouge 3/6
  (les trois refus passaient), vert après le déclencheur SECURITY DEFINER
  `check_completion_assignment_targets_student`. V285, L193, art. 17, membres archivés verts ;
  la graine `db-seed-riche` ne rattache qu'à des affectations qui visent l'élève.

### 2026-12-19 : revues

- `code-reviewer` : `\p{Diacritic}` retirait `^` et `·` (« x^2 » cherché « x2 ») → marques
  combinantes seulement, test « x^2 ». Écart mineur gardé : `ý` replié en JS, pas en SQL.
- `security-auditor` : rien de bloquant ; contournement sans effet (changer `exercise_id` en
  gardant `assignment_id`) fermé : le déclencheur joue aussi sur `exercise_id`, `student_id`
  (test rouge avec l'ancienne version, vert ensuite). Déclencheur non déclaré dans
  `DECLENCHEURS_DEFINER_VERIFIES` : ce garde-fou exige une garde prof/admin, inapplicable à un
  déclencheur d'élève.
- Rendu : `pnpm voir …/contenu/exercices?search=equation --compte prof --ordi` : 24 Corvées
  (« Équation… », « Inéquations… »), 0 erreur de console.

### 2026-12-19 : merge et migrations

- #4302 mergée (CI verte). `supabase db push --dry-run` : seules les deux migrations du lot en
  attente ; `pnpm db:migrate` : appliquées. L223 clos au registre, L222 en attente du
  `deploy:prod`, L225 dans « Suspendus ».
