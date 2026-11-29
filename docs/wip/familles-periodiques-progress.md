---
title: Familles périodiques — une forme commune au domaine et au solveur
date: 2026-11-29
status: phase 0 validée, ADR 0047 proposé, en attente de David
---

# Familles périodiques : une forme commune au domaine et au solveur

## Reprendre ici

_Mis à jour le 2026-11-29, après l'écriture de l'ADR 0047 (proposé)._

- **État** : phase 0 validée par David (2026-11-29, « je te suis » sur les quatre recommandations, détail en bas). Aucun code. V143 et V144 inscrits au registre ; note posée dans `ecarts-lots.md` (le lot `mathast-second-degre` attend ce chantier).
- **Prochaine action** : après le oui de David sur l'ADR 0047 (`docs/adr/0047-familles-periodiques-forme-commune.md`, statut « proposée » → « acceptée », ligne dans `docs/adr/README.md`) : preuves rouges (L117, V138, V143, V144 dans `tests/ecarts/mathast.test.ts`), puis étape 1 du découpage (brique `mathAST/periodic-points/` + changement de forme sans changement de réponse) par `mathast-expert`, revue `code-reviewer` en Opus.
- **En attente de David** : valider l'ADR 0047, deux points surtout : (a) `PeriodicExclusion` change de forme sur place (tous les lecteurs repris) plutôt qu'un type frère ; (b) découpage en trois PR (brique sans changement de réponse, domaine, solveur). Numéro 0047 car 0046 est pris dans un autre worktree, non mergé.
- **Pièges en cours** : le domaine n'appelle pas le solveur (le solveur appelle déjà `computeDomain` : boucle) ; deux `mergePeriodicFamilies` (`solve/periodic.ts` en valeurs approchées, `domain/periodic-families.ts` en fractions exactes) ; écriture « du manuel » du solveur à ne pas casser (`displayFamilies`, 2kπ/3) ; sondes par `runInput` dans un test vitest (l'Atelier a besoin des runes), jamais `pnpm math` ; preuves par `ECARTS_PREUVES=1 pnpm exec vitest run --project ecarts …`.
- **Worktree / branche** : `../ubumaths-wt-familles-periodiques` · `feat/familles-periodiques`.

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
