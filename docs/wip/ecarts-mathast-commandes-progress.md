# Chantier `ecarts-mathast-commandes`

## Reprendre ici

_Mis à jour le 2026-12-07, avant l'ouverture de la PR._

- **État** : les 11 écarts sont corrigés et commités sur la branche (3 agents `mathast-expert`), doc système à jour. Revue Opus 1 → corrigée (x|x| en 0, tolérance flottante, lettre de la condition) ; revue Opus 2 de `derivativeAt` → en cours de correction (dérivée d'ordre ≥ 2 de |x| en 0, ⌊u⌋ multiplié qui reste dérivable, tangente qui contredit g'(0), comparaison exacte).
- **Prochaine action** : commiter la correction de la revue 2, la relire (`git show`), suites `test:server` des zones touchées, PR, `pnpm pr:merger`.
- **En attente de David** : rien (point mineur proposé : `.dériver abs(x) avec x ≥ 0` → 1 sans phrase sur la dérivée à droite en 0).
- **Pièges en cours** : sondes par `pnpm math` ; latents par `pnpm exec tsx <script>` depuis le worktree.
- **Worktree / branche** : `../ubumaths-wt-ecarts-mathast-commandes` · `fix/ecarts-mathast-commandes`.

## Sonde du 2026-12-07 (avant tout code)

| Écart | Entrée                                           | Réponse aujourd'hui                                                                                      | Encore vrai ?                                                  |
| ----- | ------------------------------------------------ | -------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------- |
| V151  | `.simplifier sqrt(x^2) avec x ≥ 0`               | `\|x\|`, « « x ≥ 0 » ne change rien ici. »                                                               | oui                                                            |
| V151  | `.dériver abs(x) avec x > 0`                     | « la valeur absolue n'est pas dérivable en 0 … »                                                         | oui                                                            |
| V151  | `.dériver sqrt(x^2) avec x > 0`                  | `x/\|x\|`                                                                                                | oui                                                            |
| V152  | `.développer (x+1)(x-1)/(x+1)`                   | `{x^2-1}/{x+1}`, sans la phrase (que `.simplifier` dit)                                                  | oui                                                            |
| V153  | `.limite 1/x en 0 avec x > 0` (et `dans ]0;+∞[`) | « Je n'ai pas su lire le point « 0 avec x > 0 » … »                                                      | oui                                                            |
| V154  | `.réciproque x^2 avec x > 0`                     | « On cherche la réciproque d'une fonction, pas d'une inéquation. » (message changé depuis l'inscription) | oui (autre message, même défaut)                               |
| V154  | `.réciproque x^2 dans [0;+∞[`                    | « Je n'ai pas su lire « x^2 dans [0;+∞[ ». »                                                             | oui                                                            |
| V157  | `f(x) = x^2` puis `f(-x) = f(x)`                 | `true`                                                                                                   | **non : corrigé depuis**                                       |
| V204  | `g(x) = abs(x-2)` puis `g'(3)`                   | « La dérivée de « g » ne se calcule pas. » (message changé depuis l'inscription)                         | en partie : plus « sans définition », mais pas la vraie raison |
| V208  | `.tangente abs(x) en -3`                         | « Tangente approchée : y ≈ -x »                                                                          | oui                                                            |
| V216  | `.résoudre 2+2`                                  | « Je n’ai pas su lire cette expression : vérifie les parenthèses et les signes. »                        | oui                                                            |
| V217  | `.dériver` seul                                  | même phrase                                                                                              | oui                                                            |
| L137  | `areEquivalent(x^{i/2}, x^{(1/2)i})`             | `false` (de même pour `(i/2)^x`)                                                                         | oui                                                            |
| L138  | `\ln x!`                                         | `factorial(ln(x))`                                                                                       | oui                                                            |
| L139  | `\ln u_n`, `\ln u_n^2`, `\ln x^2_1`              | `ln(u)_n`, `ln(u)_n^2`, `ln(x^2)_1`                                                                      | oui                                                            |

Rappel du chantier `registre-reference` (archivé) : Q-H3, Q-FD2, Q-L3, Q-R4 renvoyées au
registre des écarts ; à Q-H2, David a demandé « pourquoi .dériver ne devrait pas accepter avec ? ».

## Journal

### 2026-12-07 — ouverture

- Lot pris par `pnpm ecarts lancer` ; sonde ci-dessus ; phase 0 posée. V157 clos au registre (c842f46bc7).

### Phase 0 — réponse de David (2026-12-07 : « ok » sur tout)

1. **V151** : « avec » compte. `.simplifier sqrt(x^2) avec x ≥ 0` → `x` ; `.dériver sqrt(x^2) avec x > 0` → `1` ; `.dériver abs(x) avec x > 0` → `1`.
2. **V152** : `.développer` dit la même phrase que `.simplifier` (« On peut simplifier davantage pour x ≠ −1 … »).
3. **V153, V154** : **lire** `avec` et `dans`. `.limite 1/x en 0 avec x > 0` → `+∞` (comme `0+`) ; `.réciproque x^2 avec x > 0` → comme `sur ]0;+∞[` → `√x` ; `dans [0;+∞[` comme `sur`.
4. **V204** : `g(x) = |x−2|`, `g'(3)` → `1` (loin du point anguleux) ; au point anguleux, la vraie raison (« la valeur absolue n'est pas dérivable en 2 »). **V208** : `.tangente abs(x) en -3` → `y = -x` exacte.
5. **V216** : `.résoudre 2+2` → « L'entrée doit être une équation, comme 2x + 3 = 0. » ; **V217** : `.dériver` seul → « Rien à dériver : écris une expression après « dériver », comme dériver x^3. »

### 2026-12-07 — corrections, revues

- A : L138, L139 (parseurs Pratt et RD : `^`, `_`, `!` sous la fonction sans parenthèses) ; L137 (drapeau `canonicalOpaquePowers` de `normalize.ts`, chemins d'équivalence seulement : la version générale changeait des écritures affichées).
- B : V151, V204, V208 (`differentiation/local-formula.ts`, `hypotheses/signed-line.ts`), partie entière comprise.
- C : V152 (`simplifyWithCondition` depuis `.développer`), V153, V154 (lecteur de `hypotheses/`), V216, V217.
- Revue Opus 1 : x|x| en 0 refusé à tort, tolérance 1e-9, point affiché `1:/2`, condition sur une autre lettre appliquée à la variable → corrigés.
- Revue Opus 2 (`derivativeAt`) : voir « Reprendre ici ».
- Non inscrit (pas de cas réel) : les autres commandes tapées seules (`.simplifier`, `.intégrer`…) gardent la phrase de lecture ratée.
