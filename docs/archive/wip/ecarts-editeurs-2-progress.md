# Lot d'écarts `editeurs-2`

## Reprendre ici

- **État** : lot fini. PR #4409 mergée le 2026-12-21 ; V342 et L232 barrés au registre ; journal archivé.
- **Prochaine action** : aucune.
- **En attente de David** : rien.

## Écarts du lot

- **V342** : un « @ » isolé s'affiche au-dessus de « Aperçu de la question »
  (`src/lib/components/QuestionPreview.svelte:181`, `@ <Card.Root>`). Vérifié : encore là.
- **L232** : l'éditeur d'un exercice répond 500 quand une variation n'a pas de `solution_md`
  (`countExistingImages`, `src/lib/components/exercises/ExerciseForm.svelte:169`). Vérifié : encore là ;
  `solution_md.trim()` aux lignes 383 et 476 casserait de même.

## Phase 0 (proposée et validée par David le 2026-12-21)

- **V342** — nominal : l'aperçu d'une question s'ouvre sans aucun « @ » au-dessus du titre « Aperçu
  de la question ». Rien d'autre ne change.
- **L232** — nominal : un exercice dont une version n'a pas de correction s'ouvre dans l'éditeur
  comme les autres ; l'onglet « Correction » de cette version est vide. Exemple : une version
  « guidée » enregistrée avec seulement un énoncé. Limite : à l'enregistrement, le message
  « La solution du niveau de guidage 1 est requise » s'affiche, comme pour une correction vide. Erreur : aucune page 500.

## Fait

- V342 : « @ » retiré (`QuestionPreview.svelte`) ; test `V342` dans `QuestionPreview.svelte.test.ts`.
- L232 : `solution_md` absent lu `''` à l'initialisation de `variations` (`ExerciseForm.svelte`) ;
  test `ExerciseForm.svelte.test.ts` (rouge sans le correctif : `reading 'match'`).
- Rendu : `pnpm voir /dashboard/admin/questions/create --compte admin --ordi`, aucun « @ ».
- Revue : cause corrigée (ci-dessus). Prod non interrogée (MCP Supabase non authentifié) : on
  ne sait pas si de telles lignes existent ; le correctif protège l'éditeur dans tous les cas. Les
  schémas de réponse de `api/exercises` (l. 84, 142) refuseraient aussi une telle ligne : cas voisin
  sans cas réel, non inscrit (règle 5).
