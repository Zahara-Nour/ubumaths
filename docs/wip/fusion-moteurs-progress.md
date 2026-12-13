# Chantier `fusion-moteurs` — finir la fusion de `simplify` et `pedagogical-simplify`

## Reprendre ici

_Mis à jour le 2026-12-13, ouverture (état des lieux, aucun code)._

- **État** : chantier ouvert, **phase 0 pas commencée** · **Prochaine action** : créer le worktree `../ubumaths-wt-fusion-moteurs` (branche `refactor/fusion-moteurs`), puis la phase 0 du § 3 · **En attente de David** : rien avant la phase 0 · **Pièges en cours** : ne pas repartir du plan de septembre (§ 1 : presque tout est fait) ; relire ADR 0007, 0024, 0032 et `tidy-spec.md` §C avant toute proposition · **Worktree / branche** : aucun pour l'instant

## 0. Décisions figées — ne pas re-proposer

- [ADR 0007](../adr/0007-un-moteur-quatre-intentions.md) (2026-09-21) : un seul moteur, quatre politiques sur « faut-il développer ? » (`réduire`, `développer`, `auto`, `factoriser`) ; `auto` ne factorise jamais le résultat ; « ce qu'on ne sait pas expliquer, on ne le fait pas ».
- [ADR 0024](../adr/0024-moteur-commun-de-factorisation.md) (2026-10-11) : `factoriser` = noyau exact + stratégies qui racontent.
- [ADR 0032](../adr/0032-la-forme-affichee-se-choisit-par-le-but.md) (2026-10-22) : la forme affichée se choisit par le **but** déclaré par l'appelant ; `tidy` enlève, ne transforme pas ; `normalize` compare et calcule, ne montre pas. Écarté : une fonction unique « écrire un résultat ».
- ADR 0006 : le décideur (`areEquivalent`) a son chemin propre ; la fusion ne peut pas casser la correction des réponses.

## 1. Ce qui est fait (état des lieux du 2026-12-13)

| Étape du plan de septembre                 | État                                                                                                                                                                              |
| ------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1. `tidy` a une voix                       | fait (#396)                                                                                                                                                                       |
| 2. `auto` ne développe plus sans condition | fait le 2026-10-23 (`pedagogical-simplify/reduce-steps.ts`, chantier `simplify-carte`)                                                                                            |
| 3. `auto` ne factorise plus                | fait ; précision de David (2026-10-22) : une étape peut factoriser si le facteur disparaît                                                                                        |
| 4. Bugs `ln(e^x)`, `(e^x)^3`, `3x²+6x+3`   | corrigés — rejoués le 2026-12-13 par `pnpm math` : `x`, `e^{3x}`, `.factoriser` → `3(x+1)^2`                                                                                      |
| 6. `normalize` hors de ce que voit l'élève | fait : `réduire`, `auto`, `développer` sans `normalize` (`expand.ts`, chantier `normalize-usages`, 2026-10-25) ; `canonicalForm` + règle ESLint contre les appels écrits en ligne |
| 5. Renommage `rewrite(node, { toward })`   | **pas fait**                                                                                                                                                                      |

Mesuré le 2026-12-08 : `auto` rend ce que rend `simplify()` sur le panel, sauf 4 lignes où `auto` réduit davantage.

Journaux : `docs/archive/wip/simplify-carte-progress.md`, `docs/archive/wip/normalize-usages-progress.md`, `docs/archive/wip/mathAST/moteur-factorisation-progress.md`. État vivant : `docs/systeme/mathast/README.md` § « Deux moteurs de simplification, et leur fusion » et § « Points ouverts connus ».

## 2. Ce qui reste

1. **`simplify()` sert encore** (9 fichiers l'importent hors tests) : repli de `.simplifier` sans étape (`pedagogical-simplify/under-condition.ts`, `keep-domain.ts`, lus par `simplify.command.ts` et `conduite/line.ts`), Taylor (`taylor/expand.ts`), calculs internes du registre (`cli/core/` : `context-arguments.ts`, `context-calls.ts`, `integral-parameters.ts`, `parameter-refusal.ts`, `piecewise-solve.ts`).
2. **Question à trancher par David, après un relevé des entrées qui tombent dans le repli** : sans étape, l'Atelier garde-t-il l'expression telle quelle (ADR 0007) ou montre-t-il le résultat sans étapes, comme aujourd'hui ?
3. **Renommage** `rewrite(node, { toward: 'reduced' | 'expanded' | 'factored' | 'cleanest' })`, en dernier.
4. **Restes** (README mathAST, points ouverts) : Q29 (`(e^x)^2` tapé → `e^{2x}` par `.simplifier`, à trancher) ; écritures de `développer` (`(x+1)/π` vs `(x+1)/√2`, `√8(x+1)`, ordre des exponentielles) ; conventions d'échec des évaluateurs (lot « 6c » jamais fait) ; `tidy` dans `evaluate` (option B, « plus tard »).
5. **Signalé par l'étude Rust/WASM (2026-12-06)** : la dérivation fait 217 mises au propre pour un arbre de 9 nœuds (`docs/wip/etude-moteur-rust-wasm.md` § 4.3).

## 3. Phase 0 (à faire)

- Relever les entrées qui tombent dans le repli de `.simplifier` (corpus du registre, panel, modèles publiés).
- Pour chacun des 9 appelants de `simplify()`, nommer le **but** (ADR 0032) et ce qui le remplacerait.
- Poser à David, en mots simples avec un exemple : la question du repli (§ 2.2) et Q29.
- Agent : `mathast-expert` ; revue `code-reviewer` en `model: opus` (mathAST).

## Historique

- **2026-12-13** — Ouverture : état des lieux depuis l'ADR 0007 (session d'analyse, aucun code). Les trois bugs de septembre rejoués et corrigés.
