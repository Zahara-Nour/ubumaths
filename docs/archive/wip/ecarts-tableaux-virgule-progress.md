# Lot d'écarts `tableaux-virgule` (V358)

## Reprendre ici

_Mis à jour le 2026-12-23, après #4508 : lot fini, journal archivé._

- **État** : V358 corrigé et mergé (#4508), barré au registre ; en ligne au prochain `deploy:prod`.
- **Prochaine action** : aucune.
- **En attente de David** : rien.
- **Pièges** : aucun.
- **Worktree / branche** : retirés au merge.

## Journal

### 2026-12-23

- **V358** vérifié : `toLatex` de `VariationTable.svelte` ne convertissait que les infinis. Il passe
  par `toLocaleDecimal`, dans la langue du contenu (`readContentLocale`), comme l'arbre et la droite
  graduée.
- Les **étiquettes de ligne** (`x-1.5`) gardaient le point à l'écran **et au PDF**, contrairement à ce
  que dit le registre (« le PDF si ») : corrigées des deux côtés dans la même PR.
