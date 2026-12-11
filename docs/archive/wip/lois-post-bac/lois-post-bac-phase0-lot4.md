# Phase 0 — lot 4 du chantier `lois-post-bac` : lois hypergéométrique, de Fisher, gamma, bêta

_Rédigée le 2026-12-08, après #3786 (lot 3 complet). **Validée par David le 2026-12-08** (« je valide tes recos » : noms de Q-L4-1 tels que proposés, (a) pour Q-L4-2 à Q-L4-4). Journal : [lois-post-bac-progress.md](lois-post-bac-progress.md)._

Le lot 4 est l'« ensuite » de D3 : quatre lois de plus, **court** (choix de David du 2026-12-08 : lot
4 complet mais court, puis clôture du chantier). Pas de nouvelle représentation, pas de nouveau test :
test F, ANOVA, test exact de Fisher restent « plus tard » (D8).

## Ce qui existe déjà (relevé du 2026-12-08, dans le code)

- Le calcul difficile est fait (L1a, `statistics/special-functions.ts`) : `gammaRegularized` (gamma
  incomplète) et `betaRegularized` (bêta incomplète), précises dans les queues. Fisher et bêta s'en
  servent directement, gamma aussi (le khi-deux en est un cas : χ²(ν) = Γ(ν/2 ; 1/2)). Les quantiles
  (`tails.ts`) se cherchent par la même méthode que pour Student et le khi-deux.
- Une loi à densité branchée dans le registre (`mathAST/cli/core/law-commands.ts`) et le bloc
  ` ```loi ` reçoit d'office : courbe, E, V, σ, `P(…)` tapé seul, quantile `P(X ⩽ ?) = 0,95`, aire
  coloriée et ses poignées, fonction de répartition et son curseur, paramètres au curseur,
  déclaration à l'écriture du cours (`X ~ …`, `X suit …`).
- Une loi **finie** (tableau, binomiale) reçoit aussi : valeurs exactes en fractions, tableau et
  bâtons, somme `S = X + Y`, `.test adéquation ; L ; X`, tirages (`.confiance X`, `.échantillons X`).
- Student et khi-deux sont **refusés** aux tirages (`atelier/law-draw.ts`) et à la somme.

## 1. Les quatre lois

**Écriture proposée** (Q-L4-1, Q-L4-2) :

| Loi              | Commande                     | Dans un bloc                            | Paramètres                                         |
| ---------------- | ---------------------------- | --------------------------------------- | -------------------------------------------------- |
| Hypergéométrique | `.hypergéométrique X 32 4 5` | `X ~ H(32 ; 4 ; 5)`                     | N individus, dont K succès, n tirages sans remise  |
| Fisher           | `.fisher F 3 20`             | `F ~ F(3 ; 20)` ou `F ~ Fisher(3 ; 20)` | d₁ > 0, d₂ > 0 (degrés de liberté)                 |
| Gamma            | `.gamma G 2 3`               | `G ~ Γ(2 ; 3)` ou `G ~ gamma(2 ; 3)`    | forme k > 0, **intensité** λ > 0 (Γ(1 ; λ) = E(λ)) |
| Bêta             | `.bêta Y 2 5`                | `Y ~ Bêta(2 ; 5)` ou `Y ~ beta(2 ; 5)`  | a > 0, b > 0                                       |

Sans accents : `.hypergeometrique`, `.beta`. **Jamais `B(2 ; 5)` pour la loi bêta** : `B(n ; p)` est
la binomiale.

### Hypergéométrique

- **Nominal** : `.hypergéométrique X 32 4 5` → « X suit H(32 ; 4 ; 5) : 5 tirages sans remise parmi
  32 individus dont 4 succès ; X compte les succès », valeurs de 0 à 4, tableau et bâtons **exacts en
  fractions** (P(X = 1) = 2 925/7 192 ≈ 0,407), E(X) = 5 × 4/32 = 5/8,
  V(X) = n (K/N)(1 − K/N)(N − n)/(N − 1) = 945/1 984.
- Comme une loi finie : somme `S = X + Y`, `.test adéquation ; L ; X`, tirages `.confiance X`,
  `.échantillons X`, quantile `P(X ⩽ ?) = 0,95` (plus petit k).
- **Approximation** par la binomiale (Q-L4-3) : `.approcher X par B` → B(n ; K/N), les deux lois
  superposées, l'écart dit ; la condition usuelle « n ⩽ N/10 » rappelée, non remplie dite en tête
  (comme les conditions des approximations du lot 1).
- **Limite** : valeurs possibles de max(0, n − (N − K)) à min(n, K) (`H(10 ; 8 ; 5)` : de 3 à 5) ;
  K = 0 ou K = N : loi certaine, dite ; n = N : X = K, dite. N au plus 1000 (comme la binomiale
  exacte, `BINOMIAL_MAX_N`) ; au-delà, refus qui dit la borne.
- **Erreur** : paramètres non entiers, négatifs, K > N ou n > N → « H(N ; K ; n) : N, K, n entiers,
  K ⩽ N et n ⩽ N ».

### Fisher

- **Nominal** : `.fisher F 3 20` → la courbe sur [0 ; +∞[, E(F) = d₂/(d₂ − 2) = 10/9, V(F) écrite
  (formule usuelle). `P(F > 3,1) ≈ 0,050`, `P(F ⩽ ?) = 0,95` → 3,098.
- **Limite** : E(F) n'existe pas pour d₂ ⩽ 2, V(F) pour d₂ ⩽ 4 (dit, comme Student) ; d₁ < 2 : la
  courbe monte au-delà du cadre en 0 (comme χ²(1)) ; degrés non entiers acceptés (comme Student,
  Q-L1-2).

### Gamma

- **Nominal** : `.gamma G 2 3` → la courbe sur [0 ; +∞[, E(G) = k/λ = 2/3, V(G) = k/λ² = 2/9.
- **Limite** : k < 1 : courbe qui monte au-delà du cadre en 0 ; k = 1 : c'est E(λ), dit sous la loi
  (« Γ(1 ; 3) est la loi exponentielle E(3) ») ; λ = 1/2 et k = ν/2 : « c'est χ²(ν) », dit aussi.

### Bêta

- **Nominal** : `.bêta Y 2 5` → la courbe sur [0 ; 1], E(Y) = a/(a + b) = 2/7,
  V(Y) = ab/((a + b)²(a + b + 1)) = 10/392 = 5/196.
- **Limite** : a < 1 ou b < 1 : la courbe monte au-delà du cadre au bord ; a = b = 1 : « c'est la loi
  uniforme sur [0 ; 1] », dit.

### Pour les trois lois à densité

- Tirages et somme **refusés**, comme Student et le khi-deux (Q-L4-4), message qui le dit.
- **Erreur** : paramètre nul ou négatif → « Γ(k ; λ) : k et λ sont des nombres strictement
  positifs » (même phrase pour F et Bêta) ; au-delà de 1 000 000 → refus qui dit la borne ; lettre
  déjà prise : même refus que les autres lois.

## 2. Découpage (3 PR)

1. **L4a — calcul** (`src/lib/statistics/`, tests seuls) : densité, répartition, queues, quantiles des
   quatre lois ; hypergéométrique en fractions ; valeurs de référence SciPy dans `tests/fixtures/`.
2. **L4b — les quatre lois dans l'Atelier** : registre, bloc ` ```loi `, déclaration `X ~ …`,
   catalogue et aide ; tout ce que la loi reçoit d'office (§ « existe déjà ») vérifié à l'écran.
