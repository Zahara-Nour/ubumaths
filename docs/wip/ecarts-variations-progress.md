---
title: Lot d'écarts « variations » (V194, V200, V201)
date: 2026-12-25
status: en cours
---

# Lot `variations` : V194, V200, V201

## Reprendre ici

- **État** : les trois écarts corrigés, revue (Opus) passée et ses défauts corrigés, PR ouverte.
- **Prochaine action** : merger quand la CI est verte, puis clore le lot (registre, `ecarts-lots.md`, archivage).
- **Fait** : V194 `variations/absolute-value.ts` ; V200 `classifyGlobalExtrema` ; V201 `common/variable-base-and-exponent.ts` ; tests `variations-lot-registre.test.ts`. 9 000 études au hasard comparées à un calcul flottant, aucun écart.
- **Limites gardées** : pas de tableau dessiné quand un morceau est constant (`|x-1|+|x+1|`, sens en texte) ; `√|x|` et `|sin x|` sans intervalle refusent.
- **Hors lot, à inscrire au registre** : `.eval e^(-|1/e-3|)` rend une fraction de flottant dite exacte ; `.domain 1/(|x^2-1|-1)` oublie 0 ; f' de `(x^2)^x` écrite avec ln(x) pour x < 0.
- **En attente de David** : rien.
- **Pièges** : `variations-extremums-registre.test.ts` fige des réponses de C10b-2 (`|x − 2|` approché avec un intervalle, refus sans) : à changer si David choisit (a). Le même moteur sert à la vue Graphe, au bouton « Variations » et au DSL `extrema(f)`.
- **Worktree** : `../ubumaths-wt-ecarts-variations`, branche `fix/ecarts-variations`.

## Constats (par la porte de l'Atelier, `executeTyped`)

- **V194** : `.variations |x-2|` et `abs(x-2)` refusent et demandent un intervalle ; de même `|x|`, `|x²-1|`, `|x-1|+|x+1|`. La dérivée ne se calcule pas (`DerivativeFailureError`, `compute.ts`), l'étude s'arrête là.
- **V200** : `x^3-3x dans [-2;3]` ne donne global que f(1) = -2 ; `dans [-2;2]` oublie f(-2) = -2 et f(2) = 2. Cause lue : `classifyGlobalExtrema` (`extrema.ts`) n'ajoute une borne fermée que si aucun extremum local n'est déjà global (`hasGlobalMinInLocal`, `hasGlobalMaxInLocal`). `x^2 dans [-1;1]` donne bien les deux bornes.
- **V201** : `x^x` : f'(x) = x^x(ln(x)+1), zéros non résolus. `x*ln(x)`, dont la dérivée est ln(x)+1, est bien résolue : il manque « x^x > 0 » dans le produit. Même refus pour `x^(2x)` et `x^(1/x)`.

## Questions de phase 0

1. **V194**, `.variations |x-2|` sans intervalle : (a) étude complète et exacte, avec tableau ; (b) le minimum seulement. **Tranché par David le 2026-12-25 : (a)**, ne pas reposer. f'(x) = −1 si x < 2, 1 si x > 2, non dérivable en 2, tableau, minimum global f(2) = 0. Même étude quand on sait trouver où l'intérieur de la valeur absolue s'annule (`|x|`, `|x²-1|`, `|x-1|+|x+1|`), sinon le message actuel reste. Avec un intervalle : réponse exacte aussi (f(2) = 0, plus « ≈ 0 »).
2. **V200**, `x^3-3x dans [-2;3]` : dire « Minimum global » en f(-2) ET f(1), et de même pour un maximum atteint en une borne fermée. **Tranché par David le 2026-12-25 : oui**, ne pas reposer. Points rangés de gauche à droite ; borne ouverte jamais citée ; borne fermée ni la plus basse ni la plus haute : non citée, comme avant ; la vue Graphe suit.
3. **V201**, `x^x` : étude complète, minimum global en 1/e, valeur exacte e^(−1/e) suivie de sa valeur approchée (« ≈ 0,6922 », seulement pour une puissance de e dont l'exposant contient e). **Tranché par David le 2026-12-25 : oui**, ne pas reposer. `x^(2x)` (1/e), `x^(1/x)` (maximum en e) aussi ; `(x+1)^x` garde le message actuel ; avec un intervalle, valeur exacte.
