---
title: Lot d'écarts exercices-3
date: 2026-12-19
status: en cours
---

## Reprendre ici

_Mis à jour le 2026-12-19, L222 et L223 codés._

- **État** : L222 (migration `20261219162725`, recherche sans accents) et L223 (migration
  `20261219162941`, déclencheur) codés, tests d'intégration rouges puis verts. L225 : rangé dans
  « Suspendus » (décision de David), à écrire dans `ecarts-lots.md` à la clôture.
- **Prochaine action** : revues (`code-reviewer` + `security-auditor`), rendu de la recherche à
  l'écran, PR ; au merge, `db:migrate` (2 migrations additives).
- **En attente de David** : rien.
- **Pièges** : pile de test partagée (exit 2 = attendre).
- **Worktree / branche** : `ubumaths-wt-ecarts-exercices-3` · `fix/ecarts-exercices-3`.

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
