---
title: Lot d'écarts mathast-morceaux
date: 2026-12-26
status: corrigé et relu, PR à merger
---

# Lot d'écarts `mathast-morceaux`

## Reprendre ici

_Mis à jour le 2026-12-26._

- **État** : V313 corrigé, relu (Opus), vérifié à l'écran. PR ouverte depuis `fix/ecarts-mathast-morceaux`.
- **Prochaine action** : merger la PR une fois la CI verte, puis clore le lot (registre, `ecarts-lots.md`, archivage de ce journal).
- **En attente de David** : rien.
- **Pièges** : `restrictAnalysis` filtre après le cache ; ne pas remplacer par le balayage numérique (il invente un zéro et deux extremums au saut).
- **Worktree** : `../ubumaths-wt-ecarts-mathast-morceaux`, branche `fix/ecarts-mathast-morceaux`.

## Vérification de V313 (2026-12-26)

Vrai. La vue Graphe pose `.solve { x^2-1 si x<2, 5-x } = 0 dans ]-10.01 ; 10.01[` et la ligne
`.variations` pareille : `PARSE_ERROR` (« Il manque « } » »), donc aucun point
(`registry-questions.ts`, `askRegistry`). Les intersections passent par la même ligne (`registryLine`).

Le balayage numérique (`findRoots`, `findExtrema`) ne peut pas servir de repli :

| Fonction               | Zéros du balayage            | Extremums du balayage          |
| ---------------------- | ---------------------------- | ------------------------------ |
| `x²−1` si x < 2, `5−x` | −1, 1, 5 (justes)            | max en 2 ; min (0 ; −1) manqué |
| `−x` si x < 0, `x`     | 0                            | min en 0 manqué                |
| `x+1` si x < 0, `x−3`  | −1, 3, et **0, faux** (saut) | max et min collés au saut      |

## Phase 0 proposée à David (2026-12-26)

1. **Zéros** : ceux de chaque morceau, gardés seulement s'ils sont dans ce morceau, exacts.
2. **Extremums à l'intérieur d'un morceau** : marqués, exacts.
3. **À une coupure sans saut** : marqué si la courbe y change de sens (`x²−1` puis `5−x` : maximum (2 ; 3)).
4. **À une coupure avec saut** : question. A (recommandé) : marquer le rond plein s'il est plus haut ou plus bas que toute la courbe juste autour ; B : ne rien marquer à un saut.
5. **Un saut par-dessus l'axe** n'est pas un zéro ; un morceau nul (`0 pour x < 0`) ne marque pas tous ses points.
6. **Intersections** avec une autre courbe : marquées aussi (même cause, même correction).

Méthode envisagée : poser au registre la question de chaque morceau (sa formule seule), comme
`solveOnPieces` le fait déjà pour `.résoudre`, puis garder ce qui est dans le morceau. Le registre
reste la source des réponses (ADR 0049) ; `.variations f` tapé dans l'Atelier reste refusé (Q3 du
chantier `fonctions-par-morceaux`).

**Réponse de David (2026-12-26)** : « je te suis » : saut = A (le rond plein est marqué), points 1 à 3, 5 et 6 validés.

## Correction et revue (2026-12-26)

- `src/lib/grapheur/piecewise-points.ts` : une question au registre par morceau, coupures jugées à part.
- Vu à l'écran : le contour blanc de la marque trouait le rond plein d'une coupure ; retiré là (`onCut`).
- Revue Opus : 1 500 fonctions tirées au hasard sans écart. Corrigé : à une coupure d'abscisse grande
  (2020), les voisines étaient cherchées trop loin (minimum au lieu de maximum).
- Laissés tels quels : une condition sans x seul (`2x < 3`) ne donne aucun point, comme avant ; le
  bout d'un morceau nul (`0 pour x ≤ 1`) est marqué comme zéro, puisque f y vaut 0 ; la marque d'une
  intersection sur une coupure garde son contour (centre plein, vu à l'écran).
