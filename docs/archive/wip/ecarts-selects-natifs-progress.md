# Lot d'écarts `selects-natifs` (L228)

## Reprendre ici

- **État** : lot fini. PR #4405 mergée le 2026-12-21, L228 clos. Journal archivé.
- **Prochaine action** : aucune.
- **En attente de David** : rien.
- **Pièges** : `<dialog>` natif + `showModal()` → `MySelect` avec `portalTo={dialog}` (dialog en `$state`) ; documenté dans `docs/pratiques/composants-ui.md`.
- **Worktree** : retiré.

## Journal

- 2026-12-21 : lot ouvert. Lot traité sans phase 0 : c'est la règle 2 de `CLAUDE.md`, aucun comportement ne change hors l'aspect des contrôles.
- 2026-12-21 : conversion faite, vérifiée dans Chromium (tableau blanc/StylePanel, énigme, import/export, contenu exercices, deck SRS, notifications prof et admin, messages, Mode Test, admin classes, période de l'organisation). Revue `code-reviewer` : aucun défaut ; deux remarques prises (ligne entière cliquable, `<span>` au lieu de `<div>` dans un libellé). Hors lot, inscrits : M81 (`WhiteboardToolbar.svelte` mort), V351 (dialogs de l'organisation collés en haut à gauche).
- 2026-12-21 : PR #4405 mergée (CI verte), L228 barré. M81 et V351 inscrits au registre, à ranger.
