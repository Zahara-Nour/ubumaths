---
title: Lot d'écarts libelles-prof — journal
date: 2026-12-19
status: phase 0 envoyée à David, rien codé
---

# Lot `libelles-prof`

## Reprendre ici

- **État** : les 7 écarts (V289, V303, V304, V321, V324, V329, V333) vérifiés le 2026-12-19 : tous encore présents dans le code. Phase 0 envoyée à David, rien codé.
- **Prochaine action** : attendre les réponses aux choix de libellés (§ Phase 0), puis corriger, une seule PR.
- **En attente de David** : les questions 1 à 6 de la phase 0.
- **Pièges** : `lore.nav.dashboard` (« Mon Cabinet ») et `lore.entities.class` (« Bataillon ») sont partagés avec l'élève : ne changer que les usages prof/admin. `src/lib/config/__tests__/dashboard-nav.test.ts` asserte les libellés anglais de la nav admin (l. 161) : le mettre à jour avec.
- **Worktree** : `../ubumaths-wt-ecarts-libelles-prof`, branche `fix/ecarts-libelles-prof`.

## Vérification des écarts (2026-12-19)

| Écart | Où                                                                                                      | Constat |
| ----- | ------------------------------------------------------------------------------------------------------- | ------- |
| V289  | `StudentProgressTable.svelte`, `dashboard-nav.ts`, `student/cahier-texte/+page.svelte`, cours           | présent |
| V303  | `dashboard-nav.ts` (admin), `TeacherDashboard.svelte`, `AdminDashboard.svelte`, `TestModeToggle.svelte` | présent |
| V304  | `teacher/moderation/+layout.svelte` l. 33-34, `MessageReportsTable.svelte` l. 209                       | présent |
| V321  | `BugReportCard.svelte` l. 108, `admin/errors/+page.svelte`                                              | présent |
| V324  | `ExerciseForm.svelte`, `ExerciseVisibilityFields.svelte`                                                | présent |
| V329  | `admin/cron/+page.svelte`                                                                               | présent |
| V333  | `teacher/students/[studentId]/journal/+page.svelte` l. 117, 131                                         | présent |

## Phase 0

Accents manquants : corrigés sans question. Questions posées à David pour les choix de mots (voir la
conversation du 2026-12-19) ; réponses à reporter ici.
