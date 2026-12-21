# Lot d'écarts `libelles-prof-2`

## Reprendre ici

- **État** : lot pris le 2026-12-21 (session lancée par `pnpm ecarts lancer`). Écart : V337.
- **Prochaine action** : rétablir les accents des libellés des 11 fichiers relevés par V337
  (TagBadgeSelector, WorksheetAssignmentForm, cours, tournois de démineur, partage d'un exercice,
  fiches et modèles Typst), puis PR.
- **En attente de David** : rien (accents : choix évidents).
- **Pièges** : ne toucher que le texte affiché, jamais les identifiants (`detail`, `Active`…) ni
  les commentaires de code.
- **Worktree** : `../ubumaths-wt-ecarts-libelles-prof-2`, branche `fix/ecarts-libelles-prof-2`.

## Journal

- 2026-12-21 : V337 vérifié, toujours vrai (`Creez`, `gerez`, `demineur` présents). Les fichiers
  cités sont écrits sans accents d'un bout à l'autre : tout leur texte affiché est corrigé, pas
  seulement les mots relevés (même défaut, mêmes fichiers ; pas de chasse dans d'autres fichiers).
