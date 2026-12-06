---
title: Lot d'écarts mathast-solveur
date: 2026-12-06
status: PR 1 (#3716) et PR 2 (#3719) mergées ; PR 3 en cours
---

# Lot `mathast-solveur`

## Reprendre ici

_Mis à jour le 2026-12-06, PR 3 poussée, sans PR ouverte._

- **État** : PR 1 (#3716) et PR 2 (#3719) mergées. PR 3 (V141, V142, V150, V198) codée, revue (opus), important 1 corrigé, poussée sur sa branche ; **PR non ouverte**. V197 clos à part (K9a).
- **Prochaine action** : selon la réponse de David à la question ci-dessous, ouvrir la PR telle quelle, ou garder l'exactitude sur intervalle borné avant.
- **En attente de David** : sin(u) = c, u non affine (sin(x²)) — sur un intervalle borné, accepter des valeurs approchées (√π → 1,7725 ; `.variations sin(x^2) dans [0;2]` sans tableau exact) ou garder l'exact (plus de code : liste exacte transmise au balayage, produit nul compris) ? Signalé aussi : refus générique au lieu de « f′ s'annule une infinité de fois ».
- **Pièges en cours** : sonder par `pnpm math` ; `pi` refusé, taper `\pi`. Famille coupée = `restrictedSolutions` + `droppedPeriodicSolutions`, jamais `periodicSolutions`.
- **Worktree / branche** : `ubumaths-wt-ecarts-mathast-solveur-reste` · `fix/ecarts-mathast-solveur-reste`.

## Sonde du 2026-12-06 (avant tout code)

| Écart | Saisie                            | Réponse aujourd'hui                      |
| ----- | --------------------------------- | ---------------------------------------- |
| V164  | `.résoudre (x-50)*e^(-x) > 0`     | S = ∅                                    |
| V141  | `.résoudre sqrt(x+a)=1`           | contradictoire (S = ∅)                   |
| V142  | `.résoudre x-x=a`, `0x=a`         | contradictoire (S = ∅)                   |
| V145  | `.résoudre tan(x) + 1/tan(x) = 2` | S = {π/4}                                |
| V146  | `.domaine tan(2(x+1))`            | ℝ \ {-0,2146018366… + k·1,5707963…}      |
| V147  | `.résoudre sqrt(x-2)*cos(x)=0`    | S = {2 ; π/2 + kπ}                       |
| V148  | `.résoudre tan(x-1)*sin(2x-2)=0`  | S = {1 + kπ/2}                           |
| V149  | `.résoudre sin(x)/x=0`            | S = {π}                                  |
| V150  | `.résoudre abs(1/x)=2`            | « Je n'ai pas su lire cette expression » |
| V197  | `.résoudre 1/(x^3-3x+1)>0`        | bornes à 16 chiffres                     |
| V198  | `.variations sin(x^2)`            | 3 points critiques sur ℝ                 |

Cas voisins déjà justes (repères) : `.résoudre sqrt(x)=a` → S = {a²}, si a ≥ 0 ; `.résoudre a*x=1` →
« Le résultat dépend de a : donne-lui une valeur (a = 2) pour l'étudier. »

## Phase 0

Questions posées le 2026-12-06 (réponses à recopier ici) :

- **V164 et socle du module de signe — validé par David le 2026-12-06** : dans ce lot,
  (1) signe lu facteur par facteur quand un facteur d'un produit ou d'un quotient résiste aux
  règles (au lieu d'échantillonner le produit entier, dont les valeurs passent sous 10⁻¹⁰) ;
  (2) brancher `signOfSum` (écrit, jamais appelé : `interval-sign.ts` rend « inconnu » pour toute
  somme) ; (3) ajouter « positif ou nul / négatif ou nul » en interne, pour que x⁴ + eˣ > 0 se
  démontre sans les zéros ; (4) règles affine (signe de a à droite de la racine) et trinôme (signe
  de a hors des racines, Δ < 0 : partout).
- **Chantier à part, validé le 2026-12-06** (phase 0 propre, exemples d'étapes à valider) : étapes
  « comme en classe » dans `pedagogical-solve/` pour le produit par une exponentielle, le tableau
  de signes d'un produit de facteurs, « somme de positifs ». Fonctions bornées (2 + sin x) :
  plus tard, aucun cas d'élève.
- **Questions 2 à 11 — toutes les recommandations validées par David le 2026-12-06** :
  - V141 : `sqrt(x+a)=1` → S = {1 − a}, sans condition.
  - V142 : `x-x=a`, `0x=a` → refus « Le résultat dépend de a : donne-lui une valeur (a = 2) pour
    l'étudier. » (comme `a*x=1`).
  - V145 : `tan(x) + 1/tan(x) = 2` → {π/4 + kπ, k ∈ ℤ} ; tan(x+1) → π/4 − 1 + kπ.
  - V146 : `.domaine tan(2(x+1))` → ℝ ∖ {π/4 − 1 + kπ/2, k ∈ ℤ}, exact.
  - V147 : familles filtrées par le domaine, écrites avec ℕ* : `sqrt(x-2)cos(x)=0` →
    {2 ; π/2 + kπ, k ∈ ℕ*} ; `ln(x)sin(x)=0` → {1 ; kπ, k ∈ ℕ*}. Cas trop dur → refus honnête.
  - V148 : membres sur une valeur interdite retirés : `tan(x-1)sin(2x-2)=0` → {1 + kπ, k ∈ ℤ} ;
    `(x-π/2)tan(x)cos(x)=0` → {kπ, k ∈ ℤ}.
  - V149 : `sin(x)/x=0` → {kπ, k ∈ ℤ*} ; `sin 2x/(sin x (x − π/2))=0` → {π/2 + kπ, k ∈ ℤ*} ;
    `sin 2x/(√x sin x)=0` → {π/2 + kπ, k ∈ ℕ}.
  - V150 : `abs(1/x)=2` → {−1/2 ; 1/2} ; `abs(x/(x+1))=x` → {0} ; sinon refus honnête, jamais
    « pas su lire ».
  - V197 : bornes approchées « S ≈ » à 4 décimales (règle de V190).
  - V198 : `.variations sin(x^2)` sur ℝ → refus « f′ s'annule une infinité de fois : donne un
    intervalle » ; avec intervalle, inchangé.

Découpage en PR (proposé) : PR 1 socle du signe (V164) · PR 2 familles périodiques (V145 à V149) ·
PR 3 le reste (V141, V142, V150, V197, V198).

## Journal

### 2026-12-06 — PR 3 : le reste (V141, V142, V150, V198)

- Worktree `ubumaths-wt-ecarts-mathast-solveur-reste`, branche `fix/ecarts-mathast-solveur-reste`.
- **V197** : déjà clos par K9a (chantier calculatrice, `S ≈` à 4 décimales) ; rien à faire ici.
- **V141** : `tryRadicalDecomposition` (`solve.ts`) sautait toute solution sans valeur approchée (`1 − a`) → ∅. Une solution littérale est gardée exacte (u = c^(q/p), c ⩾ 0 : toujours dans le domaine).
- **V142** : `parameterSolveRefusal` lisait le degré sur l'écriture (`x − x` : degré 1, coefficient dominant 1 − 1 = 0, aucun paramètre cité). Degré lu après `simplify` ; degré 0 avec un paramètre → refus « dépend de a » ; `x − x = a − a` reste ℝ.
- **V150** : `tryRationalDecomposition` rappelait `solve` sur la même équation quand la forme canonique n'est pas une fraction (`|1/x| − 2`, fraction DANS une fonction) ; sa garde de profondeur est neuve à chaque appel → RangeError. Garde : forme canonique non fraction et identique → `null` ; le repli valeur absolue (`absolute-value.ts`) résout alors {−1/2 ; 1/2}, {0}.
- **V198** : la cause est dans `solve`, pas dans `.variations` : `tryTrigRecursiveDecomposition` ne gardait que k = 0 de u = α + 2kπ (limite documentée), `sin(x²) = 0` → {0 ; ±√π} présenté comme complet. Faux aussi pour `.résoudre` sur ℝ : `sin(x²) = 1/2`, `cos(√x) = 0`, `sin(1/x) = 0`, `.variations sin(sqrt(x))`. Désormais un échec (sauf |c| > 1 → ∅) : `.résoudre` sur ℝ → « Je ne sais pas la résoudre exactement : donne un intervalle… » ; `.variations sin(x^2)` → « Points critiques : non déterminés … donne un intervalle ». Sur un intervalle borné, le balayage donne les solutions, mais **approchées** (√π et ±√(2π)/2 n'y sont plus exactes : `resoudre-approche-et-points` et `variations-extremums-registre` mis à jour).
- **Écart à la phase 0 (V198)** : phrase validée « f′ s'annule une infinité de fois : donne un intervalle » ; la phrase rendue est le refus générique ci-dessus (même geste demandé). Dire « une infinité » exigerait de démontrer que l'argument n'est pas borné (limites) : non fait, à proposer à David.
- Revue `code-reviewer` (opus) : **important 1** — `√(x/(x + a)) = 1`, `√((x + a)/x) = 1` répondaient ∅ (faux si a = 0 ; `main` débordait de pile). Deux gardes : `tryRadicalDecomposition` rend la main quand la sous-équation est vide et que le radicande cite une lettre ; `tryLiteralParameter` (`literal-parameter.ts`) ne saute plus une solution dont la VALEUR n'existe pas pour ce second membre (x = −ak/(k − 1) en k = 1) : refus. **Important 2** — l'exactitude perdue sur intervalle borné est plus large que √π : `.variations sin(x^2) dans [0;2]` (tableau exact et complet sur `main`) → extremums approchés ; `.résoudre cos(x^2)=1/2 dans [-2;2]` → S ≈ ; grapheur, bornes `numtype` de sin(x²) sur [0 ; 2] (→ non calculées). **Question posée à David.** Mineurs : u borné (`sin(arctan x) = 1/2`) refusé alors que k = 0 suffisait (exotique) ; `.résoudre sin(x^2)=0 dans ]0;+inf[` dit « Je ne sais pas encore résoudre cette équation » (sans proposer d'intervalle) ; règle `trig-recursive-decomposition` morte retirée de `descriptions-fr.ts`.
- Suite `src/lib` : 73 428 verts, 2 rouges de la même cause que l'important 2 (`grapheur/questions-au-registre`, `numtype/precise-bounds`), mis à jour.
- Tests : `ecarts-solveur-reste.test.ts` (19, dont 13 rouges sur `origin/main`, vérifié en remettant les trois sources de `main`) ; `trig-periodic.test.ts` réécrit (il affirmait la limite k = 0).

### 2026-12-06 — PR 2 : familles périodiques (V145 à V149)

- Worktree `ubumaths-wt-ecarts-mathast-solveur-periodiques`, branche `fix/ecarts-mathast-solveur-periodiques`.
- **V146** : `extractLinearForm` rend `2·1` pour le coefficient de `2(x + 1)` ; `createLinearPeriodicExclusion` le lisait non rationnel et passait aux valeurs approchées. `foldedRational` (`domain/compute.ts`) plie l'arithmétique des constantes. Écriture : celle de `tan(2x+2)` aujourd'hui, `−1 + π/4 + kπ/2` (pas `π/4 − 1`, ordre des termes non changé).
- **Module neuf `solve/family-domain.ts`** : le domaine lu en « coupes » (borne inférieure d'un seul intervalle non majoré, familles retirées, points retirés) ; `familyOnCuts` rend la famille entière (privée de familles par la brique) ou restreinte à une base et des rangs ℕ / ℕ* / ℤ*, sinon `null`. Domaine illisible (deux intervalles, borne supérieure, non calculé) → `null`.
- **Type** : `RestrictedSolutionFamily` (`restrictedSolutions`), toujours avec `droppedPeriodicSolutions`, jamais avec `periodicSolutions` : les lecteurs existants voient une famille écartée. `hasPeriodicFamily(result)` (gardée OU écartée) remplace `periodicSolutions` seul dans les lecteurs qui refusent une famille (valeur absolue, paramètre littéral, radical, changement de variable, morceaux, rangs entiers, réciproque ×2) : ils prenaient déjà la liste d'une période de `sin x / x` pour complète.
- **Produit nul (V147, V148)** : coupes du domaine de CHAQUE facteur (`√x tan x` se lit facteur par facteur, pas en entier). Domaine illisible ou famille non écrite → famille écartée, jamais rendue entière par défaut.
- **Quotient (V145, V149)** : quand les chemins existants ne gardent pas la famille, coupes du domaine de l'expression (à défaut de ses morceaux) et zéros des dénominateurs retirés (une famille de pôles elle-même écartée est retirée entière : le surplus est hors du domaine).
- **Affichage** : `k ∈ ℕ*` (texte), `k \in \mathbb{N}^*` (LaTeX). Famille écartée sans écriture → refus « Une infinité de solutions… dans [0 ; 10] » au lieu de la liste d'une période (`sin x / (x − π)` : kπ privé de π, rang 1, aucune écriture validée).
- Statut : une famille (gardée ou écartée) n'est jamais « unique » (`filterSolutionsByDomain`).
- Piège : le numérateur d'un quotient peut rendre une famille ÉCARTÉE (`cos x · √(sin x)`) ; le quotient doit la propager (`periodique-non-borne.test.ts` l'a vu).
- Tests : `familles-coupees-par-le-domaine.test.ts` (23, dont 22 rouges sur `origin/main`, vérifié dans un worktree jetable) ; `points-isoles-et-poles.test.ts` mis à jour (il affirmait `S = {π}`).
- Revue `code-reviewer` (opus) : **important 1** — `… dans [0 ; +∞[` rendait {2 ; 3π/2} (garde `hasPeriodicSolutions` sur `periodicSolutions` seul, régression) → `hasPeriodicFamily`. **Important 2** — `sin x / (x(x − π))` disait « toutes les racines annulent le dénominateur » (antérieur) : la famille reste écartée, liste vide, statut `multiple` ; `filterSolutionsByDomain` et `sign/helpers/zeros.ts` ne la lisent plus comme « aucun zéro ». Mineurs : `analysis/roots.ts` énumère la famille écartée (membres définis et nuls) ; un point retiré sans valeur refuse. Mineur 5 (`{5\pi}/2` en texte) : écrivain texte, antérieur, non traité.

### 2026-12-06 — PR 1 : revue et ouverture

- `merge origin/main` propre ; `check:incremental` 0, cliquet tenu, `docs:check-a-jour` vert ; suite verte (45 600 tests).
- Revue `code-reviewer` (opus) : **important** — `(e^(-x)-e^(-2x))*(x-70) > 0` rendait `complete ]-∞ ; 0[` (faux ; `main` : `partial`). La forme écrite trouve maintenant les zéros 0 et 70 ; sur ]70 ; +∞[ le facteur e^{−x} − e^{−2x} (≈ 10⁻³¹) était lu « nul ». Corrigé dans `sampleSignByFactors` : « nul » d'échantillonnage d'un facteur = « inconnu », et le « nul » du produit entier ne se croit pas non plus → `partial`. Mineur 3 : doc de `determineSignOnInterval` (signe à l'intérieur de l'intervalle).
- **Limite connue, non inscrite au registre** (cas voisin sans cas réel d'élève) : la forme DÉVELOPPÉE écrite `x*e^(-x) - 50*e^(-x) > 0` rend toujours ∅ (même chose sur `main`) ; même cause que V164 (somme minuscule échantillonnée « nulle »). À inscrire si un élève la tape.
