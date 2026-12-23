# Lot d'écarts `tableaux-virgule` (V358)

## Reprendre ici

_Mis à jour le 2026-12-23._

- **État** : V358 corrigé sur la branche, tests rouges puis verts.
- **Prochaine action** : PR, CI, merge, puis clore V358 au registre et archiver ce journal.
- **En attente de David** : rien.
- **Pièges** : aucun.
- **Worktree / branche** : `../ubumaths-wt-ecarts-tableaux-virgule`, `fix/ecarts-tableaux-virgule`.

## Journal

### 2026-12-23

- **V358** vérifié : `toLatex` de `VariationTable.svelte` ne convertissait que les infinis. Il passe
  par `toLocaleDecimal`, dans la langue du contenu (`readContentLocale`), comme l'arbre et la droite
  graduée.
- Les **étiquettes de ligne** (`x-1.5`) gardaient le point à l'écran **et au PDF**, contrairement à ce
  que dit le registre (« le PDF si ») : corrigées des deux côtés dans la même PR.
