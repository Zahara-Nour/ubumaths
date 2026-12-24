# Lot d'écarts `code-en-ligne` (V367, V368)

## Reprendre ici

_Mis à jour le 2026-12-24, avant toute PR._

- **État** : écarts vérifiés (tous deux vrais), causes trouvées, rien codé.
- **Prochaine action** : après le go, tests rouges, puis correction, `code-reviewer`, PR.
- **En attente de David** : validation de la phase 0 ci-dessous.
- **Pièges en cours** : le cas du registre (gras autour de `x`) marche déjà dans un paragraphe ; il faut un `_` ou un `*` dans le code pour voir V368.
- **Worktree / branche** : `../ubumaths-wt-ecarts-code-en-ligne`, `fix/ecarts-code-en-ligne`.

## Constats (sondés le 2026-12-24)

- **V368, paragraphe (écran et PDF)** : le gras échoue seulement quand le code contient `_` ou `*`
  (`nb_termes`, `x**2`). Cause : `([^*_]+)` dans `formatRegex` (`parseTextFormattingSegment`,
  `src/lib/ubumark/parser/markdown-parser.ts`) ne saute pas le code. L'italique a la même forme.
- **V368, cellule à l'écran** : `tableCellMarkedInline`
  (`src/lib/components/markdown/table-cell-inline.ts`) rend `null`, donc le texte brut, dès qu'un
  morceau en gras finit par une espace (« **réponse `x`** ») ou que le code contient `_` ou `*`
  entre deux lettres ou chiffres (`nb_termes` seul garde ses accents graves). « L'écran est juste »
  (V367) ne vaut donc que pour un code sans `_` ni `*`.
- **V367, cellule au PDF** : `processTableCellContent`
  (`src/lib/ubumark/generators/typst-generator.ts`) échappe les accents graves. Elle sert aussi aux
  titres d'exercice (`render-exercise.ts`).

## Phase 0 : comportements proposés (à valider)

- **Nominal** : le code en ligne s'affiche en police de code, sans accents graves, et le gras autour
  s'applique sans astérisques visibles ; dans un paragraphe et dans une cellule, à l'écran et au PDF.
- **Limite** : un `_` ou un `*` dans le code reste du code ; `x_1` ou `3 * 4 * 5` écrits hors code ne
  changent pas.
- **Erreur** : un accent grave seul, jamais refermé, s'affiche tel quel, comme aujourd'hui.
- Pas d'alerte neuve dans `pnpm check:ubumark` : ces écritures deviennent justes.
