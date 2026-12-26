---
title: Lot d'écarts mathast-divers-2
date: 2026-12-26
status: en cours
---

# Lot d'écarts `mathast-divers-2`

## Reprendre ici

_Mis à jour le 2026-12-26, avant la première PR._

- **État** : L171, L181, C55, C60, C66, tous les écarts codés et testés.
- **Prochaine action** : merger la PR (revue Opus faite, constats corrigés), puis clore le lot (étape 7 de `/prendre-lot`).
- **En attente de David** : rien.
- **Pièges en cours** : aucun.
- **Worktree / branche** : `../ubumaths-wt-ecarts-mathast-divers-2`, `fix/ecarts-mathast-divers-2`.

## Vérification des écarts (2026-12-26)

| Écart | Constat rejoué                                                                                                                                     |
| ----- | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| V271  | Vrai : ∫₀² ax dx finit sur `a×2²/2 − a×0²/2`, étape avant = après. ∫₋₁¹ 1/x^0,4 rend `−5/3 ⁵√((−1)³) + 5/3`.                                       |
| V275  | Vrai pour `e^{\ln(-1/2)}` (LaTeX) ; `e^{ln(-1/2)}` reste écrit.                                                                                    |
| V276  | Deux points vrais (« e ≠ 0 », 1,2599… au lieu de ∛2). Le 3ᵉ (explication de l'inéquation rationnelle) est déjà corrigé (`71eeaee61e`).             |
| V294  | Vrai, aussi pour `{1;2}` au lieu de `{1;3}`.                                                                                                       |
| L170  | Vrai : `ln(0,1)` → `−ln 2 − ln 5`.                                                                                                                 |
| L171  | Vrai pour `6\div2`, `6/2`, `6:2`. Corrigé : même exigence que `isQuantityValueLatex`.                                                              |
| L176  | Périmé : `2^x y` et `(-1)^n u(n)` s'écrivent avec une espace et se relisent (V97, V161).                                                           |
| L181  | Vrai. Corrigé : inéquation partielle sur ℝ → résolue sur l'intervalle seul ; puissance de nombre hors de la borne de degré (400 chiffres au plus). |
| M74   | Périmé : `simplifyKeepingDomain` déjà supprimée (chantier fusion-moteurs) ; `simplifiedKeepingDomain`, elle, sert.                                 |
| C55   | Vrai, corrigé : l'exemple est `sec`, pas `tan`.                                                                                                    |
| C60   | Vrai, corrigé.                                                                                                                                     |
| C66   | Vrai, corrigé.                                                                                                                                     |

## Phase 0 proposée à David (2026-12-26, réponse attendue)

1. **V271** : la dernière étape d'une intégrale à paramètre rend la valeur de la ligne du résultat (∫₀² ax dx → `2a`, ∫₀ᵃ eˣ dx → `eᵃ − 1`) ; pas d'étape « Valeur » quand rien ne change (`b² − a²`). ∫₋₁¹ 1/x^0,4 : refus « n'est pas définie sur [−1 ; 1] », comme `x^0,4`.
2. **V275** : ln(a/b) = ln a − ln b seulement si a et b ne sont pas des nombres négatifs ou nuls ; `e^{ln(−1/2)}` et `ln(−1/2)` restent écrits.
3. **V276** : jamais de condition sur e (« pour x ≠ 0 » seul) ; un point connu seulement en décimal n'est plus proposé à recopier (« pour x³−2 ≠ 0. »).
4. **V294** : ensembles de points, « Une valeur de l'ensemble est incorrecte. » au lieu de la borne.

### Réponses de David (2026-12-26)

- **V275** : un message d'erreur, comme pour `2/0`. `.simplifier` refuse un calcul sans valeur avec la
  phrase du calcul seul (`ln(-1/2)`, `√(-4)`, `tan(π/2)`, `2/0`, qui n'affichait rien ou « Je n'ai pas
  su lire »). `arcsin(2)` et `(1,5)!` gardent leur note (outil 122).
- **V276.1** : à corriger. Fait pour toute constante non nulle (`e`, `√2`).
- **V276.2** : choix A, la racine exacte. Fait pour les racines cubiques (`∛2`, `∛(5/2)`), lues aussi
  dans `avec` / `dans`. `x⁴ − 2` et `x³ − x − 1` gardent le décimal.
- **V271** : les trois changements validés. Valeur réduite par `reduced` (ou développée si plus
  court), pas d'étape « Valeur » qui recopie sa ligne, refus quand f n'existe pas sur toute une
  partie de [a ; b] (`undefinedStretch`) ; `x^{2/5}` et `⁵√(x²)`, définis sur ℝ, gardent leur valeur.
- **V294** : validé, « Une valeur de l'ensemble est incorrecte. » ; une seule valeur : « La valeur de
  l'ensemble est incorrecte. ». Pour un intervalle : « La valeur d'une borne est incorrecte. ».
- **L170** : choix A, le décimal tapé reste (`ln(0,1)`).

Question suivante, à part : **L170**, écriture de `ln(0,1)` (aujourd'hui `−ln 2 − ln 5`).

## Revue Opus (2026-12-26)

- Corrigés : `∛(1/8)` au lieu de `1/2`, `ln(10^{-400})` refusé à tort, `(-9)^{1/2}`, `1/(x-x)` et
  `arcsin(2)+1/0` encore acceptés ou muets.
- Laissés, valeurs justes, dits à David : `0,5 ln(0,1)` et `ln(0,1)+0,5` découpent encore le
  logarithme (règle Q22) ; `log(0,02)` aussi ; ∫₋₁¹ 1/⁵√(x²) s'écrit avec `⁵√((−1)³)`.
