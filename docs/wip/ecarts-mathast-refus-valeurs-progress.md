# Lot d'écarts `mathast-refus-valeurs`

## Reprendre ici

_Mis à jour le 2026-12-06, PR 2 prête à pousser (boucle trouvée, vérifiée à l'écran)._

- **État** : PR 2 (V170 à V173, calcul sûr par encadrement) codée, revue Opus corrigée ; boucle
  sans fin trouvée et corrigée (§ PR 2 — revue, point 6), écriture lente d'une valeur hors
  d'échelle corrigée (point 7). Suite serveur entière verte, sauf un test de grille sensible à la
  charge (point 7) ; vérifiée à l'écran (§ PR 2 — à l'écran).
- **Prochaine action** : revue Opus du commit c980a1e9a2 → merge `origin/main` → push, PR,
  `pnpm pr:merger`.
- **En attente de David** : retirer `src/lib/mathAST/cli/web/__tests__/tmp-prof/` (fichier de
  mesure non suivi ; `rm` est dans la liste `ask`).
- **Pièges en cours** : `>>` sur un négatif arrondit vers −∞ (`scaledProduct`) ; la preuve
  `tests/ecarts` ne tourne qu'avec `ECARTS_PREUVES=1 … --project ecarts` ; `timeout` sur `pnpm