3. **L4c — l'hypergéométrique avec les lois finies** : somme, test d'adéquation, tirages,
   approximation par la binomiale (si Q-L4-3 (a)).

Doc (`atelier-syntaxe.md`, `statistiques.md`) dans chaque PR. Puis **clôture** du chantier :
versement, archivage du journal, mesures de l'étude Rust/WASM.

## Ce qui n'est pas dans le lot 4

Test F (comparaison de deux variances), ANOVA, test exact de Fisher (D8, « plus tard ») ; tirages de
Fisher, gamma et bêta ; Pascal, Weibull, log-normale, Cauchy (D8, « plus tard »).

## Questions à David — tranchées le 2026-12-08

Réponse de David : « je valide tes recos ». Q-L4-1 : les noms proposés ; Q-L4-2 : `H(N ; K ; n)` et Γ(forme ; intensité λ) ; Q-L4-3 et Q-L4-4 : (a).

- **Q-L4-1** : les noms du § 1 vous vont-ils (`.hypergéométrique`, `.fisher`, `.gamma`, `.bêta` ;
  `H(…)`, `F(…)`, `Γ(…)`, `Bêta(…)`) ?
- **Q-L4-2** : l'ordre des paramètres, qui change selon les livres :
  - hypergéométrique : (a) `H(N ; K ; n)` = (taille de la population, nombre de succès, nombre de
    tirages), la réponse le redit en phrase (recommandé) ; (b) `H(N ; n ; p)` des classes prépa, avec
    p = K/N ;
  - gamma : (a) Γ(forme ; **intensité** λ), pour que Γ(1 ; λ) soit le E(λ) de l'Atelier
    (recommandé) ; (b) Γ(forme ; **échelle** θ = 1/λ), celle de SciPy et de nombreux livres anglais.
- **Q-L4-3** : approcher l'hypergéométrique par la binomiale (`.approcher X par B`) : (a) oui, à L4c
  (recommandé : c'est la raison d'être de cette loi en BTS et en prépa) ; (b) non.
- **Q-L4-4** : tirages de Fisher, gamma, bêta (`.confiance X`, `.échantillons X`) : (a) refusés comme
  Student et le khi-deux (recommandé : le lot reste court) ; (b) acceptés.
