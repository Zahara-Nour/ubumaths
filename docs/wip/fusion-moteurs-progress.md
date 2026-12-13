# Chantier `fusion-moteurs` — finir la fusion de `simplify` et `pedagogical-simplify`

## Reprendre ici

_Mis à jour le 2026-12-13, après #4032 (PR 5 mergée), PR 6 ouverte._

- **État** : #4032 mergée (module `simplify/` retiré) ; PR 6 (code mort, § 3.18) ouverte, `pr:merger` lancé · **Prochaine action** : après le merge, clôture (§ 3.13 : versement, journal archivé, restes dans `archives.md` § Futurs chantiers : hyperboliques jamais montrées, `timeoutMs` de `rewrite` sans effet sur un calcul synchrone, pièges ci-dessous) · **En attente de David** : rien · **Pièges en cours** : étapes d'une ligne de session non branchées (§ 3.8) ; `ln-product` coupe un facteur négatif ; Taylor de `√(ax)` en 1 moins réduit (§ 3.10) ; `sqrt-denominator` ne traite pas `x/(2√x)` ; `√(x²y²)`, `⁴√(x⁴)` non simplifiés ; `areEquivalent(∛x·∛x, ∛(x²))` faux (main aussi, pas de cas réel) · **Worktree / branche** : `ubumaths-wt-fusion-moteurs-code-mort`, `refactor/fusion-moteurs-code-mort`

## 0. Décisions figées — ne pas re-proposer

- [ADR 0007](../adr/0007-un-moteur-quatre-intentions.md) (2026-09-21) : un seul moteur, quatre politiques sur « faut-il développer ? » (`réduire`, `développer`, `auto`, `factoriser`) ; `auto` ne factorise jamais le résultat ; « ce qu'on ne sait pas expliquer, on ne le fait pas ».
- [ADR 0024](../adr/0024-moteur-commun-de-factorisation.md) (2026-10-11) : `factoriser` = noyau exact + stratégies qui racontent.
- [ADR 0032](../adr/0032-la-forme-affichee-se-choisit-par-le-but.md) (2026-10-22) : la forme affichée se choisit par le **but** déclaré par l'appelant ; `tidy` enlève, ne transforme pas ; `normalize` compare et calcule, ne montre pas. Écarté : une fonction unique « écrire un résultat ».
- ADR 0006 : le décideur (`areEquivalent`) a son chemin propre ; la fusion ne peut pas casser la correction des réponses.

## 1. Ce qui est fait (état des lieux du 2026-12-13)

