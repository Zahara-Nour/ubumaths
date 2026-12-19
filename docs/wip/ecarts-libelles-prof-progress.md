---
title: Lot d'écarts libelles-prof — journal
date: 2026-12-19
status: PR ouverte
---

# Lot `libelles-prof`

## Reprendre ici

- **État** : les 7 écarts corrigés dans une seule PR (branche `fix/ecarts-libelles-prof`). Tests, `check:incremental`, `types:cliquet`, garde de doc : verts ; `code-reviewer` (Sonnet) : rien de bloquant ; rendu vu avec `pnpm voir` (accueil prof, tâches planifiées, erreurs, modération, cahier de texte).
- **Prochaine action** : PR verte → merger, puis clore le lot (barrer V289 V303 V304 V321 V324 V329 V333 au registre, `fait (#PR, date)` dans `ecarts-lots.md`, archiver ce journal).
- **En attente de David** : rien.
- **Pièges** : `{#if}` suivi d'un saut de ligne mange l'espace devant le texte : mettre le tiret dans un gabarit (`{` - ${…}`}`), `{' - '}` est refusé par le lint. `VariationEditor.svelte` garde des textes sans accents (hors lot, cité dans `docs/systeme/exercices.md`).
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

## Fait (2026-12-19)

- V289 : tableau de progression accentué ; « Cahier de texte » partout ; page « Mes cours » ; espace rétabli entre la classe et son niveau (gabarit, trois pages du cahier).
- V303 : nav admin en français ; « Accueil » chez le prof et l'admin (test) ; « Mon Bataillon », « Actions rapides — », « Paquets de révision espacée », `MySelect` pour la classe ; « Tableau de bord de l'administrateur » ; mode test « élèves ».
- V304 : en-tête de la Modération accentué ; titre « Gestion » dans l'onglet ; colonne « Statut ».
- V321 : gravités par `BUG_REPORT_SEVERITY_LABELS` et par les libellés du filtre ; « Suivi des erreurs » ; « Navigateur (JS) ».
- V324 : formulaire d'exercice accentué (et messages d'erreur du slug, descriptions des cartes).
- V329 : page « Tâches planifiées » en français ; `cronJobLabel` (test `src/lib/config/__tests__/cron-jobs.test.ts`).
- V333 : journal d'un élève accentué.
- Doc : 10 docs de `docs/systeme/` remises d'accord.
