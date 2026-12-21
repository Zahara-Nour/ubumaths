# Lot d'écarts `selects-natifs` (L228)

## Reprendre ici

- **État** : lot pris le 2026-12-21 (par `pnpm ecarts lancer`). L228 vérifié : toujours vrai, 14 fichiers, ~30 éléments natifs.
- **Prochaine action** : convertir les 14 fichiers en `MySelect` / `MyCheckbox`, poser la garde eslint (`no-restricted-syntax` sur les `.svelte`), vérifier à l'écran, une PR.
- **En attente de David** : rien.
- **Pièges** : formulaires d'action (`name=…`) : `MySelect`/`MyCheckbox` passent `name` à Bits UI, qui rend un champ caché ; vérifier la valeur envoyée (`value="true"` des cases). Exclus de la garde : `ui/calendar/` (Shadcn), pages `/dev/`, tests.
- **Worktree** : `../ubumaths-wt-ecarts-selects-natifs`, branche `fix/ecarts-selects-natifs`.

## Journal

- 2026-12-21 : lot ouvert. Lot traité sans phase 0 : c'est la règle 2 de `CLAUDE.md`, aucun comportement ne change hors l'aspect des contrôles.
