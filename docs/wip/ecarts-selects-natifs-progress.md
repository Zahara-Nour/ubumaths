# Lot d'écarts `selects-natifs` (L228)

## Reprendre ici

- **État** : 14 fichiers convertis (`MySelect` / `MyCheckbox`), garde eslint posée, `portalTo` ajouté à `MySelect` (dialog modal de l'organisation d'une école). PR ouverte, CI en cours.
- **Prochaine action** : PR verte → `pnpm pr:merger` ; puis barrer L228 au registre (`fait (#PR)` dans « Pris par »), archiver ce journal.
- **En attente de David** : rien.
- **Pièges** : `<dialog>` natif + `showModal()` → `portalTo={dialog}` (dialog en `$state`), sinon la liste s'ouvre sous le dialog. Dans le test unitaire, ouvrir la liste au clavier (au clic, le décor la fait naître sous le pointeur).
- **Worktree** : `../ubumaths-wt-ecarts-selects-natifs`, branche `fix/ecarts-selects-natifs`.

## Journal

- 2026-12-21 : lot ouvert. Lot traité sans phase 0 : c'est la règle 2 de `CLAUDE.md`, aucun comportement ne change hors l'aspect des contrôles.
- 2026-12-21 : conversion faite, vérifiée dans Chromium (tableau blanc/StylePanel, énigme, import/export, contenu exercices, deck SRS, notifications prof et admin, messages, Mode Test, admin classes, période de l'organisation). Revue `code-reviewer` : aucun défaut ; deux remarques prises (ligne entière cliquable, `<span>` au lieu de `<div>` dans un libellé). Hors lot, inscrits : M81 (`WhiteboardToolbar.svelte` mort), V351 (dialogs de l'organisation collés en haut à gauche).
