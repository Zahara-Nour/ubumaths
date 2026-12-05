# Lot d'écarts `fiches-2`

## Reprendre ici

_Mis à jour le 2026-12-05, après #3665._

- **État** : T38 et L140 corrigés (#3665, mergée, barrés au registre). L144, L145, L146 vérifiés, vrais ; tous trois demandent une migration.
- **Prochaine action** : PR 2 (L144, L145, L146), nouveau worktree `../ubumaths-wt-ecarts-fiches-2` depuis `origin/main`. Phase 0 tranchée (voir le journal, 2026-12-05) : tests d'intégration rouges d'abord, puis migration additive avec rollback, `security-auditor` + `code-reviewer`.
- **En attente de David** : rien.
- **Pièges en cours** : pas d'accès MCP à la prod dans cette session (jeton absent) ; cascade `worksheet_exercises_exercise_id_fkey ON DELETE CASCADE` (L144) ; policies L145 `Students can view exercise settings…` (`can_access_assignment`), L146 `Teachers can create assignments` (schéma de base).
- **Worktree / branche** : aucun (retiré au merge de #3665).

## Journal

### 2026-12-05 — PR 1 : T38, L140

- Sondes : `$#panic(1)$` et `]` passaient tels quels dans le Typst du titre (`processTableCellContent`) ; la consigne d'affectation passait par `escapeTypst`, qui n'échappe pas les crochets.
- `convertLatexToTypstMath` : tout `#` de l'auteur devient `\#` (mis de côté après les textes et les unités, déjà en chaînes Typst ; sauf la couleur hexadécimale de `\textcolor{#FF5722}`). Même faille par la couleur de `\textcolor` (`red)#panic(1)//`, recopiée dans du code) : seule une couleur hexadécimale ou un nom (`red`, `blue.darken`) passe, sinon noir.
- Texte des cellules et des titres : crochets échappés (`escapeTypstBrackets`) ; consigne d'affectation : `escapeTypstBrackets`.
- Tests compilés pour de vrai (`texte-du-prof-typst.test.ts`, police de maths de la prod ajoutée au banc) : 4 rouges sans la correction, verts avec ; témoins `\#` et couleur hexadécimale. Une attente changée : `processTableCellContent('[x]')` rend `\[x\]` (imprimé pareil). Suites ubumark, typst, worksheets, questions, routes de fiches : 18 274 verts.
- Revue (`code-reviewer`, Sonnet) : un `#` après `\\` (saut de ligne LaTeX, matrices, `aligned`) contournait la protection, et `\\\#` perdait l'antislash du dièse. Corrigé : antislashs lus par paires, `\#` passe aussi par le marqueur, et le `\` laissé par la règle des sauts de ligne est séparé du dièse à la restauration. `\textcolor{#ABC}` sans contenu : couleur exemptée seulement suivie de `{`. 3 tests de plus (rouges avant), suites élargies : 18 277 verts.
- **Mergée** (#3665, 2026-12-05). T38 et L140 barrés au registre.

### 2026-12-05 — Phase 0 de la PR 2, tranchée

David : « je te suis » (recommandations adoptées).

- **L146** : seuls l'auteur de la fiche et l'admin créent une affectation sur une fiche (policy INSERT : `exists (worksheets w where w.id = worksheet_id and (w.created_by = auth.uid() or is_admin()))`). ⚠️ À vérifier avant le SQL : la publication d'un chapitre (`ensureWorksheetDistributed`, `chapters-publication.ts`) peut-elle affecter une fiche de l'admin au nom du prof ? Si oui, s'arrêter et le dire à David.
- **L145** : un ancien membre lit les réglages « correction visible » des affectations qu'il relit déjà (même prédicat que sa lecture de l'affectation), rien d'autre.
- **L144** : suppression d'un exercice cité par une fiche publiée (version prête) **refusée**, message qui nomme la fiche.