exec vitest` laisse des workers : `pkill -9 -f "<worktree>/node_modules/.*vitest"`.
- **Worktree / branche** : `ubumaths-wt-ecarts-mathast-refus-valeurs-approchees` ·
  `fix/ecarts-mathast-refus-valeurs-approchees`.

---

## Sonde du 2026-12-06

Par `pnpm math` (conduite de l'Atelier) et `WebReplEngine.executeTyped` (registre, pour les
valeurs approchées et les degrés).

| Écart | Saisie                                | Réponse aujourd'hui                                 | Verdict       |
| ----- | ------------------------------------- | --------------------------------------------------- | ------------- |
| V168  | `sqrt(-1)`, `sqrt(-4)+1`              | « Le résultat n'est pas un nombre réel. »           | déjà corrigé  |
| V169  | `ln(0)`, `ln(-2)`                     | « Le logarithme n'est défini que pour un nombre … » | déjà corrigé  |
| V175  | `tan(90)` en degrés                   | « tan n'est pas définie en cette valeur (…) »       | déjà corrigé  |
| V170  | `ln(1+10^(-12))`                      | approchée 1,0001 × 10⁻¹²                            | toujours vrai |
| V171  | `e^(10^(-10))-1`                      | approchée 1 × 10⁻¹⁰ déclarée exacte                 | toujours vrai |
| V172  | `tan(1.5707963)`                      | approchée 37320539,6344                             | toujours vrai |
| V173  | `floor(e^40)`, `floor(1-π·10^(-20))`  | 235385266837019168, 1                               | toujours vrai |
| V174  | `f(x)=x^2` puis `f(1,5)=2,25`         | false (`1,5^2=2,25` : true)                         | toujours vrai |
| V193  | `7 mod -3`, `10 mod 3`                | `7dmo-3`, « Nombre « 3 » écrit après un facteur »   | toujours vrai |
| V213  | `exp(i)`, `ln(2i)`, `ln(i)`, `log(i)` | e, ln(2), 0, 0 (`e^(i)` répond bien e^i)            | toujours vrai |
| V214  | `0*ln(0)`, `ln(0)-ln(0)`, `ln(0)^0`   | 0, 0, 1                                             | toujours vrai |

## Phase 0

Posée et **validée par David le 2026-12-06** (« je valide tes recos ») :

1. **V213** : `exp(i)` répond `e^i` comme `e^(i)` ; `ln(i)`, `ln(2i)`, `log(i)` refusés avec la
   phrase de `ln(−2)`.
2. **V214** : un morceau hors du domaine refuse tout le calcul, même multiplié par 0 ou élevé à
   la puissance 0 (`0×ln(0)`, `ln(0)−ln(0)`, `ln(0)^0`, `arcsin(2)×0` dans la grille).
3. **V193** : `a mod b` se lit `mod(a ; b)`, même priorité que × (`2 + 7 mod 3` = 3) ; reste
   positif comme `mod(…)` (`7 mod -3` = 1).
4. **V174, V170 à V173** (sans choix) : `f(1,5) = 2,25` vrai ; valeurs approchées justes au
   dernier chiffre affiché (`≈ 1,0000 × 10⁻¹²`, « ≈ » pour `e^(10⁻¹⁰) − 1`,
   `floor(e^40)` = 235385266837019985, `floor(1 − π·10⁻²⁰)` = 0), refus plutôt qu'un nombre faux.

## PR 2 — phase 0 bis : le calcul sûr (2026-12-06)

David choisit le **calcul plus précis** (option 2) plutôt que le refus seul : « être sûr des
calculs est une des priorités ». Option 1 (refus seul) écartée.

Sonde complémentaire : `cos(10^30)` → ≈ −1,0000 (faux), `sin(10^22)` → ≈ −0,8522 (juste),
`cos(π/5) − (1+√5)/4` → « = 0 » (le flottant arrondi à une fraction simple), fonctions de la
console : sqrt, cbrt, exp, ln, log, sin, cos, tan, arcsin, arccos, arctan, sinh, cosh, tanh, abs,
floor, ceil, round, sign — toutes couvertes par le calcul sûr.

Principe : la valeur approchée n'est plus lue sur un flottant mais sur un **encadrement** garanti
(π, e, ln, exp, trigo… calculés en grands entiers), resserré tant que le dernier chiffre affiché
n'est pas décidé.

Comportements proposés :

1. **Nominal** : `ln(1+10^(-12))` ≈ 1,0000 × 10⁻¹² ; `e^(10^(-10)) − 1` ≈ 1,0000 × 10⁻¹⁰ (« ≈ »,
   jamais « = ») ; `tan(1,5707963)` ≈ 37320539,5867 ; `floor(e^40)` = 235385266837019985 ;
   `floor(1 − π·10^(-20))` = 0 ; `cos(10^30)` : sa vraie valeur. Les calculs courants (`ln(2)`,
   `√34`, `tan(1,5)`, `e^20`) ne changent pas.
2. **« = » seulement pour une valeur prouvée exacte** (sans π, e, ni fonction transcendante restée
   dans le calcul) ; sinon « ≈ ».
3. **Limite — une valeur nulle que le calcul exact n'a pas reconnue** : l'encadrement reste autour
   de 0 sans jamais trancher → « ≈ 0 » (vrai à toutes les décimales affichées), plus de « = 0 ».
4. **Limite — une partie entière qui tombe pile sur un entier non reconnu** : on ne peut pas
   décider de quel côté → refus « Valeur trop proche d'un entier pour en donner la partie entière
   sûrement. »
5. **Erreur — calcul hors de portée** (un encadrement qui ne se resserre pas assez dans le temps
   donné, argument géant) → refus « Valeur impossible à calculer sûrement. » au lieu d'un nombre.

Phase 0 bis **validée par David le 2026-12-06** (« je valide »). Recos validées ensuite : le
module sort de `cli/` pour `src/lib/mathAST/eval/enclosure/` (tous les outils ; `eval` ne doit pas
importer `cli`), nom « encadrement » (`enclosure`, « intervalle » désigne déjà des ensembles), la
pleine précision de la calculatrice passe aussi par l'encadrement.

## PR 2 — le calcul sûr (2026-12-06)

- Commit 1 : `cli/interval.ts` déménage dans `eval/enclosure/` (aucun changement de comportement ;
  la lecture d'un nombre écrit ne passe plus par `evaluate`).
- `binary.ts` (nombres binaires, arrondis dirigés, précision `p` en paramètre), `arithmetic.ts`
  (encadrements, `Undecided`, `OutOfTime`), `constants.ts` (π de Machin, ln 2), `functions.ts`
  (exp, ln, racines, trigonométrie et réciproques, hyperboliques, parties entières),
  `enclosure.ts` (lecture d'une expression ; `enclosure` garde l'ancien comportement à 256 bits
  pour `bounded-comparison`), `guaranteed.ts` (pilote 256 → 4 096 bits, 250 ms).
- `evaluate.ts` : `evaluateNodeToRationalExactly` (compteur `floats` de la sonde),
  `exactRationalOrNull`, `sureIntegerPart` ; floor/ceil/round exacts sur un rationnel ; notation
  scientifique lue exactement (`1e-12`).
- `approximation.ts` : `guaranteedApproximationOf` / `approximationRefusalOf` derrière
  `approximateDigitsOf` ; `fullPrecisionDigitsOf` par l'encadrement. `web-repl-engine.ts` rend le
  refus. `normalize.ts` : parties entières par `sureIntegerPart`.
- **Trouvé en route** (défaut du calcul EXACT, antérieur) : `getRationalExponent` et l'indice de
  `normalizeSqrt` lisaient les entiers par `parseInt`/`parseFloat` — `e^{10^{-30}}` devenait une
  racine d'indice 1000000000000000019884624838656. Lus en entiers exacts.
- Pièges rencontrés : un `>>` sur un terme négatif arrondit vers −∞ (la série de ln bouclait sur
  −1 : `scaledProduct` tronque vers 0, et chaque boucle de série regarde l'heure) ; un remplacement
  scripté dans `normalize.ts` s'est posé deux fois (branche `abs` aussi) — corrigé.
- Tests : `eval/enclosure/__tests__/garanti.test.ts` (références `bc -l`, deux de mes références
  tapées étaient fausses, corrigées par `bc`), `cli/web/__tests__/valeur-garantie.test.ts` ;
  tests qui affirmaient l'ancienne limite mis à jour (`calculatrice-k0` : tan(1,5707963) a ses 15
  chiffres, cos(10^30) et floor(e^40) ont un champ ; `mode-decimal` : 37320539,5867). Preuves V170
  à V173 retirées de `tests/ecarts/`, lignes barrées au registre.
- mathAST + conduite + atelier : 36 849 tests verts ; `check:incremental` 0 ; cliquet tenu.

## PR 2 — revue Opus et corrections (2026-12-06)

Aucune valeur fausse par le chemin de l'Atelier (60 encadrements comparés à `bc -l` à 300
chiffres, `floor(e^1000)` juste sur 435 chiffres, calculs courants inchangés, 0 à 9 ms).
Corrigés, avec un test par contre-exemple (`valeur-garantie.test.ts`) :

1. **Important** — `add` (`binary.ts`) supposait des mantisses de p bits au plus ;
   `floor(2^1000) + 2^1000·π` sortait de l'encadrement (3,3662 × 10³⁰¹ au lieu de 4,4378). Chaque
   terme est d'abord arrondi à p bits dans la direction de la borne.
2. **Important** — `min`/`max` (`evaluate.ts`) passaient par le flottant sans être comptés :
   `min(1/3;1)·3 − 1` → « = −1 × 10⁻¹⁶ ». Calculés sur les rationnels ; l'encadrement prend
   `min`/`max` à n arguments.
3. Mineur — `(−2)^(1/65)` (racine impaire d'indice > 64 d'un négatif) refusée : ⁿ√−x = −ⁿ√x.
4. Mineur — un flottant qui lève (`ln(10^400)`) n'essayait pas l'encadrement : 921,0340.
5. Laissé, noté : le résultat dépend de l'horloge (250 ms) ; aucun cas courant au-delà de 9 ms.
   Remarque : `round` de l'arbre brut arrondit la moitié vers le haut (−2,5 → −2), `normalize`
   loin de zéro (−3) — antérieur (`Math.round`), hors lot.
6. **Trouvé après la revue — boucle sans fin** : `required-form-exact-reduced.test.ts`
   (`\sqrt{10^{38}+1}`) ne finissait pas. `normalizeSqrt` lit désormais le radicande en entier
   exact ; `extractPerfectPower` (`normal/radical.ts`) cherchait les facteurs par division
   d'essai jusqu'à √n — 10¹⁹ divisions (sur main, le flottant 1e38, aux petits facteurs, passait
   vite mais faux). Division d'essai bornée à 10⁶ (factorisation entière jusqu'à 10¹², comme
   avant), puis reste puissance exacte extrait. Une saisie d'élève aurait bloqué le serveur.
   Trouvé par balayage dossier par dossier (`src/lib/questions` seul au-delà de 240 s).
7. **Trouvé après la revue — `exact-trop-long.test.ts` rouge** : `sqrt(2)^40000000` 660 ms
   (plafond : 300). La valeur garantie était juste, mais `decideDigits` écrivait les bornes par
   leur fraction exacte (20 millions de bits, puis 10^6020599). Au-delà de 2^±4096 :
   `decimalScaled` (`arithmetic.ts`) divise l'encadrement par 10^k, la mantisse s'écrit seule
   (1 ms ; −π^5000, e^−20000 comparés à `bc -l`). Sous la charge de la suite entière,
   `tabuler.test.ts` (« deux colonnes… ») a rendu « ≈ 3 » : budget de 20 ms d'une case de la
   grille (`EXACT_BUDGET_MS`, antérieur) ; même durée que main seul (94 / 93 ms) — non lié.

## PR 2 — à l'écran (2026-12-06, lien du tailnet, Claude dans Chrome)

- Console de l'Atelier : `floor(e^40)` = 235385266837019985 ✓ ; `floor(4*sin(π/10)-sqrt(5))` →
  « Valeur trop proche d'un entier… » (refus validé) ✓ ; `sqrt(10^38+1)` répond aussitôt ✓.
- Grille (Données) : `=sqrt(2)^40000000` → « trop grand… (≈ 8,1899 × 10^6020599) » ✓.
- **Hors lot, antérieur (la grille recalcule en flottant une case à écriture exacte,
  `engineValue`, `formula.ts` non touché)** : `=ln(1+10^(-12))` s'écrit « ≈ 0 » (registre :
  1,0000 × 10⁻¹²) ; `=-(π^5000)` → « Je n'ai pas su calculer cette formule » (registre :
  −5,6152 × 10²⁴⁸⁵). À inscrire au registre si David le veut.

## PR 1 — refus et lecture (2026-12-06)

- **V214** : `domainRefusalIn` (`cli/core/value-refusal.ts`) essaie seul, en décimal, chaque appel
  sans variable avant le calcul exact ; appelé par `executeTyped` (et donc la grille par le
  registre). Une expression avec `i` n'est pas jugée (calcul de complexes, revue de C10c).
- **V213** : `normalize` laisse `exp`, `ln`, `log` d'un complexe opaques (avant : coefficient de i
  seul) ; `exp(i)` s'affiche `e^i` par `toEulerPowers` ; `ln`/`log` d'un complexe refusés par
  `domainRefusalIn`.
- **V174** : la comparaison algébrique de la console (`=`) recevait `g(1/2)` non déplié ; elle
  déplie les fonctions de la session.
- **V193** : jeton `MOD` du parseur maison (`mod` seul, sans `(`), priorité de × ; le détecteur
  de format envoie `mod` au parseur maison.

## PR 1 — revue Opus (2026-12-06)

1. **Bloquant — `domainRefusalIn` refuse sur un arrondi du flottant** : `arccos(2cos(π/3))`,
   `sqrt(1-2cos(π/3))`, `sqrt(1-sin(π/4)^2-cos(π/4)^2)` → refus (main : 0). Correction : garder le
   décimal comme filtre, confirmer par `evaluate(call, { mode: 'exact' })` (refus seulement si
   l'exact est aussi impossible / reste hors domaine). Ajouter ces trois saisies aux tests.
2. **Bloquant — `normalize` 2c rend `exp`/`ln`/`log` d'un complexe opaques sans canoniser** :
   `e^(it)=e^(ti)`, `e^(it)*e^(it)=e^(2it)`, `(e^(it))^2=e^(2it)`, `exp(i*t)=e^(i*t)`,
   `exp(i*a)*exp(i*b)=exp(i*(a+b))` → false (main : true) ; `areEquivalent` aussi
   (`e^{ia}e^{ib}` / `e^{i(a+b)}`). Main rendait déjà `exp(2i)` → e^{2i} : le défaut est dans la
   règle qui lit le coefficient de i quand l'argument n'est pas un pur multiple de i (`exp(i)` → e,
   `exp(ln2+i)` → 2e). Corriger cette règle, ne pas toucher `exp` en bloc ; ajouter ces égalités
   aux tests.
3. **Important — `isLogOfComplex` descend dans `abs`** : `ln(abs(i))`, `ln(|3+4i|)` refusés (main :
   0 et ln|3+4i|). Ne pas descendre dans `abs`/`cabs`.
4. Mineurs, même mécanisme, identiques sur main : une expression avec `i` saute le contrôle
   (`i+ln(-1)`) ; le chemin des égalités n'appelle pas `domainRefusalIn` (`0*ln(0)=0` → true,
   `ln(0)=0` → false, alors que `ln(0)<1` est refusé). À trancher : dans PR 1 (peu coûteux pour les
   égalités) ou au registre.

- Vérifié sans finding : `mod` (y compris `mode`, `\bmod`, priorité), V174, temps de calcul.

## PR 1 — corrections de la revue (2026-12-06)

1. `domainRefusalIn` confirme le refus du décimal en exact : refus seulement si l'appel reste dans
   le résultat exact (l'exact rend `ln(0)` tel quel, `arccos(2cos(π/3))` → 0).
2. Cause de V213 trouvée : `isIntegerValue` (normalize) ne regardait pas le facteur i — `exp(i)`
   lu `exp(1)` → e, `ln(i)` lu `ln(1)` → 0. Corrigé là ; la règle 2c (exp/ln/log d'un complexe
   opaques) est retirée. Les cinq égalités d'exponentielles complexes et `areEquivalent` à nouveau
   vraies ; `exp(ln(2)+i)` → 2e^i.
3. `isLogOfComplex` ne descend plus dans `abs`/`cabs` (`ln(abs(i))` = 0).
4. Mineurs : le chemin des égalités appelle `domainRefusalIn` (`0·ln(0) = 0`, `ln(0) = 0`
   refusés, conforme à la phase 0 de V214) ; `i + ln(-1)` inscrit au registre (V224).
