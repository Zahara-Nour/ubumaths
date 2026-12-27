---
title: Lot d'écarts mathast-accents (L278)
date: 2026-12-27
status: en cours
---

# Lot d'écarts `mathast-accents`

## Reprendre ici

_Mis à jour le 2026-12-27._

- **État** : accents remis dans les textes de `src/lib/mathAST`, tests adaptés, PR à merger
- **Prochaine action** : merger la PR, puis clore L278 et le lot
- **En attente de David** : rien
- **Pièges** : ne pas accentuer les clés internes (`'zeros'`, alias `etude`), ni les commandes de saisie
- **Worktree / branche** : `../ubumaths-wt-ecarts-mathast-accents`, `fix/ecarts-mathast-accents`

## L278

- Textes repris : solveur (étapes, refus), limites, variations, signes, matrices, aide et erreurs de
  `pnpm math`, erreurs de domaine. Libellés seulement, aucune logique.
- Aucun code ne compare ces textes. Les tests `not.toContain('Zeros : aucun')` et semblables ont été
  adaptés aussi : ils seraient restés verts sans plus rien vérifier.
- Au passage : « deux complexes conjugués » (et non « conjuguées »).
- Gardés sans accent : clés internes, alias de commandes (`etude`), textes anglais, commentaires qui
  racontent une ancienne mesure.
