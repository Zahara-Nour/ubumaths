---
title: Lot d'écarts libelles-prof — journal
date: 2026-12-19
status: phase 0 validée, corrections en cours
---

# Lot `libelles-prof`

## Reprendre ici

- **État** : les 7 écarts (V289, V303, V304, V321, V324, V329, V333) vérifiés le 2026-12-19 : tous encore présents dans le code. Phase 0 validée par David (2026-12-19), corrections en cours.
- **Prochaine action** : corriger selon § Phase 0, une seule PR.
- **En attente de David** : rien.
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

Accents manquants : corrigés sans question. Choix de mots **validés par David le 2026-12-19** (« je valide ») :

1. « Cahier de texte » partout (menu, titres, carnet).
2. Page des cours du prof : « Mes cours » (au lieu de « Gestion des cours »).
3. Première entrée du menu : « Accueil » chez le prof et l'admin ; « Mon Cabinet » reste chez l'élève.
4. Accueil du prof : « Mon Bataillon », « Actions rapides — Galopins », « Paquets de révision espacée », « Affichage : élèves réels / de test », liste des classes en `MySelect`.
5. Admin : menu Écoles, Utilisateurs, Cartes VIP, Signalements de bugs, Tâches planifiées, Débogage, Réglages ; « Tableau de bord de l'administrateur », « Suivi des erreurs », « Tâches planifiées », « Rafraîchir toutes les 2 min », « La tâche sera lancée », gravités Haute / Moyenne / Faible et Avertissement / Erreur, « Navigateur (JS) ».
6. Noms des tâches planifiées : table de libellés en français (choix a).
