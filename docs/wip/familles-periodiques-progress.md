---
title: Familles périodiques — une forme commune au domaine et au solveur
date: 2026-11-29
status: PR 1 mergée (#3371) ; PR 2 domaine ouverte ; PR 3 solveur à faire
---

# Familles périodiques : une forme commune au domaine et au solveur

## Reprendre ici

_Mis à jour le 2026-11-29, PR 2 ouverte (domaine)._

- **État** : PR 1 mergée (#3371). PR 2 (domaine, L117, V138) ouverte depuis `feat/familles-periodiques-domaine` : `.domaine` écrit plusieurs familles et des points isolés, règle d'écriture commune branchée (6 écritures changées, validées par David), « + − » corrigé. V143, V144 toujours rouges, comme prévu.
- **Prochaine action** : merger la PR 2 à CI verte (`pnpm pr:merger`), puis passer L117 et V138 à « corrigé » au registre. Ensuite PR 3, le solveur (V143, V144), worktree neuf. **Avant de coder la PR 3** : sonder le solveur et montrer à David la liste des réponses que changerait la règle « quand une valeur de la famille s'écrit sans π, c'est elle la base » (−1 + kπ/2 plutôt que π/2 − 1 + kπ/2) ; s'il dit oui, la règle change dans la brique pour le domaine et le solveur ensemble, ADR 0047 amendé. Lire « Notes pour les étapes 2 et 3 » et « PR 2 — fait ».
- **En attente de David** : rien avant cette liste (PR 3).
- **Pièges en cours** : le domaine n'appelle pas le solveur (boucle) ; écriture « du manuel » du solveur à ne pas casser (`displayFamilies`, 2kπ/3) ; le repli approché de la brique est pour le solveur seul, le domaine refuse une valeur approchée à côté d'une famille ; sondes par `runInput` dans un test vitest, jamais `pnpm math` ; preuves par `ECARTS_PREUVES=1 pnpm exec vitest run --project ecarts …`.
- **Worktree / branche** : `../ubumaths-wt-familles-periodiques-domaine` · `feat/familles-periodiques-domaine` (retirés au merge) ; PR 3 : `../ubumaths-wt-familles-periodiques-solveur` · `feat/familles-periodiques-solveur`.

## Pourquoi

Restes du lot `ecarts-mathast-limites` : L117 (deux cas sur trois) et V138. Le type du domaine
(`PeriodicExclusion`, `domain/types.ts`) ne note qu'**une** famille de valeurs interdites
(un point de base, une période), sans point isolé à côté. Le solveur, lui, range déjà plusieurs
points de base sur une période commune (`PeriodicSolutionFamily`, `solve/types.ts`), mais ne
sait pas non plus ranger un point isolé à côté d'une famille.

Idée validée par David sur le principe (2026-11-29) : **une brique commune sous les deux**
(une seule forme « des valeurs qui reviennent périodiquement, plus des points isolés », une seule
réunion, exacte), plutôt qu'élargir le domaine seul.

## Relevé du 2026-11-29 (Atelier, `origin/main` e196b751c8)

| Saisie                         | Réponse aujourd'hui                    | Juste ?                    |
| ------------------------------ | -------------------------------------- | -------------------------- |
| `.domaine 1/(sin x cos x)`     | ℝ ∖ {kπ/2, k ∈ ℤ}                      | oui                        |
| `.domaine 1/(x sin x)`         | ℝ ∖ {kπ, k ∈ ℤ}                        | oui (0 est un kπ)          |
| `.domaine 1/(sin x cos 2x)`    | refus                                  | refus honnête (L117)       |
| `.domaine 1/((x − 1) cos x)`   | refus                                  | refus honnête (L117)       |
| `.domaine tan x + 1/(x − 3)`   | refus                                  | refus honnête (V138)       |
| `.domaine tan x + √x`          | refus                                  | refus honnête              |
| `.résoudre sin x cos 2x = 0`   | S = {−π/4 + kπ ; kπ ; π/4 + kπ, k ∈ ℤ} | oui                        |
| `.résoudre sin 2x = sin x`     | S = {2kπ ; π/3 + 2kπ/3, k ∈ ℤ}         | oui                        |
| `.résoudre (x − 1) cos x = 0`  | S = {π/2 + kπ, k ∈ ℤ}                  | **non : x = 1 manque**     |
| `.résoudre sin 2x / sin x = 0` | S = {π/2}                              | **non : π/2 + kπ attendu** |

Les deux réponses fausses du solveur ont la même cause que les refus du domaine. Elles ne sont
pas encore au registre (à inscrire selon la réponse à la question 3).

## Phase 0 — comportements validés par David le 2026-11-29

**Nominal**

- `.domaine 1/(sin x cos 2x)` rend ℝ privé des valeurs où le dénominateur s'annule, **écrites
  comme le solveur écrit les solutions de « dénominateur = 0 »** :
  D = ℝ ∖ {−π/4 + kπ ; kπ ; π/4 + kπ, k ∈ ℤ}.
- `.domaine 1/((x − 1) cos x)` rend D = ℝ ∖ {1 ; π/2 + kπ, k ∈ ℤ}.
- `.domaine tan x + 1/(x − 3)` rend D = ℝ ∖ {3 ; π/2 + kπ, k ∈ ℤ}.
- `.résoudre (x − 1) cos x = 0` rend S = {1 ; π/2 + kπ, k ∈ ℤ}.
- `.résoudre sin 2x / sin x = 0` rend S = {π/2 + kπ, k ∈ ℤ}.

**Limite**

- Un point isolé qui est déjà dans une famille ne se redit pas : `1/((x − π) sin x)` reste
  ℝ ∖ {kπ}.
- Deux familles qui s'écrivent en une restent écrites en une : `1/(sin x cos x)` reste
  ℝ ∖ {kπ/2}.
- Les réponses du solveur déjà justes ne changent pas d'écriture (`sin 2x = sin x` garde
  2kπ ; π/3 + 2kπ/3).

**Erreur (refus honnête gardé)**

- Une famille à côté d'un intervalle (`tan x + √x` : x ⩾ 0 privé des π/2 + kπ) reste refusée :
  hors de ce chantier.
- Deux périodes sans commune mesure (`1/(sin x · sin(πx))`) : refus.

**Questions à David**

1. Écriture du domaine à plusieurs familles : comme le solveur (ci-dessus), ou une famille par
   facteur (ℝ ∖ {kπ ; π/4 + kπ/2}) ?
2. Le point isolé à côté d'une famille entre-t-il dans ce chantier ?
3. Les deux réponses fausses du solveur : dans ce chantier, et inscrites au registre ?
4. `tan x + √x` (famille à côté d'un intervalle) : laissé refusé, hors chantier ?

**Réponses (recommandations suivies par David, 2026-11-29)**

1. Les valeurs interdites s'écrivent comme le solveur écrit les solutions de
   « dénominateur = 0 » : même écriture dans `.domaine` et `.résoudre`.
2. Le point isolé à côté d'une famille entre dans le chantier.
3. Les deux réponses fausses du solveur entrent dans le chantier ; inscrites au registre :
   V143 (`(x − 1) cos x = 0`), V144 (`sin 2x / sin x = 0`).
4. `tan x + √x` reste refusé, hors chantier.

## Notes pour les étapes 2 et 3 (rapports de l'agent et de la revue de la PR 1, 2026-11-29)

**Étape 2 (domaine)**

- Le domaine garde son ancienne écriture (base ramenée dans [0 ; p[, famille d'origine rendue telle
  quelle) : la règle commune de l'ADR (base la plus proche de 0, `{−π/4 ; 0 ; π/4} + kπ`) reste à
  brancher. La brique ne ramène vers 0 que les orbites réunies par une division de période, comme
  le solveur ; une base recopiée garde l'écriture de l'appelant (3π/2 + 2kπ).
- `excludePoints` sur un domaine périodique rend le domaine tel quel (cœur de V138) ; `union` avec
  un intervalle, `difference`, `complement` (`algebra.ts`) et `sign/analyze.ts` (traite le domaine
  comme ℝ) sont des approximations déjà là avec une famille.
- `detect-mistakes.ts` ne verra pas un point isolé oublié par l'élève ;
  `restrictPeriodicExclusion` empile les membres famille par famille sans les trier.
- Lecteurs qui refusent plusieurs bases ou des points isolés par `singlePeriodicFamily` :
  `reciprocal`, `variations/compute.ts` (`VariationError`), `limits/parametric`, `tidy/conditions`,
  `pedagogical-domain/dispatch`.

**Étape 3 (solveur)**

- Personne ne lit `isolatedSolutions` : 15 fichiers lisent `periodicSolutions` et l'ignoreraient en
  silence (`substitution.ts` : `finalSolutions = merged.baseSolutions`). À reprendre un par un.
- La brique essaie l'exact avant l'approché, même avec `approximate: true` : un point isolé décimal
  (résolution numérique) ne serait pas reconnu membre d'une famille en π, gardé en double.
- `nodeKit.dividePeriod` écrit `2/2` pour une période sans π en mode approché (chemin pris par
  personne aujourd'hui).
- Une famille de solveur sans base ne compte plus dans la période commune (aucun appelant).

## PR 2 (domaine) — réponses qui changent d'écriture, relevé du 2026-11-29

Sonde : 3 786 saisies `.domaine` par `runInput` (tan, cot, 1/sin, 1/cos sur `ax + b`, seuls, en
somme, en produit), avec et sans la règle commune branchée dans `asSingleExclusion`. 398 ont une
réponse aujourd'hui, **64 changent**, toutes du même genre : deux fonctions du même argument décalé
d'un nombre sans π, réunies en une famille. La règle commune rend l'écriture que `.résoudre
sin(u)cos(u) = 0` rend déjà.

| Saisie                    | Avant       | Après (= solveur) |
| ------------------------- | ----------- | ----------------- |
| `tan(x+1) + cot(x+1)`     | −1 + kπ/2   | π/2 − 1 + kπ/2    |
| `tan(1−x) + cot(1−x)`     | 1 + kπ/2    | 1 − π/2 + kπ/2    |
| `tan(2x+1) + cot(2x+1)`   | −1/2 + kπ/4 | π/4 − 1/2 + kπ/4  |
| `tan(1−2x) + cot(1−2x)`   | 1/2 + kπ/4  | 1/2 − π/4 + kπ/4  |
| `tan(3x+1) + cot(3x+1)`   | −1/3 + kπ/6 | π/6 − 1/3 + kπ/6  |
| `tan(x/2+1) + cot(x/2+1)` | −2 + kπ     | π − 2 + kπ        |

Rien d'autre ne bouge (cas sans décalage, cas à une fonction). Aucun test existant n'affirmait ces
écritures (suite `src/lib/mathAST` + `src/lib/atelier` verte avec la règle branchée).

**Réponse de David (2026-11-29)** : « oui dedans ». Lu comme : oui à la liste (règle commune de
l'ADR 0047, déjà décidée), et le défaut d'affichage ci-dessous corrigé dans la PR 2.

**Défaut vu en passant, à corriger dans la PR 2** : `.domaine tan(1−x)` s'affiche
« 1 + −π/2 + kπ » (de même `tan(1−2x)` : « 1/2 + −π/4 + kπ/2 ») au lieu de « 1 − π/2 + kπ ».
Présent sur `main`, pas au registre.

**Écriture, tranché par David le 2026-11-29 (« ok on fait comme ça »)** : PR 2 avec la règle
commune telle quelle (les 64 réponses prennent l'écriture du solveur). **À la PR 3, avant de
coder** : sonder le solveur et montrer à David la liste des réponses que changerait la règle
« quand une valeur de la famille s'écrit sans π, c'est elle la base » (−1 + kπ/2 plutôt que
π/2 − 1 + kπ/2, l'écriture du prof). S'il dit oui : la règle change dans la brique, pour le domaine
et le solveur ensemble, et l'ADR 0047 est amendé une seule fois.

## PR 2 (domaine) — fait le 2026-11-29

- `.domaine` rend `1/(sin x cos 2x)` (ℝ ∖ {−π/4 + kπ ; kπ ; π/4 + kπ}), `1/((x − 1) cos x)`
  (ℝ ∖ {1 ; π/2 + kπ}), `tan x + 1/(x − 3)` (ℝ ∖ {3 ; π/2 + kπ}). L117 et V138 verts. Les 6
  écritures de la table ci-dessus ont changé, « 1 + −π/2 » est corrigé (`piAffineNode`, terme
  positif d'abord). Séparateur `\,;\,` comme le solveur. Vu à l'écran :
  `e2e/verifs/atelier-familles-periodiques.spec.ts` (LaTeX affiché + captures).
- `.variations` sur la nouvelle forme : refus en français (`VARIATIONS_UNSUPPORTED`).
- Revue (`code-reviewer` Opus) : une valeur interdite approchée à côté d'une famille
  (`ln|x³ − 2| + tan x`) sortait avec seize décimales ; refus rétabli (`excludeIsolatedPoints`).

**Laissé, sans saisie de l'Atelier qui y mène** (revue) :

- `union` de deux exclusions dont les seuls points communs sont des isolés rend la première
  (`algebra.ts`, repli après `commonPeriodicPoints` → `null`) ; attendu ℝ ∖ {ces isolés}.
- `intersect(tan, ℝ ∖ {√2})` rend la famille sans √2 (repli approché, déjà sur `main`) ;
  `excludePoints(tan, [3, √2])` garde √2 mais ne range pas le texte.
- « Comment ? » n'a pas d'étapes pour les réponses nouvelles (`sameSet` de
  `pedagogical-domain/dispatch.ts` ne lit qu'une famille) : la réponse sort seule.
- `detect-mistakes` ne voit pas un point isolé oublié par l'élève.