| Étape du plan de septembre                 | État                                                                                                                                                                              |
| ------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1. `tidy` a une voix                       | fait (#396)                                                                                                                                                                       |
| 2. `auto` ne développe plus sans condition | fait le 2026-10-23 (`pedagogical-simplify/reduce-steps.ts`, chantier `simplify-carte`)                                                                                            |
| 3. `auto` ne factorise plus                | fait ; précision de David (2026-10-22) : une étape peut factoriser si le facteur disparaît                                                                                        |
| 4. Bugs `ln(e^x)`, `(e^x)^3`, `3x²+6x+3`   | corrigés — rejoués le 2026-12-13 par `pnpm math` : `x`, `e^{3x}`, `.factoriser` → `3(x+1)^2`                                                                                      |
| 6. `normalize` hors de ce que voit l'élève | fait : `réduire`, `auto`, `développer` sans `normalize` (`expand.ts`, chantier `normalize-usages`, 2026-10-25) ; `canonicalForm` + règle ESLint contre les appels écrits en ligne |
| 5. Renommage `rewrite(node, { toward })`   | **pas fait**                                                                                                                                                                      |

Mesuré le 2026-12-08 : `auto` rend ce que rend `simplify()` sur le panel, sauf 4 lignes où `auto` réduit davantage.

Journaux : `docs/archive/wip/simplify-carte-progress.md`, `docs/archive/wip/normalize-usages-progress.md`, `docs/archive/wip/mathAST/moteur-factorisation-progress.md`. État vivant : `docs/systeme/mathast/README.md` § « Deux moteurs de simplification, et leur fusion » et § « Points ouverts connus ».

## 2. Ce qui reste

1. **`simplify()` sert encore** (9 fichiers l'importent hors tests) : repli de `.simplifier` sans étape (`pedagogical-simplify/under-condition.ts`, `keep-domain.ts`, lus par `simplify.command.ts` et `conduite/line.ts`), Taylor (`taylor/expand.ts`), calculs internes du registre (`cli/core/` : `context-arguments.ts`, `context-calls.ts`, `integral-parameters.ts`, `parameter-refusal.ts`, `piecewise-solve.ts`).
2. **Question à trancher par David, après un relevé des entrées qui tombent dans le repli** : sans étape, l'Atelier garde-t-il l'expression telle quelle (ADR 0007) ou montre-t-il le résultat sans étapes, comme aujourd'hui ?
3. **Renommage** `rewrite(node, { toward: 'reduced' | 'expanded' | 'factored' | 'cleanest' })`, en dernier.
4. **Restes** (README mathAST, points ouverts) : Q29 (`(e^x)^2` tapé → `e^{2x}` par `.simplifier`, à trancher) ; écritures de `développer` (`(x+1)/π` vs `(x+1)/√2`, `√8(x+1)`, ordre des exponentielles) ; conventions d'échec des évaluateurs (lot « 6c » jamais fait) ; `tidy` dans `evaluate` (option B, « plus tard »).
5. **Signalé par l'étude Rust/WASM (2026-12-06)** : la dérivation fait 217 mises au propre pour un arbre de 9 nœuds (`docs/wip/etude-moteur-rust-wasm.md` § 4.3).

## 3. Phase 0

### 3.1 Le repli de `.simplifier` (mesuré le 2026-12-13, `mathast-expert`)

Repli = le moteur pédagogique ne rend aucune étape (ou lève) → `simplify()` donne un résultat sans étapes. 6 068 entrées (corpus du registre, lignes `.simplifier` des tests, panel, réponses des `testSpecs` de `data/` et des migrations ; base de prod non lue) : 3 394 tombent dans le repli, **39 seulement changent l'affichage**, toutes « 0 étape » ; les 44 exceptions (matrices, inéquations, logique) ne changent jamais rien.

| Famille                             | n   | Exemple (repli → tel quel)                                                                                                           |
| ----------------------------------- | --- | ------------------------------------------------------------------------------------------------------------------------------------ |
| A. Calcul numérique exact           | 10  | `10!/6!` → `5040` ; `\binom{10}{2}` → `45` ; `(3+i)/(2−i)` → `1+i` ; `1/(√2−1)` → `1+√2` ; `exp(10000000 ln 2)` → entier géant (V86) |
| B. Racine chassée du dénominateur   | 4   | `1/√x` → `√x/x`                                                                                                                      |
| C. Développement, même dénominateur | 13  | `7y(9−2y)` → `63y−14y²` ; `1−1/e` → `(e−1)/e` ; `4(n+1)/(n+2)` → `(4n+4)/(n+2)`                                                      |
| D. Décimal → fraction               | 4   | `0,25n+45` → `n/4+45`                                                                                                                |
| E. Logarithmes                      | 2   | `3 ln 4` → `6 ln 2`                                                                                                                  |
| F. Pourcentage perdu                | 4   | `100 %` → `1` ; `200/7 %` → `2/7`                                                                                                    |
| G. Divers                           | 2   | `                                                                                                                                    | 5−x | `→` | x−5 | `;`(arctan x−2)/(arctan x−2)`→`1` |

Le repli fabrique aussi le bouton « Simplifier pour … » (23 cas : `ln x − ln x`, `cos x / cos x`…), sans étapes.

### 3.2 Les 9 appelants de `simplify()`, par but (ADR 0032)

- **Montrer, repli de `.simplifier`** : `keep-domain.ts:166`, `under-condition.ts:283`, `conduite/line.ts:2207` → Q-A.
- **Montrer une valeur** : `context-arguments.ts:516` (valeur d'une lettre dans un refus), `context-calls.ts:301` (appel `f(a)` remplacé), `integral-parameters.ts:359` (exposant `a−1+1` → `a`), `taylor/expand.ts:327` (coefficients de Taylor) → proposé : `réduire`.
- **Décider, rien de montré** : `context-calls.ts:83` (dénominateur nul ?), `piecewise-solve.ts:314` (écart exact), `parameter-refusal.ts:117/202/226` → proposé : `canonicalForm` / `normalize`.

### 3.3 Questions posées à David (2026-12-13)

- **Q-A** : sans étape, `.simplifier` montre-t-il le résultat (aujourd'hui) ou garde-t-il l'expression (ADR 0007) ? Par famille (3.1).
- **Q-B** (Q29) : `.simplifier (e^x)^2` rend `e^{2x}` par l'étape « (aᵐ)ⁿ = aᵐⁿ » ; à garder ?

### 3.4 Décisions de David (2026-12-13, « je te suis »)

- **Q-A** : sans étape, `.simplifier` garde l'expression telle quelle (ADR 0007), **sauf le calcul de nombres (famille A)** qui montre le nombre ; le % perdu (famille F) est un bug ; le bouton « Simplifier pour … » ne change pas. Les étapes manquantes du calcul de nombres → `docs/wip/outils-manquants.md`.
- **Q-B** (Q29) : `.simplifier (e^x)^2` → `e^{2x}` est gardé (étape montrée).
- Appels internes : les 4 qui montrent une valeur → `réduire` ; les 3 qui décident → `canonicalForm`.
- Comportements détaillés et découpage en PR : proposés, **en attente de validation**.

### 3.5 PR 1 en cours : la règle montre des trous du moteur pédagogique (2026-12-13)

Code écrit (`pedagogical-simplify/without-steps.ts`, `simplifyWithCondition(node, { withoutSteps })`, `simplifyKeepingDomain` et `answerKeepingDomain` retirées, sans appelant) ; `simplifier-sans-etape.test.ts` vérifié rouge sans le code (11), vert avec. Mais 5 tests existants cassent — des cas où le repli cachait une étape qui manque au moteur pédagogique, absents du relevé (entrées issues d'une substitution de session) :

- `.simplifier u_{n+1}−u_n` avec u(n) = 2n+1 → `2` attendu ; l'entrée devient `(2(n+1)+1)−(2n+1)` : **0 étape** (sans les parenthèses extérieures, le moteur a des étapes) ;
- `1/(n+1) − 1/n` : 0 étape (le repli donnait la différence réduite) ;
- `(x²)^{1/2}` → `|x|` (revue de la PR 2a) : 0 étape ;
- `(arctan(x)−2)/(arctan(x)−2)` → `1` : **décision L3 de David du 2026-10-26** (`domaine-reglage.test.ts`), contraire à la famille G.
- `tabuler-au-registre.test.ts` : rouge sous charge seulement, vert seul (2 fois).

**Décision de David (2026-12-13)** : combler les trous d'abord — PR « étapes » (worktree `../ubumaths-wt-fusion-moteurs-etapes`, branche `feat/fusion-moteurs-etapes`), L3 gardé (`1`, avec une étape) ; puis refaire la mesure sur les entrées fabriquées par la session (suites, fonctions) ; puis la PR 1 sans recul.

### 3.6 PR « étapes » (branche `feat/fusion-moteurs-etapes`)

`mathast-expert`, tests rouges d'abord (17/144 sur l'ancien HEAD) :

- `(2(n+1)+1)−(2n+1)` → `2` : `readSum` (`expand-steps.ts`) refusait une parenthèse dont un terme contient une somme ; acceptée seule derrière un signe, enlevée puis développée. Frères : `(3(x+2)−1)−(3x+1)` → 4…
- `1/(n+1) − 1/n` → `−1/(n(n+1))` : `same-denominator.ts` neuf (`auto` seulement, si plus court et domaine gardé). Dénominateur écrit en **produit** (le repli donnait `n²+n`). Pas fait : `1/(x+1) + 1/(x−1)` (le produit est plus long que l'entrée) → reste sans étape.
- `(x²)^{1/2}` → `|x|` : règle `half-power-of-square` (`powers.ts`).
- `(arctan(x)−2)/(arctan(x)−2)` → `1` (L3) : `nonzero-quotient.ts`, l'étape dit pourquoi.

Suites : pedagogical-simplify, atelier, conduite, mathAST/cli, tests/ecarts, mathAST/**tests** (panel inchangé) verts ; `check:incremental` 0 ; `types:cliquet` tenu.

Revue Opus (2026-12-13) : aucune valeur fausse, aucun domaine changé ; corrigé (`9a7dcd3500`) : explication « ne s'annule jamais » fausse pour `x/x + 1/x` (quotient jugé seul), `x^2 x` → `x^2 \times x`, `--2`. Bonus : `(x²)^{0,5}` donnait `x` sur main, `|x|` désormais. **Décision de David (2026-12-13)** : seuil de `same-denominator.ts` = strictement plus court seulement (`d2d0fa544e`) : `1 + 1/x`, `x² + 1/x` restent écrits ; `x/x + 1/x` → `1 + 1/x` (« pour x ≠ 0 », domaine inchangé).

CI #3949 rouge (oracle des dérivées, lit-60) : le même dénominateur s'appliquait à tout `auto` — la dérivée de `a/x² + b/x + c` devenait `−(bx + 2a)/x³`. Corrigé : option `sameDenominator`, posée par `keep-domain.ts` seul (`.simplifier`) ; dérivées, primitives, variations et corrections gardent leur écriture.

CI #3949 rouge une 2ᵉ fois (V163, `.variations` de 2ⁿ/n¹⁰⁰ hors délai) : le même dénominateur développait `(n+1)^{100}` dans u(n+1) − u(n) (0,4 s de plus en local, ×3). Corrigé : pas de développement d'une puissance de somme d'exposant > 10 (`MAX_POWER_OF_SUM`) ; durées revenues à celles de main (84-173 ms).

### 3.7 Mesure refaite avec les entrées de session (2026-12-13)

`simplifyWithCondition` instrumenté le temps de la mesure (seul point de passage de `.simplifier`) ; journalisé : toute entrée sans étape dont l'affichage change.

- **Toutes les suites** (atelier, mathAST, conduite, écarts, grapheur, questions : 46 928 tests) : 11 entrées, toutes déjà au relevé (§ 3.1).
- **Sessions fabriquées** (sonde jetable `scratchpad/sonde-sessions.test.ts`) : 22 suites explicites × 6 lignes, 15 fonctions × 12 lignes, composées ; 317 lignes, 5 changent :

| Session               | Ligne           | Avant (repli)           | PR 1 (tel quel)                                 | Lecture               |
| --------------------- | --------------- | ----------------------- | ----------------------------------------------- | --------------------- |
| `u(n) = 3n − 5`       | `u_{n+1}/u_n`   | `(3n − 2)/(3n − 5)`     | `(3(n + 1) − 5)/(3n − 5)`                       | **trou** (numérateur) |
| `u(n) = 1 − 1/n`      | `u_{n+1} − u_n` | `1/(n² + n)`            | `1 − (1 − 1/n) − 1/(n + 1)` (termes réordonnés) | **trou**              |
| `u(n) = 4 − 3 × 0,8ⁿ` | `u_{n+1} − u_n` | `3 × 0,8ⁿ − 3 × 0,8ⁿ⁺¹` | `4 − 3 × 0,8ⁿ⁺¹ − (4 − 3 × 0,8ⁿ)`               | **trou**              |
| `u(n) = 1/(n(n + 1))` | `u(2n)`         | `1/(4n² + 2n)`          | `1/(2n(2n + 1))`                                | mieux (famille C)     |
| `f(x) = √x`           | `f′(x)`         | `√x/(2x)`               | `1/(2√x)`                                       | mieux (famille B)     |

**Décisions de David (2026-12-13, « je te suis »)** : PR « étapes 2 » avant la PR 1 ; comportements :

1. `(3(n+1) − 5)/(3n − 5)` → développer le numérateur, `(3n + 3 − 5)/(3n − 5)`, réduire → `(3n − 2)/(3n − 5)` ; le quotient n'est pas touché.
2. `1 − 1/(n+1) − (1 − 1/n)` → enlever la parenthèse → les 1 s'annulent, `1/n − 1/(n+1)` → même dénominateur → `1/(n(n+1))` (produit, comme #3949). Et sans étape, l'expression « telle quelle » garde l'ordre tapé des termes (`− 1/(n+1)` ne passe pas à la fin).
3. `4 − 3 × 0,8ⁿ⁺¹ − (4 − 3 × 0,8ⁿ)` → enlever la parenthèse → les 4 s'annulent → `3 × 0,8ⁿ − 3 × 0,8ⁿ⁺¹` ; on s'arrête là (`auto` ne factorise pas, ADR 0007 ; pas de `0,6 × 0,8ⁿ`). Décimaux gardés.

### 3.8 PR « étapes 2 » (branche `feat/fusion-moteurs-etapes-2`)

`mathast-expert` (Opus), tests rouges d'abord (27/31) :

- Parenthèses implicites : `withImpliedParentheses` pose aussi celle d'un facteur somme d'un produit, appliquée à l'entrée de `simplifiedKeepingDomain`.
- `expand-steps.ts` : un terme dont la somme intérieure reste écrite au développement (`1/(n+1)`, `0,8^{n+1}`, `√(x+1)` : `isInert`) est un terme ordinaire ; `√(2(x+1))` reste non rédigé.
- `reduce-steps.ts` : un quotient voit son numérateur, puis son dénominateur, développés chacun s'ils sont des sommes (`(3n−2)/(3n−5)`) ; une somme développée sans degré met un terme positif en tête (affichage seulement).
- `pipeline.ts` : le même dénominateur est retenté après le développement (`.simplifier` seul) → `1/(n(n+1))`.
- `keep-domain.ts` : l'expression gardée telle quelle garde l'ordre tapé (`order: 'kept'`).
- Changements voulus pour tout `auto` : `(x+1)(x−2) + 1/(x+1)` développé (35 → 32) ; `(2(x+1)+3)/(x−1)` → `(2x+5)/(x−1)` ; `−(x+1)² + x² + √x` → `√x − 2x − 1`. Oracle des dérivées vert.

Revue Opus : aucune valeur fausse, aucun domaine perdu (60 entrées, 7 points chacune). Corrigé : le terme positif mis en tête était compté dans « plus court », `−2(x+1) + √x` se développait (3 termes) ; la longueur se mesure désormais avant. Conséquence : `1/(n+1) − (1 − 1/n)` reste écrit (développé, un terme de plus) ; le cas réel `1 − 1/(n+1) − (1 − 1/n)` se rédige.

Pas fait : dans l'Atelier, les **étapes** d'une ligne de session (`.simplifier u_{n+1}−u_n`) : `simplifySteps` (`conduite/line.ts`) relit le texte tapé, `contextExpression` ne remplace que les rangs en chiffres ; la réponse est juste (elle vient du registre). Branchement Atelier ↔ contexte de session à trancher plus tard.

### 3.9 PR 1 : le repli de `.simplifier` (branche `refactor/fusion-moteurs`)

Sonde des sessions rejouée après #3961 (317 lignes) : les 3 trous du § 3.7 sont comblés ; par rapport à main, changent `u(2n)` avec u(n) = 1/(n(n+1)) → `1/(2n(2n+1))`, `f′(x)` avec f(x) = √x → `1/(2√x)`, et `u_{n+1} + u_n` garde l'ordre tapé (u(n) = n², n·2ⁿ, n·e⁻ⁿ).

Revue Opus : aucun bloquant ; appelants de `simplifyWithCondition` vérifiés (`simplify.command.ts` : défaut ; `sequence-variations.ts` : `computed` ; `expand-answer.ts` : lit `.under` seul). Finding A1 : le code ne montrait le nombre que pour un entier, un décimal, une fraction ou a + bi, `arctan(1)` restait écrit (`π/4` sur main) et `1/(√2 − 1)` aussi, contre le relevé (famille A).

**Décision de David (2026-12-13, « je te suis »)** : un calcul sans lettre (π, e, i sont des nombres) montre le résultat exact, racines et π compris (`arctan(1)` → `π/4`, `1/(√2 − 1)` → `1 + √2`) ; un décimal tapé reste décimal (`0,5π` reste, `0,5 + 0,25` → `0,75`) ; `(200/7) %` garde ses parenthèses. Étapes manquantes → `outils-manquants.md` n° 122.

Mise en œuvre (`without-steps.ts`) : résultat fait seulement de nombres, π, e, i, opérations, puissances et racines ; montré s'il évalue quelque chose (fonction, `!`, `binom`) ou si l'entrée était déjà un nombre exact qu'il **raccourcit** (nombre de nœuds) : sans ce garde-fou, `1 − 1/e` devenait `(e − 1)/e`, contre la famille C décidée. `3 ln 4` reste (le résultat garde `ln`, famille E), `5^{1/3}` aussi.

### 3.10 PR 2 : les appels internes de `simplify()` (branche `refactor/fusion-moteurs-appels`)

- **Montrer une valeur** (`context-arguments.ts`, `context-calls.ts` appel remplacé, `integral-parameters.ts`) → `reduced` (`pedagogical-simplify/reduced.ts`) : `réduire` au niveau lycée, coupé avant l'étape qui change le domaine (`keepingDomain`), puis `writtenKeepingDomain`. Sans la coupe, `ln(−2a)` devenait `ln a + ln(−2)` : `ln-product` s'applique à un facteur négatif. `.simplifier` est protégé par la même coupe ; seul un calcul de nombres déjà indéfini le montre (`ln(2·(−3))` → `ln(−3) + ln 2`), cas exotique, non inscrit au registre.
- **Taylor** → `reducedUnderCondition` : `reduced` puis `tidiedWithConditions` (`a/a` → `1`, `a²/(2a²)` → `1/2`), comme le faisait `simplify()`. Sans cela, `ln(−ax)` en 1 rendait `{a/a}(x−1)`.
- **Décider** (`context-calls.ts` dénominateur nul, `piecewise-solve.ts`, `parameter-refusal.ts` ×3) → `canonicalForm`, dans un `try` (`normalize` peut lever).
- **Mesure** (sonde provisoire aux 9 points d'appel, ancien `simplify` contre le nouveau, suites `mathAST`, `atelier`, `math-terminal`, `questions` : 46 717 tests, 440 passages) : une seule différence, `a/(1−1)` reste `a/(1−1)` au lieu de `a/0`, sur une ligne refusée pour division par zéro avant tout affichage. **La sonde ne passait par aucun des cas trouvés ensuite par la revue.**
- **Revue Opus** : le moteur pédagogique ne calcule pas une fonction d'une constante. Taylor de `ln(1+ax)` en 0 commençait par `ln(1)`, celui de `exp(ax)` par `exp(0)`, celui de `tan(ax)` faisait 300 caractères de `cos(0)`. Un appel remplacé montrait `exp(0)+a`, et `a^{2+1}` restait écrit. Corrigé : `reduced` calcule chaque morceau sans lettre par sa valeur exacte à afficher (`evaluate` exact + `exactValueToShow`) quand elle est plus courte, puis repasse le moteur (4 passes au plus). `reducedUnderCondition` boucle de même (`tan(a·0)` → `tan(0)` → `0`). Taylor redonne les sorties d'avant pour `ln(1+ax)`, `exp(ax)`, `tan(ax)`, `sin(ax)` (tests ajoutés) ; `x^a` en 1 est mieux qu'avant (`1 + a(x−1)` au lieu de `1^a + a·1^{a−1}…`).
- **Ce qui change encore à l'écran** : Taylor de `√(ax)` en 1 est moins réduit, mais juste (`a/(2√a)` au lieu de `√a/2`, terme d'ordre 4 en `√a^8`) ; `reduced(tan(a·0))` reste écrit (la garde de domaine refuse `a·0 → 0` sous un `tan`). Cas à paramètre littéral, rares ; non poursuivis.
- **Taylor sous condition** : comme `simplify()` avant, pas une garantie pour toutes les valeurs du paramètre (`ax/a` → `1`, même pour a = 0) ; la dérivée n'est vérifiée qu'au centre, pour une valeur d'essai.
- `simplify()` ne sert plus qu'au repli de `.simplifier` (`under-condition.ts`, `conduite/line.ts`).

### 3.11 Phase 0 du renommage `rewrite(node, { toward })` (2026-12-13)

Relevé :

- L'entrée du moteur pédagogique est `generatePedagogicalSimplifySteps(node, { intent, schoolLevel, … })` (`pedagogical-simplify/pipeline.ts`) : 13 fichiers l'appellent hors tests, 20 fichiers de tests.
- Intentions `SimplifyIntent = 'factoriser' | 'developper' | 'reduire' | 'auto'` : 21 fichiers hors tests, 17 de tests ; aussi dans le schéma des modèles (`template-schema.ts:300` et `:601`, `generatedSteps.intent`). **Prod lue le 2026-12-13 : 0 modèle sur 3 657 porte une intention** (1 seul a `generatedSteps`) ; rien dans `data/` ni les migrations.
- **Collision** : `rewrite(node, config)` existe déjà, c'est le moteur de règles bas niveau (`common/rewriting-engine.ts`, lu par `normalize.ts`, `simplify.ts`, `common/index.ts`).
- `simplify()` sert encore à 3 endroits : la valeur d'un calcul de nombres (`number-calculation.ts:420`) et le bouton « Simplifier pour … » (`under-condition.ts:298`, `conduite/line.ts:2210`).

Comportements proposés :

- **Nominal** : renommage seul, aucun changement à l'écran. `.simplifier`, `.développer`, `.factoriser` et les corrections générées rendent exactement la même chose. Preuve : tests inchangés sauf les noms, et le panel (`pnpm math`) identique avant et après.
- **Limite** : l'ancien nom disparaît, sans alias. Les types trouvent les oublis.
- **Erreur** : aucune nouvelle.

Questions à David :

- **Q-C, le nom déjà pris** : `rewrite` est déjà le moteur bas niveau. Proposé : le renommer `rewriteToFixpoint` (4 fichiers) et donner `rewrite` à l'entrée, comme l'ADR. Autre choix : appeler l'entrée autrement (`rewriteToward`).
- **Q-D, les noms d'intention** : proposé, `reduire` → `reduced`, `developper` → `expanded`, `factoriser` → `factored`, `auto` → `cleanest`, partout, schéma des modèles compris (aucun modèle en prod ne les porte). Autre choix : garder le français dans le schéma et traduire à l'entrée.
- **Q-E, `simplify()`** : proposé, ne pas y toucher dans cette PR (renommage seul) ; son retrait (les 3 usages ci-dessus) serait une étape à part, avec son relevé.

Découpage proposé : **une PR** `refactor/fusion-moteurs-rewrite` : moteur bas niveau renommé, entrée `rewrite(node, { toward, schoolLevel, … })`, 13 appelants et 20 fichiers de tests, valeurs d'intention, doc (README mathAST, statut de l'ADR 0007). Revue : `code-reviewer` en `model: opus` (gros diff).

**Décision de David (2026-12-13, « je valide »)** : Q-C, Q-D, Q-E et le découpage, tels que proposés.

### 3.12 PR 3 : le renommage (branche `refactor/fusion-moteurs-rewrite`)

- `rewrite` (moteur de règles bas niveau, `common/rewriting-engine.ts`) → `rewriteToFixpoint` ; `generatePedagogicalSimplifySteps(node, { intent })` → `rewrite(node, { toward })` ; `SimplifyIntent` → `RewriteToward` (`reduced`, `expanded`, `factored`, `cleanest`). Schéma des modèles : clé `generatedSteps.intent` gardée, valeurs en anglais.
- Commentaires et doc : noms de code entre backticks remplacés ; la phrase des quatre politiques de l'ADR garde les noms français (vocabulaire de CONTEXT.md, qui donne la correspondance).
- Preuve : typecheck et types des tests à 0 ; 46 853 tests verts (mathAST, atelier, questions, math-terminal, conduite) ; seul instantané changé : les en-têtes de la démo (`intent=` → `toward=`).
- Revue Opus : aucun changement de comportement ni masquage ; 6 remarques de commentaire et de doc, corrigées (`'auto'` restant dans `questions.md`, phrase mélangée du README, clé `intent` du schéma dans `expand-explained.ts`, élisions, paramètre de `selectRulesForIntent`).
- Pas fait (hors périmètre, Q-E) : retrait de `simplify()` ; noms internes `selectRulesForIntent`, `intent-rules.ts`.

### 3.13 Suite décidée (2026-12-13, « je valide »)

- **Retrait de `simplify()`** (3 usages : `number-calculation.ts` `engineAnswer`, le bouton « Simplifier pour … » dans `under-condition.ts` `simplifyWithCondition` et `conduite/line.ts`) : **mesurer d'abord, sans code** — relevé du § 3.1 rejoué sans `simplify()`, changements à l'écran montrés à David avant toute PR. Peu de changements, tous dans des familles connues → PR 4 puis clôture ; trous du moteur pédagogique → `outils-manquants.md`, `simplify()` gardé en repli, chantier clos avec ce point ouvert écrit.
- **Restes hors chantier** : écritures de `développer` (`(x+1)/π`, `√8(x+1)`, ordre des exponentielles) → registre des écarts seulement sur cas réel ; conventions d'échec des évaluateurs (lot 6c) et `tidy` dans `evaluate` → futurs chantiers (`archives.md`) ; 217 mises au propre de la dérivation → étude Rust/WASM.
- **Clôture** : versement (le README mathAST porte déjà l'essentiel), journal archivé, restes rangés dans `archives.md` § Futurs chantiers.

### 3.14 Mesure du retrait de `simplify()` (2026-12-13, sans code)

Sonde provisoire (worktree `ubumaths-wt-fusion-moteurs-mesure`, jamais commitée) : aux 3 appels restants, `simplify()` remplacé par `reducedUnderCondition` (le remplaçant de la PR 2). Relevé du § 3.1 rejoué (6 089 entrées), sessions du § 3.7 rejouées (339 lignes, `.variations u` compris), suites atelier, mathAST, conduite, questions, math-terminal (46 870 tests).

- **`.simplifier`, ce qui change à l'écran** (3 cas réels ; 3 autres sont des titres de tests lus comme expressions) :
  - bouton « Simplifier pour x ≠ √2 » perdu sur `(x²−2)/(x−√2)` ; « Simplifier pour x > 0 » perdu sur `x/√x` → **trou** : la simplification sous condition du moteur pédagogique ne sait pas faire ces deux-là ;
  - `e²/2 − 1/2` montré `(e²−1)/2` (sans étapes) → contraire à la famille C (`1 − 1/e` reste écrit).
- **Étapes de calcul de nombres** (outil 122, `number-calculation.ts`) : leur garde vérifie que la dernière étape s'écrit comme la réponse de `simplify()`. Sans lui, 13 tests rouges : `arctan(1)`, `arccos(−1/2)`, `arccos(0)`, `arctan(±√3)` perdent leurs étapes et restent écrits ; `(1+i)/(1−2i)` perd les siennes ; `20!` est calculé (`2432902008176640000`) au lieu de rester écrit. Ce n'est pas un trou du moteur : la garde a besoin d'une autre référence (valeur exacte).
- **Variations d'une suite** (mode `computed`) : une seule ligne change sur les 339, `u(n) = e^{−n}` : `u(n+1) − u(n) = (1−e)/e · e^{−n}` → `(1/e − 1) · e^{−n}` (juste, conforme à la famille C).

### 3.15 Analyse : garder `simplify()` pour quelques cas ? (2026-12-13)

David : « fais une analyse approfondie. il faudrait garder simplify en repli pour quelques cas ?? »

- **Ce que `simplify()` est encore** : ~760 lignes (`simplify/`), mince couche sur `normalize` + les jeux de règles partagés avec le moteur pédagogique (`intent-rules.ts`). Le garder ne coûte pas en code ; il coûte en principe : c'est le dernier chemin qui **montre** un résultat calculé par `normalize` sans étape (ADR 0032 : `normalize` ne montre pas) et la dernière dépendance du moteur pédagogique envers l'autre moteur (garde des étapes de calcul de nombres).
- **Batterie de 53 cas de lycée** « simplifier sous condition » (sonde, avec et sans `simplify()`) : 7 boutons perdus, en 4 familles ; 23 boutons identiques ; les autres sans bouton des deux côtés.
  1. racine irrationnelle : `(x²−2)/(x−√2)`, `(x²−3)/(x+√3)`, `(x²−5)/(x−√5)` — `(x²−4)/(x−2)` marche (pgcd sur ℚ de `tidy`) ; `.factoriser x²−2` donne déjà `(x−√2)(x+√2)`, et la forme factorisée a déjà sa note « pour x ≠ √2 » : il manque « factoriser, puis simplifier » ;
  2. facteur opposé : `(x²−1)/(1−x)` (rien, même factorisé `(x−1)(x+1)/(1−x)`) ;
  3. racine au dénominateur : `x/√x`, `x²/√x` (la note existe pour `√x·√x/√x`) ;
  4. exponentielle d'un multiple de ln : `exp(2 ln x)` → `x²`.
- **Garde des étapes de calcul de nombres** : `holds` exige que la dernière étape s'écrive comme `simplify()`, en plus de l'équivalence de chaque étape. Les seuils sont déjà écrits dans le fichier (`MAX_COMPUTED_FACTORIAL`…) ; l'accord de forme se remplace par des règles écrites par famille (20! écrit, a + bi, valeur remarquable) — petite PR, utile même si `simplify()` reste.
- `e²/2 − 1/2` → `(e²−1)/2` : vient de `reducedUnderCondition` dans l'affichage sans étape d'un calcul de nombres ; à remplacer là par la valeur exacte (`evaluate` + `exactValueToShow`), pas par `reduced`.
- **Recommandation** : PR 4 en deux temps — (a) garde de calcul de nombres sans `simplify()` ; (b) les 4 familles comme étapes du moteur pédagogique (le bouton devient une simplification **avec étapes**, conforme à l'ADR 0007) ; puis batterie + relevé rejoués : zéro perte → `simplify()` retiré ; une perte restante → `simplify()` gardé pour le seul bouton, écrit comme point ouvert. La batterie entre dans les tests.

### 3.16 PR 4 : `.simplifier` sans `simplify()` (branche `refactor/fusion-moteurs-retrait`)

`mathast-expert` (Opus), tests rouges d'abord (familles C), batterie de non-régression (53 boutons + 65 calculs de nombres, réponse et bouton relevés sur main) :

- **A. Étapes d'un calcul de nombres** (`number-calculation.ts`) : `holds` ne vérifie plus que l'équivalence de chaque étape ; `MAX_COMPUTED_FACTORIAL` 20 → 15 (limite mesurée de `simplify()` : 15! calculé, 16! écrit) ; `conjugateRadical` écrit lui-même a + b√r et ne calcule que si c'est moins cher que l'écriture tapée (reproduit `simplify()` sur 14 cas).
- **B. Sans étape** (`without-steps.ts`) : valeur exacte (`evaluate` + `exactValueToShow`), jamais mise au même dénominateur (`e²/2 − 1/2`, `1 − 1/e` restent écrits).
- **C. Boutons avec étapes** : racine irrationnelle (`(x²−2)/(x−√2)` : factoriser, puis simplifier pour x ≠ √2) ; facteur opposé (`(x²−1)/(1−x)` : `1 − x = −(x − 1)`, → `−x − 1` pour x ≠ 1) ; racine au dénominateur (`x/√x` : `x = (√x)²`, → `√x` pour x > 0, `sqrt-denominator.ts`) ; `exp(2 ln x)` → `x²` (règle `exp-n-ln-inverse`).
- Bouton sans étape et mode `computed` : `reducedUnderCondition`.
- **Mesure contre main** : relevé de 6 089 entrées, sessions (339 lignes), 46 979 tests verts. Sur `.simplifier`, aucune réponse ni bouton perdu ; boutons gagnés : `2x²/(2√x)` → `x√x`, `4x√x + 2x²/(2√x)` → `5x√x`, `x·√(1/x)` → `√x` (pour x > 0) ; `(x−1)(x+1)/(1−x)` gagne le sien. `exp(10000000 ln 2)` → `2^{10000000}` au lieu d'un entier de millions de chiffres : **V86 clos**. Variations d'une suite : une ligne change, `u(n) = e^{−n}` : `(1/e − 1)·e^{−n}` (§ 3.14). Oracle des dérivées : `quot-08` (dérivée de 2x/√x) rend `1/√x`, entrée retirée des écarts connus.
- **Revue Opus** : aucune valeur fausse, aucun domaine perdu ; 3 pertes de réponse que le relevé n'avait pas : facteur opposé irrationnel `(x²−2)/(√2−x)` (bouton perdu), coefficient devant le facteur irrationnel `(4x²−2)/(2x−√2)` (bouton perdu), puissances de i (`i³` restait écrit au lieu de `−i`) ; format des conditions mélangé (LaTeX / texte) ; `sqrt-denominator` : `\sqrt{x}^2` sans parenthèses, condition toujours vraie montrée (`x² + 1 > 0`). Renvoyé à `mathast-expert`. Changements justes à connaître : `.dériver exp(2ln x)` → `2x, pour x > 0` (règle `exp-n-ln-inverse` aussi dans `reduced`/`cleanest`) ; `.factoriser (x²−1)/(1−x)` gagne le bouton « pour x ≠ 1 » ; `.simplifier 1/(3+4i)` → `3/25 − 4i/25` avec étapes (main gardait l'écriture) ; `(x−1)/((1−x)(x−1))` → `−1/(x−1)` au lieu de `1/(1−x)`.
- **Corrections de la revue** (`53c3d4a3f6`) : facteurs proportionnels (`withProportionalFactorsTurned` : `√2 − x = −(x − √2)`, `2x − √2 = 2(x − √2/2)`) → les 2 boutons retrouvés ; i^n réduit (n mod 4) avant la valeur exacte (`i³` → `−i`) ; conditions en texte comme le bouton ; `(√x)²` entre parenthèses, condition toujours vraie tue. Changements restants, justes : `(x²+1)/√(x²+1)` → `√(x²+1)` sur la ligne (domaine inchangé) ; boutons `(x²−1)/(2−2x)` → `−(x+1)/2` (au lieu de `−x/2 − 1/2`), écriture du moteur pédagogique. Suite complète : 46 991 verts.
- `simplify()` n'a plus d'appelant hors de son module ; le module, son export et ses tests restent (question à part).

### 3.17 PR 5 : suppression du module `simplify/` (branche `refactor/fusion-moteurs-suppression`)

`mathast-expert` (Opus), revue Opus (aucun bloquant).

- `simplify/cost.ts` → `common/cost.ts` **inchangé** (même blob ; son en-tête dit encore `@module mathAST/simplify/cost`) ; `computeCost`, `cheapest` toujours exportés. Supprimés : `simplify.ts`, `types.ts`, `step-recorder.ts`, `descriptions-fr.ts`, `index.ts`, l'export `simplify`/`Simplify*`.
- Tests repris : forme montrée → `rewrite(…, { toward: 'cleanest' })` (panel réglé comme `.simplifier`, 70 attendus inchangés) ; réponse de `.simplifier` → `simplifyWithCondition().shown` ; calcul → `canonicalForm` ; `abs-sign` → `applyRules`. Colonne `simplify` retirée du panel (`panel-simplifications.md`). 23 tests supprimés (mécanique propre de `simplify()` ou doublons vérifiés par la revue) ; le test d'interruption de `combinations()` est repris sur `match` (`pattern/__tests__/match-interruption.test.ts`, vérifié rouge sans la sortie anticipée).
- **Écarts de forme** (outil de test, aucun à l'écran : `.simplifier` rendait déjà la même chose sur main, vérifié par la revue) : `x^{1/2}`, `x^{3/2}`, `(4x+1)^{1/2}` restent écrits ; `∛x·∛x·∛x` → `(∛x)³` ; `√(x²)` → `|x|` sans longueur ; `|(AB)|` en mode produit ; `2AB×CD` garde la croix ; `|x−3|` (x < 2) → `−(x−3)` ; identités en π vérifiées par `canonicalForm`.
- **Questions pour David** (non bloquantes) : (1) `cosh² − sinh² → 1` n'est plus montré nulle part (`enableHyperbolic` jamais demandé en production) ; (2) `rewriteToFixpoint` (`common/rewriting-engine.ts`) et `cheapest` n'ont plus d'appelant hors tests : les garder ? (3) corriger l'en-tête `@module` de `common/cost.ts` (« on ne touche pas ») ?
- **Décisions de David** (« je te suis », 2026-12-13) : (1) hyperboliques : rien, point ouvert à la clôture ; (2) `rewriteToFixpoint` et `cheapest` supprimés en PR 6 ; (3) en-tête de `cost.ts` corrigé dans la PR 6. `timeoutMs` → futurs chantiers.
- **Défauts vus, hors PR** : `timeoutMs` de `rewrite` ne coupe pas un calcul synchrone (`setTimeout`) ; `areEquivalent(∛x·∛x, ∛(x²))` faux sur main ; `.simplifier ∛(−(−8))` → `∛8` (depuis #4013, exotique).

### 3.18 PR 6 : code mort (branche `refactor/fusion-moteurs-code-mort`)

Décisions du § 3.17. Supprimés : `common/rewriting-engine.ts` (`rewriteToFixpoint`), son test, `common/REWRITING.md` ; `cheapest` et `NEW_FORM_BIAS` de `common/cost.ts` (+ leurs tests et l'export de `mathAST/index.ts`). En-tête de `cost.ts` : `@module mathAST/common/cost`. Le reste de `cost.ts` est inchangé. Commentaires et README mathAST mis à jour (section « Les étapes : un enregistreur, deux rendus »).

## Historique

- **2026-12-13** — #4032 mergée (PR 5) ; PR 6 (code mort) ouverte.
- **2026-12-13** — PR 5 : module `simplify/` supprimé, revue Opus, PR ouverte.
- **2026-12-13** — PR 5 validée ; worktree `fusion-moteurs-suppression` créé ; session relancée avant tout code.
- **2026-12-13** — Worktrees et branche de mesure retirés par David ; PR 5 (suppression de `simplify/`) proposée.
- **2026-12-13** — #4013 mergée (PR 4, retrait de `simplify()` de `.simplifier`).
- **2026-12-13** — PR 4 : corrections de la revue, suite verte, PR ouverte.
- **2026-12-13** — PR 4 codée (§ 3.16) : `.simplifier` sans `simplify()`, V86 clos ; revue Opus lancée.
- **2026-12-13** — Analyse « garder `simplify()` pour quelques cas ? » (§ 3.15) : 4 familles de boutons perdus, garde à réécrire ; PR 4 en deux temps proposée.
- **2026-12-13** — Mesure du retrait de `simplify()` (§ 3.14) : 2 boutons « Simplifier pour … » perdus (trous), 1 affichage contraire à la famille C, garde des étapes de calcul de nombres à refaire ; question posée à David.
- **2026-12-13** — Suite décidée : mesure du retrait de `simplify()`, puis clôture ; restes sortis du chantier (§ 3.13).
- **2026-12-13** — #4005 mergée (PR 3, renommage).
- **2026-12-13** — PR 3 : renommage `rewrite(node, { toward })`, revue Opus (§ 3.12).
- **2026-12-13** — Phase 0 du renommage (§ 3.11) : relevé, prod lue (aucune intention stockée), questions Q-C, Q-D, Q-E.
- **2026-12-13** — Ouverture : état des lieux depuis l'ADR 0007 (session d'analyse, aucun code). Les trois bugs de septembre rejoués et corrigés.
- **2026-12-13** — Worktree recréé ; phase 0 : relevé du repli (39 changements d'affichage sur 6 068 entrées), 9 appelants classés par but, questions Q-A et Q-B posées.
- **2026-12-13** — #3990 mergée (PR 2 ; CI : tests de scripts rouges sans lien, `docs-a-reverifier` corrigé par #3992).
- **2026-12-13** — PR 2 : appels internes de `simplify()` → `reduced` / `canonicalForm`, sonde, revue Opus (constantes non calculées, corrigé) (§ 3.10).
- **2026-12-13** — #3978 mergée (PR 1).
- **2026-12-13** — #3961 mergée ; PR 1 : merge de main, sonde rejouée, revue Opus, décision « calcul de nombres » (§ 3.9).
- **2026-12-13** — #3949 mergée (étapes du moteur pédagogique ; deux CI rouges corrigées : dérivées, V163).
