---
title: Lot d'écarts exercices-2
date: 2026-12-19
status: en cours
---

# Lot d'écarts `exercices-2`

## Reprendre ici

_Mis à jour le 2026-12-19, avant /clear (aucune PR encore)._

- **État** : V291, V292 (2a68189567) et V285 (86a24f9af0) corrigés sur la branche, poussés,
  PR non ouverte. V285 : test d'intégration rouge puis vert (4/4), `check:incremental` 0 erreur,
  tests unitaires voisins verts, `docs/systeme/exercices.md` à jour.
- **Prochaine action** : (1) V285 suite, tranchée : compter aussi un « terminé » posé AVANT
  l'affectation ; touche `get_assignment_completion_stats` (migration : compter par exercice +
  élève ciblé, plus seulement par `assignment_id`), question d'accès : aucun nouvel accès ; test
  d'intégration rouge d'abord. (2) L198 (a) : la confirmation de suppression de la banque nomme
  les fiches au brouillon / versions en préparation qui la contiennent. (3) L193 quand David
  aura donné le comptage. Puis revue `code-reviewer` + `security-auditor`, PR, `pr:merger`.
- **En attente de David** : L193, comptage des doublons en prod (0 → migration additive
  autonome ; sinon fusion = destructive, s'arrêter et montrer ce qui serait perdu).
- **Pièges en cours** : pile de test partagée (exit 2 = attendre). `git pull` du dépôt principal :
  « Cannot rebase onto multiple branches » quand six sessions fetchent ensemble ; `git fetch`
  suffit. `Doc-reportée:` ne vaut que pour une zone sans doc.
- **Worktree / branche** : `../ubumaths-wt-ecarts-exercices-2` · `fix/ecarts-exercices-2` ·
  serveur de dev à relancer sur 5176.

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

### 2026-12-19 : phase 0

David : « je suis tes propositions » (réponse aux propositions faites, pas aux questions ouvertes).

- **V285** validé : quand l'élève coche, son marquage est rattaché à l'affectation qui le
  concerne. Choix de Claude (sécurité) : le serveur la retrouve (`pickStudentAssignment`, comme
  la page), l'élève ne la donne pas ; la base accepte tout `assignment_id` sur sa propre ligne.
  **Ouvert** : un élève qui a fini l'exercice AVANT qu'il soit donné compte-t-il ? En attendant,
  rien ne change pour ces marquages anciens.
- **V291** validé : bouton sous le titre sur téléphone ; niveaux et catégorie en libellés.
- **V292** validé : colonne « Actions » visible (collée à droite, le reste défile) ; « trouvées » ;
  bouton d'infobulle sans bouton imbriqué.
- **L193** : **ouvert**, comptage des doublons en prod demandé à David avant la migration.
- **L198** : **ouvert**, (a) la confirmation nomme les fiches en préparation, ou (b) refus.

V291 et V292 corrigés et vus à l'écran (`pnpm voir`, iPhone élève ; ordi prof : 0 erreur de console).

### 2026-12-19 : V285 corrigé

Test `tests/integration/exercice-complete-compte-affectation.test.ts` rouge (3 cas sur 4, le prof
voyait 0), puis vert après `completeExerciseForStudent` (affectation retrouvée par le serveur) et
`markExerciseAsComplete(…, assignmentId)`.

### 2026-12-19 : décisions de David sur les questions ouvertes

Recommandations de Claude, David : « je te suis ».

- **V285** : un « terminé » posé avant l'affectation compte (l'élève voit déjà « ✓ Complété » et
  ne recocherait pas ; recliquer retire la coche). Sans limite à l'année scolaire (proposée en
  option seulement « si ça te gêne », non demandée).
- **L198** : (a), la confirmation nomme les fiches ; pas de refus.
- **L193** : rien à trancher sur le comportement ; le comptage en prod manque toujours.
