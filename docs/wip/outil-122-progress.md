# Chantier `outil-122` — étapes de `.simplifier` pour un calcul de nombres

## Reprendre ici

_Mis à jour le 2026-12-13, code écrit, corrections de revue en cours._

- **État** : phase 0 validée ; code commité (`4c5b227d97`, `9661dd5d12` : `number-calculation.ts`, branché dans `pipeline.ts`, note dans `conduite/line.ts`) ; revue Opus faite (§ 4) ; corrections confiées à un agent `mathast-expert` (peut-être déjà commitées : `git log origin/main..HEAD`) · **Prochaine action** : vérifier ses commits, relancer `e2e/verifs/atelier-calcul-de-nombres.spec.ts` (`VERIFS_PORT=5176 pnpm test:verifs <spec> --project=ordi-chrome`, serveur de dev du worktree sur 5176), suites ciblées, puis PR → `pnpm pr:merger` · **En attente de David** : rien · **Pièges en cours** : `binom(10;2)` tapé à la console n'avait pas d'étapes (test à l'écran rouge, à corriger) ; serveur de dev du worktree sur le port 5176 à arrêter (`lsof -ti tcp:5176`) · **Worktree / branche** : `../ubumaths-wt-outil-122`, `feat/outil-122`

## 1. L'outil

`docs/wip/outils-manquants.md` n° 122 (décision de David du 2026-12-13, `fusion-moteurs-progress.md` § 3.4 et 3.9) : sans étape du moteur pédagogique, `.simplifier` montre le nombre d'un calcul sans lettre, mais sans rien expliquer (`pedagogical-simplify/without-steps.ts`). L'outil : les étapes de ces calculs.

Mesuré le 2026-12-13 (`generatePedagogicalSimplifySteps`, `intent: 'auto'`, lycée) : **0 étape** pour `arctan(1)`, `arcsin(1/2)`, `1/(√2 − 1)`, `10!/6!`, `5!`, `binom(10, 2)`, `(3 + i)/(2 − i)`, `1/i`. Existe déjà : `cos(π/3)` → `1/2` (`cos-remarkable-value`), `1/√2` → `√2/2` (`tidy-terms`), `(3 + i)(2 + i)` → `5 + 5i` (3 étapes de développement). `rationalize-conjugate` a un libellé (`descriptions-fr.ts`, `intent-rules.ts`) mais aucune règle du moteur pédagogique ne l'émet.

Réponses actuelles (sans étape) : `arcsin(2)` et `arctan(2)` restent écrits ; `20!` reste écrit ; `binom(2, 5)` → `0` ; `(1 + i)/(1 − 2i)` → `−1/5 + 3/5 i` ; `1/∛2` reste écrit ; `1/(√3 − √2)` → `√2 + √3` ; `arccos(−1/2)` → `2π/3`.

## 2. Phase 0 (validée par David le 2026-12-13, « je valide »)

**A. Valeurs remarquables des réciproques.** `arctan(1)` → une étape « Valeur remarquable : tan(π/4) = 1, donc arctan(1) = π/4 » → `π/4` ; `arcsin(1/2)` → `π/6` ; `arccos(−1/2)` → `2π/3` (arccos dans [0 ; π]). Table : arcsin, arccos de 0, ±1/2, ±√2/2, ±√3/2, ±1 ; arctan de 0, ±1, ±√3, ±√3/3. Limite : `arctan(2)` reste écrit. Erreur : `arcsin(2)` reste écrit, « arcsin(2) n'existe pas : 2 n'est pas entre −1 et 1 ».

**B. Racine chassée d'un dénominateur numérique.** `1/(√2 − 1)` → « on multiplie en haut et en bas par la quantité conjuguée √2 + 1 » → `(√2 + 1)/((√2 − 1)(√2 + 1))` → « (a − b)(a + b) = a² − b² » → `(√2 + 1)/(2 − 1)` → `1 + √2`. Limite : `2/(√3 + 1)` → `2(√3 − 1)/2` → `√3 − 1` ; `1/(√3 − √2)` → `√3 + √2`. Hors outil : `1/∛2` reste écrit.

**C. Factorielles et coefficients binomiaux.** `10!/6!` → « 10! = 10 × 9 × 8 × 7 × 6! » → `(10 × 9 × 8 × 7 × 6!)/6!` → « on simplifie par 6! » → `10 × 9 × 8 × 7` → `5040`. `5!` → `5 × 4 × 3 × 2 × 1` → `120`. `binom(10, 2)` → « binom(n, k) = n(n−1)…(n−k+1)/k! » → `(10 × 9)/(2 × 1)` → `45`. Limite : `0!` → `1` (« par convention, 0! = 1 ») ; produit écrit en entier jusqu'à 10! ; au-delà une étape « on calcule » ; **`20!` reste écrit** (comme aujourd'hui). Erreur : `(1,5)!` reste écrit, « la factorielle ne s'applique qu'à un entier positif ».

**D. Quotient de complexes.** `(3 + i)/(2 − i)` → « on multiplie en haut et en bas par le conjugué 2 + i » → `((3 + i)(2 + i))/((2 − i)(2 + i))` → numérateur `5 + 5i` (étapes de développement existantes), dénominateur « (a − bi)(a + bi) = a² + b² » → `5` → `1 + i`. Limite : `1/i` → par −i → `−i` ; `(1 + i)/(1 − 2i)` → `(−1 + 3i)/5` → `−1/5 + 3/5 i`. Erreur : dénominateur nul → refus actuel gardé.

## 3. Découpage (validé)

Une seule PR, ordre D → B → A → C (D et B partagent « multiplier par le conjugué »).

## 4. Revue Opus (2026-12-13)

Aucune valeur fausse (≈ 50 cas sondés). À corriger : (1) lenteur, `factorialChain` calcule n! en BigInt avant de tester n (`300000!/299995!` → 29 s) ; (2) note fausse par comparaison stricte de flottants (`(log₅ 125)!` → « ne s'applique qu'à un entier positif ») ; (3) `binom(10;2)` tapé : 45 sans « Comment ? » ; mineurs : argument recopié (« cos(0) = 6/6 »), développement sauté pour `(1+√2)/(1−√2)`.

À l'écran (Chrome, 2026-12-13) : étapes de `(3+i)/(2−i)`, `2/(√3+1)`, `arccos(−1/2)`, `10!/6!` lues et justes, formules rendues ; note de `arcsin(2)` affichée.

## Historique

- 2026-12-13 : lot réservé (`d6c7edf44d`), worktree ouvert, mesure du § 1.
