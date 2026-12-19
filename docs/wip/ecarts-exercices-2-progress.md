---
title: Lot d'écarts exercices-2
date: 2026-12-19
status: en cours
---

# Lot d'écarts `exercices-2`

## Reprendre ici

_Mis à jour le 2026-12-19, ouverture du lot._

- **État** : lot pris (L193, V285, L198, V291, V292). Les cinq écarts sont vérifiés dans le code
  (L193, V285, L198 confirmés) ou à l'écran (V291, V292, voir le journal).
- **Prochaine action** : réponses de David aux phases 0 (V285, L198, V291, V292), puis tests
  rouges et corrections. L193 sans décision : migration (unicité) + upsert.
- **En attente de David** : phases 0 de V285, L198, V291, V292.
- **Pièges en cours** : L193 et V285 touchent `exercise_completions` (migration :
  `security-auditor`, tests d'intégration). Six lots en parallèle : `git pull` peut échouer
  (« Cannot rebase onto multiple branches », `FETCH_HEAD` écrit en même temps) ; `git fetch` suffit.
- **Worktree / branche** : `../ubumaths-wt-ecarts-exercices-2` · `fix/ecarts-exercices-2` ·
  serveur de dev sur 5176.

## Journal

### 2026-12-19 : vérification des écarts

- **L193** confirmé : `exercise_completions` n'a qu'une clé primaire `id`, aucune unicité
  (exercise_id, student_id) ; `markExerciseAsViewed` et `markExerciseAsComplete`
  (`src/lib/server/exercise-assignments.ts`) lisent puis insèrent.
- **V285** confirmé : `get_assignment_completion_stats` joint `ec.assignment_id = p_assignment_id`
  ; `markExerciseAsComplete` écrit toujours `assignment_id: null`, `markExerciseAsViewed` ne
  l'écrit qu'à la création et seulement si l'appelant le donne.
- **L198** confirmé : le déclencheur VF014 ne refuse que pour une fiche non brouillon et une
  version non « en préparation » ; ailleurs la cascade retire l'exercice de la fiche. La
  confirmation de la banque dit « Cette action est irréversible. », sans nommer de fiche.
- **V291** confirmé (`pnpm voir`, iPhone, élève fictif, exercice affecté) : « Marquer comme
  complété » sort de la carte à droite ; « Niveaux: 1_SPE » en code brut. La catégorie s'affiche
  « Application » (classe `capitalize` sur la valeur brute, `replace('_', ' ')`).
- **V292** confirmé (`pnpm voir --ordi`, prof) : colonne « Actions » coupée (seul l'œil se voit) ;
  « 459 Corvées trouvés » ; console `node_invalid_placement_ssr` (bouton dans le déclencheur
  d'infobulle).
- Prod non lue : le MCP Supabase demande un jeton. Doublons existants de (exercise_id,
  student_id) inconnus : question à David (phase 0 de L193).
