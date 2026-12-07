# Chantier `ecarts-mathast-commandes`

## Reprendre ici

_Mis à jour le 2026-12-07, à l'ouverture (session lancée par `pnpm ecarts lancer`)._

- **État** : écarts sondés le 2026-12-07 (tableau ci-dessous) ; V157 corrigé depuis (à clore au registre) ; phase 0 posée à David pour les bugs visibles.
- **Prochaine action** : réponses de phase 0 → tests rouges (`tests/ecarts/mathast.test.ts`) → corrections. L137, L138, L139 (latents, attendu écrit au registre) peuvent avancer sans attendre.
- **En attente de David** : phase 0 (V151, V152, V153, V154, V204, V208, V216, V217).
- **Pièges en cours** : sondes par `pnpm math` (= conduite de l'Atelier) ; latents par un script `tsx` hors du dépôt (`pnpm exec tsx <script>` depuis le worktree, sans `--tsconfig`).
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

- Lot pris par `pnpm ecarts lancer` ; sonde ci-dessus ; phase 0 posée.
