# Chantier `ecarts-blocs-traverser` — écart E127

## Reprendre ici

_Mis à jour le 2026-12-30._

- **État** : lot clos. E127 corrigé par #4873, mergée le 2026-12-30 ; ligne du registre ouverte jusqu'au `deploy:prod`.
- **Prochaine action** : aucune (barrer E127 après la mise en prod, dit dans `ecarts-lots.md`).
- **En attente de David** : `deploy:prod`, quand il veut.
- **Pièges** : aucun.
- **Worktree** : retiré au merge.

## Journal

### 2026-12-30 — E127

- Cause : `.traverser-grille` porte `container-type: inline-size`, donc sa largeur propre vaut 0 ;
  `width: 100%` d'un cadre réglé sur son contenu (fiche d'aide) donnait 0.
- Correctif : la grille est posée dans une piste `minmax(0, colonnes × 6,5rem)`. Pas de `width`
  fixe avec `max-width: 100%` : la grille imposerait sa largeur aux cadres étroits sur téléphone.
- Tests (`Traverser.svelte.test.ts`) : cadre réglé sur son contenu, cadre plus étroit que la
  grille ; rouges à 0 px avant le correctif.
