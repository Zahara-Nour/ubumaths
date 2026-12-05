# Lot d'écarts `fiches-2`

## Reprendre ici

_Mis à jour le 2026-12-05, PR 2 en cours (rien de poussé)._

- **État** : PR 2 (L144, L145, L146) codée et commitée sur `fix/ecarts-fiches-2`, **non poussée, PR pas ouverte**. Tests verts (10 neufs + 509 voisins), typecheck 0, doc système à jour. Détail : § « PR 2 » plus bas.
- **Prochaine action** : appliquer la revue `code-reviewer` (déjà rendue) : (1) verrou `for no key update` sur les fiches qui citent l'exercice dans `exercises_cited_by_ready_version_guard`, avant le test d'état (course avec une publication), et le test qui va avec ; (2) test du garde avec les claims `role: service_role` ; (3) message : la garde vise aussi les fiches archivées et les versions prêtes jamais distribuées → « d'une version prête de la fiche « … » » ou équivalent, apostrophes typographiques `’` comme la route voisine ; (5) lignes > 100 car. dans `docs/systeme/base-de-donnees.md` et l'en-tête de `versions-fiche-lignes-figees.test.ts`. Puis l'audit `security-auditor` (Opus, rendu, **aucun bloquant**) : (a) déclarer le déclencheur dans `DECLENCHEURS_DEFINER_VERIFIES` (`tests/integration/garde-fonctions-security-definer.test.ts`, sinon la CI rougit probablement) et lancer ce test ; (b) DETAIL de VF014 réduit aux fiches dont `created_by` = auteur de l'exercice (refus gardé pour toutes) ; (c) note : la policy UPDATE des affectations laisse changer `worksheet_id`, fermé par la FK composite et VF006, à dire dans la doc. Revue relancée seulement si le diff grossit beaucoup. Puis un seul push, PR, `pnpm check:migrations --pr <n>`, `pnpm pr:merger <n>`, `db:migrate` (4 conditions : question d'accès tranchée ✔, rouges vérifiés ✔, auditeur sans bloquant ✔, additive + rollback ✔ ; `migration list --linked` avant), puis barrer L144-L146 au registre et mettre à jour `docs/wip/ecarts-lots.md` (commit de doc sur `main`).
- **En attente de David** : rien.
- **Pièges en cours** : un seul compte prof possible en base (`enforce_single_teacher`) ; `VF006` refuse avant la policy L146 (le test de reprise coupe la garde dans sa transaction) ; pas d'accès MCP à la prod (jeton absent).
- **Worktree / branche** : `../ubumaths-wt-ecarts-fiches-2` · `fix/ecarts-fiches-2`.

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

### 2026-12-05 — PR 2 : L144, L145, L146

- **Point à vérifier de L146** : non. Un prof ne lit que ses fiches (`Users can view worksheets`) et ses modèles de chapitre : la publication d'un chapitre (`ensureWorksheetDistributed`) n'affecte jamais une fiche d'autrui à son nom.
- **Mono-professeur** : un second compte prof est refusé par la base (`enforce_single_teacher`). Le cas réel de L146 est le prof qui affecte une fiche de l'admin. Il était déjà refusé, par accident : la garde de version `VF006` (déclencheur invoker) ne trouve pas la version d'une fiche que le prof ne lit pas, et passe avant la policy. Le test de reprise coupe cette garde dans sa transaction pour éprouver la policy seule.
- Migration `20261205104313_fiches_ecarts_l144_l145_l146` : déclencheur BEFORE DELETE `exercises_guard_cited_by_ready_version` (`VF014`, détail = identifiants des fiches ; service non gardé) ; policy des réglages par `can_read_assignment` ; policy INSERT des affectations avec `exists(worksheets … created_by = auth.uid() or is_admin())`.
- `deleteExercise` → `ExerciseInWorksheetError` (titres lus par le client de l'appelant) ; action de page et API : 409, « Cet exercice fait partie de la fiche publiée « … » : le supprimer l'enlèverait des copies des élèves. »
- Tests : `fiches-exercice-cite-et-affectations.test.ts` (10). Sans la migration, rouges : L144 (PostgREST, `deleteExercise`), L145 ; la reprise prouve les trois contre le rollback. Test de VF012 remis à jour (il vérifiait la cascade de L144). 41 suites d'intégration voisines vertes (509 tests).
