# Lot ecarts-fiches-variables-2 — retirer deux anciens champs vides (L247)

## Reprendre ici

_Mis à jour le 2026-12-24 : phase 0 écrite, rien codé._

- **État** : écart vérifié, toujours vrai. Les deux champs sont vides en prod.
- **Prochaine action** : au oui de David, PR 1 (code).
- **En attente de David** : la phase 0 ci-dessous, retrait de la colonne compris.
- **Pièges** : la PR #4563 (`annales-bac` 9b) retire d'autres colonnes d'`exercises` et supprime
  `get_exercise_by_share_token` : écrire la migration de la PR 2 après son merge et sa migration.
- **Worktree** : `ubumaths-wt-ecarts-fiches-variables-2` (branche `fix/ecarts-fiches-variables-2`).

## Mesures (prod, lecture seule, 2026-12-24)

- `exercises.variables` : 947 exercices, tous à `[]`.
- `worksheet_exercises.variant_config` : 573 lignes, toutes à `{}` ; aucun `parameter_overrides`.
- Exercices à valeurs tirées (`shared.variables`, `variations[].variables`) : 0.

## Constat (lecture du code et des fonctions de la prod)

- `exercises.variables` : le tirage ne la lit pas. L'écrivent encore `createExercise` / `updateExercise`
  (`src/lib/server/exercises.ts`), l'API par `validation/exercises.ts`, et la sauvegarde (`exercise-backup.ts`).
- Fonctions de la base qui la lisent : `get_student_exercises`, `get_shared_exercise`,
  `get_exercise_by_share_token` (retirée par #4563), `worksheet_reader_payload`, `is_exercise_parameterized`
  (aucun appel dans `src`).
- Trois écrans la lisent pour annoncer des valeurs tirées : bouton « Régénérer »
  (`exercice/[slug]/+page.svelte`), « Paramétrable » (`ExerciseSelector.svelte`, `ExercisePreview.svelte`).
  Pour un exercice au format actuel, ils n'afficheraient donc rien. `isParameterized` lit les bons champs.
- `parameter_overrides` : seulement le type (`types/worksheets.ts`) et le schéma (`validation/worksheets.ts`).
  C'est une clé d'un `jsonb` : aucune migration nécessaire.

## Question d'accès

- **Qui pourra lire de plus** : personne.
- **Qui ne pourra plus lire** : tout le monde, l'ancien champ, vide partout.

## Comportements proposés (à valider par David)

- **B1** L'API n'enregistre plus aucun des deux champs.
- **B2** Exercice sans valeurs tirées (tous aujourd'hui) : rien ne change à l'écran ni sur le PDF.
- **B3** Futur exercice à valeurs tirées : « Régénérer » et « Paramétrable » s'affichent, lus au bon endroit.
- **B4** Ancienne sauvegarde qui contient `variables` : la restauration marche, le champ est ignoré.

## Découpage proposé

1. **PR 1, code** : plus aucune lecture ni écriture des deux champs. Tests d'abord.
2. `deploy:prod` (à la demande de David).
3. **PR 2, migration destructive** : fonctions sans `variables`, puis `drop column exercises.variables`. Recompter
   avant ; usages à zéro, grep collé dans le message ; tests d'intégration.

Revue des deux PR : `code-reviewer` + `security-auditor`.
