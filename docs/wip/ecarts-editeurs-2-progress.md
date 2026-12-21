# Lot d'écarts `editeurs-2`

## Reprendre ici

- **État** : lot pris (2026-12-21, par `pnpm ecarts lancer`). Écarts V342 et L232 vérifiés : tous deux encore là.
- **Prochaine action** : réponse de David à la phase 0 de V342 et L232, puis tests rouges, correctif, PR.
- **En attente de David** : phase 0 (ci-dessous).
- **Pièges** : `ExerciseForm.svelte` lit `solution_md` à trois endroits (l. 169, 383, 476), pas seulement dans `countExistingImages`.
- **Worktree** : `../ubumaths-wt-ecarts-editeurs-2`, branche `fix/ecarts-editeurs-2`.

## Écarts du lot

- **V342** : un « @ » isolé s'affiche au-dessus de « Aperçu de la question »
  (`src/lib/components/QuestionPreview.svelte:181`, `@ <Card.Root>`). Vérifié : encore là.
- **L232** : l'éditeur d'un exercice répond 500 quand une variation n'a pas de `solution_md`
  (`countExistingImages`, `src/lib/components/exercises/ExerciseForm.svelte:169`). Vérifié : encore là ;
  `solution_md.trim()` aux lignes 383 et 476 casserait de même.

## Phase 0 (proposée le 2026-12-21)

- **V342** — nominal : l'aperçu d'une question s'ouvre sans aucun « @ » au-dessus du titre « Aperçu
  de la question ». Rien d'autre ne change.
- **L232** — nominal : un exercice dont une version n'a pas de correction s'ouvre dans l'éditeur
  comme les autres ; l'onglet « Correction » de cette version est vide. Exemple : une version
  « guidée » enregistrée avec seulement un énoncé. Limite : à l'enregistrement, le message
  « La solution du niveau de guidage 1 est requise » s'affiche, comme pour une correction vide. Erreur : aucune page 500.
