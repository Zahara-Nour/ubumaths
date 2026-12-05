# Lot d'écarts `fiches-2`

## Reprendre ici

_Mis à jour le 2026-12-05, avant la PR 1._

- **État** : PR 1 (T38, L140 : échappement Typst des titres d'exercice et de la consigne d'affectation) relue (`code-reviewer`), ouverte. L144, L145, L146 vérifiés, vrais ; tous trois demandent une migration.
- **Prochaine action** : merger la PR 1, puis PR 2 (L144, L145, L146) une fois les questions tranchées.
- **En attente de David** : questions d'accès de L146 et L145 (« qui pourra lire / écrire quoi ») et comportement de L144 (suppression d'un exercice cité par une fiche publiée).
- **Pièges en cours** : pas d'accès MCP à la prod dans cette session (jeton absent) : la mesure « affectations sur la fiche d'un autre auteur » pour L146 reste à faire.
- **Worktree / branche** : `../ubumaths-wt-ecarts-fiches-2`, `fix/ecarts-fiches-2`.

## Journal

### 2026-12-05 — PR 1 : T38, L140

- Sondes : `$#panic(1)$` et `]` passaient tels quels dans le Typst du titre (`processTableCellContent`) ; la consigne d'affectation passait par `escapeTypst`, qui n'échappe pas les crochets.
- `convertLatexToTypstMath` : tout `#` de l'auteur devient `\#` (mis de côté après les textes et les unités, déjà en chaînes Typst ; sauf la couleur hexadécimale de `\textcolor{#FF5722}`). Même faille par la couleur de `\textcolor` (`red)#panic(1)//`, recopiée dans du code) : seule une couleur hexadécimale ou un nom (`red`, `blue.darken`) passe, sinon noir.
- Texte des cellules et des titres : crochets échappés (`escapeTypstBrackets`) ; consigne d'affectation : `escapeTypstBrackets`.
- Tests compilés pour de vrai (`texte-du-prof-typst.test.ts`, police de maths de la prod ajoutée au banc) : 4 rouges sans la correction, verts avec ; témoins `\#` et couleur hexadécimale. Une attente changée : `processTableCellContent('[x]')` rend `\[x\]` (imprimé pareil). Suites ubumark, typst, worksheets, questions, routes de fiches : 18 274 verts.
- Revue (`code-reviewer`, Sonnet) : un `#` après `\\` (saut de ligne LaTeX, matrices, `aligned`) contournait la protection, et `\\\#` perdait l'antislash du dièse. Corrigé : antislashs lus par paires, `\#` passe aussi par le marqueur, et le `\` laissé par la règle des sauts de ligne est séparé du dièse à la restauration. `\textcolor{#ABC}` sans contenu : couleur exemptée seulement suivie de `{`. 3 tests de plus (rouges avant), suites élargies : 18 277 verts.
