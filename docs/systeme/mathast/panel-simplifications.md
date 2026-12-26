---
rubrique: outils
couvre:
  - 'src/lib/mathAST/pedagogical-simplify/**'
verifie: 2026-12-08
---

## En clair

Un **tableau de référence** : pour une cinquantaine d'expressions (fractions, racines,
puissances, exponentielles, trigonométrie…), ce que rend chacune des quatre consignes du moteur :
réduire, développer, factoriser, et « le plus propre » (celle de `.simplifier` dans l'Atelier). Il
sert à voir d'un coup d'œil où les consignes diffèrent, voulu ou non. Un test refait le tableau :
si le moteur change, le test échoue tant que la page n'est pas mise à jour. Vue d'ensemble :
[mathAST](README.md).

# Les simplifications de référence

> Revérifiée en entier le 2026-12-08 (`verifie:`) : chaque ligne des tableaux recalculée.
>
> **Mesuré le 2026-09-21** sur `main` à `006873aad`, remis à jour le 2026-10-10 (lettre `e`
> = constante d'Euler) le 2026-10-11 (colonne `factored` : ordre du noyau, ADR 0024) et le 2026-10-23
> (`reduced` et `cleanest` sans `normalize`, `simplify` sans factorisation : chantier simplify-carte § 33) et le 2026-10-25
> (quotient `e^{2x}/e^x` réduit par `cleanest` et `reduced`, lot 5f-5), et **pinné** par
> `src/lib/mathAST/__tests__/panel-simplifications.test.ts`. Si vous modifiez le
> moteur, le test rougit : mettez les deux à jour **ensemble**, sinon ce
> document pourrit en silence comme l'a fait le §1 de
> `docs/archive/wip/simplify-reecriture-releve.md`.
>
> La colonne `simplify` est retirée le 2026-12-13 avec `simplify()` (chantier fusion-moteurs,
> PR 5) : `cleanest` était sa cible (ADR 0007) et ne s'en écartait plus que sur 4 lignes
> (§ Où `simplify` et `auto` divergeaient).

## Ce que chaque colonne veut dire

| colonne    | ce qui est appelé                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| ---------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `cleanest` | `rewrite`, intention `cleanest` : les règles de `reduced`, puis ce que la mise au propre a fait paraître (`after-tidy-rules.ts`) : deux exponentielles de base e qu'un signe moins séparait (`x(−eˣ)e` → `−x e^{x+1}`, V83 ; pas `2 × 2ˣ`) (une puissance paire de racine, `√x³·√x` → `(√x)⁴` → `x²`, V79, se réduit après tout le reste et pour `.simplifier` seul, `finish.ts` : la ligne garde `(√x)⁴`, le bouton donne `x²` « pour x ⩾ 0 » ; une dérivée garde `3(√x)⁴`), puis un quotient A/A dont A ne s'annule jamais remplacé par 1 avec une étape qui dit pourquoi (`nonzero-quotient.ts` : `(arctan x − 2)/(arctan x − 2)`, L3 ; `x/x` reste), puis les fractions de polynômes simplifiées en montrant la factorisation (`x ≠ −1`), autant de tours que de fractions, 20 au plus (`rewrite-limit.ts`), puis une somme de fractions réduite au même dénominateur si c'est strictement plus court, pour `.simplifier` seul (option `sameDenominator`, posée par `keep-domain.ts` ; dérivées, primitives, variations et corrections gardent la somme : `−2a/x³ − b/x²`) (`same-denominator.ts` : `1/(n+1) − 1/n` → `−1/(n(n+1))`, dénominateur gardé en produit ; à coût égal rien : `x + 1/x`, `1 + 1/x` restent), puis « développer seulement si plus court », rédigé comme `.développer` (une parenthèse dont un terme contient une somme, `(2(n+1)+1) − (2n+1)`, s'enlève d'abord) ; un quotient qui n'y gagne pas entier voit son numérateur puis son dénominateur développés chacun, s'ils sont des sommes (`(3(n+1)−5)/(3n−5)` → `(3n−2)/(3n−5)`) ; pour `.simplifier`, le même dénominateur est retenté après le développement (`1 − 1/(n+1) − (1 − 1/n)` → `1/(n(n+1))`) ; une somme développée dont les termes n'ont pas tous un degré met un terme positif en tête (`3 × 0,8ⁿ − 3 × 0,8^{n+1}`), à l'affichage seulement : « plus court » se mesure avant (`−2(x+1) + √x` reste). Ne factorise jamais le résultat (ADR 0007, simplify-carte § 33) |
| `reduced`  | identités, puissances, racines, parité et période, puis `tidy` qui raconte ses gestes (`tidy-*`). Ni factorisation ni développement. **Pas** de `normalize`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| `expanded` | `expand` (`expand.ts`, chantier normalize-usages) : distribuer, multiplier les parenthèses, puissances entières de sommes, division par un nombre distribuée ; chaque terme calculé et la somme réduite par `tidy`. Développe et ne fait rien d'autre : ni identité (`ln(e^x)`, `sin² + cos²`), ni dénominateur commun, ni simplification de fraction (les valeurs remarquables sont calculées avant, par `explainExpansion`, pas par le pipeline). **Pas** de `normalize`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `factored` | factorisation + identités, puis extraction du contenu (numérique, monôme, ou non polynomial : `x\exponentialE^x - \exponentialE^x` → `(x-1)\exponentialE^x`), puis les stratégies de l'ADR 0024 (facteurs réduits, racines du trinôme, racine évidente — lycée —, développer en dernier recours ; facteurs dans l'ordre du noyau), puis `tidy` facteur par facteur (deux nombres côte à côte sont calculés : `2\times 3` → `6`), puis les fractions factorisées simplifiées en étape, condition écrite. **Pas** de `normalize`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |

La colonne `expanded` est le **résultat** de l'intention. Les étapes que voit l'élève — le
« Comment ? » de `.développer` (atelier) comme une correction d'exercice générée
(`intent: 'expanded'`, option B du 2026-10-14) — ne sont pas sa trace : `explainExpansion`
(`expand-explained.ts`) range ce résultat dans l'ordre du manuel (`expand-order.ts` ; avec `i`, les termes sans i d'abord, `(x+iy)²` → `x² − y² + 2ixy`, D64) et le fait
rédiger par `expand-steps.ts`, qui finit dessus — voir
[README § Les étapes de « développer »](README.md#les-étapes-de-développer-expand-stepsts).
Ce panel n'en change pas.

⚠️ **Les quatre intentions sont mesurées à `schoolLevel: 'lycee'`.** Les
identités trigonométriques et exponentielles sont coupées en dessous — c'est un
garde-fou pédagogique délibéré, pas un défaut. Sans niveau, `sin²x + cos²x`
reste tel quel.

`reduced` et `cleanest` écrivent les parenthèses implicites du résultat de la phase A
(`withImpliedParentheses`) avant `tidy` : `ln(2x) − ln(2x)` passait par `ln 2 + ln x − (ln 2 + ln x)`
sans nœud de parenthèse, que rien ne développait (tidy-conditions, PR D).

_Vérifié le 2026-12-08._

## Ce que ce panel sert à voir

Les quatre intentions **ne donnent pas le même résultat**, et c'est voulu pour
certaines lignes, subi pour d'autres. Une différence d'écriture sur une même
valeur — `√2/2` contre `(1/2)√2` — est un choix de forme ; une ligne où une
colonne réduit et l'autre non est un écart de **capacité**.

Les rendus sont en LaTeX, tels que `toLatex` les imprime.

_Vérifié le 2026-12-08._

## Fractions numériques

| entrée                        | `cleanest`       | `reduced`        | `expanded`       | `factored`                        |
| ----------------------------- | ---------------- | ---------------- | ---------------- | --------------------------------- |
| `\frac{2}{6}+\frac{1}{4}`     | `\dfrac{7}{12}`  | `\dfrac{7}{12}`  | `\dfrac{7}{12}`  | `\dfrac{7}{12}`                   |
| `\frac{3}{6}`                 | `\dfrac{1}{2}`   | `\dfrac{1}{2}`   | `\dfrac{1}{2}`   | `\dfrac{1}{2}`                    |
| `\frac{2}{4}\cdot\frac{6}{8}` | `\dfrac{3}{8}`   | `\dfrac{3}{8}`   | `\dfrac{3}{8}`   | `\dfrac{1}{2} \cdot \dfrac{3}{4}` |
| `\frac{6}{8}x`                | `\dfrac{3 x}{4}` | `\dfrac{3 x}{4}` | `\dfrac{3}{4} x` | `\dfrac{3}{4} x`                  |

_Vérifié le 2026-12-08._

## Radicaux

| entrée                   | `cleanest`            | `reduced`             | `expanded`            | `factored`                   |
| ------------------------ | --------------------- | --------------------- | --------------------- | ---------------------------- |
| `\sqrt{8}`               | `2 \sqrt{2}`          | `2 \sqrt{2}`          | `\sqrt{8}`            | `2 \sqrt{2}`                 |
| `\frac{1}{\sqrt{2}}`     | `\dfrac{\sqrt{2}}{2}` | `\dfrac{\sqrt{2}}{2}` | `\dfrac{\sqrt{2}}{2}` | `\dfrac{\sqrt{2}}{2}`        |
| `\sqrt{x}\sqrt{x}`       | `x`                   | `x`                   | `\sqrt{x} \sqrt{x}`   | `\sqrt{x} \sqrt{x}`          |
| `\sqrt{x^2}`             | `\sqrt{x^2}`          | `\left\| x \right\|`  | `\left\| x \right\|`  | `\sqrt{x^2}`                 | `\sqrt{x^2}` |
| `\sqrt[3]{x}\sqrt[3]{x}` | `\sqrt[3]{x}^2`       | `\sqrt[3]{x}^2`       | `\sqrt[3]{x}^2`       | `\sqrt[3]{x} \sqrt[3]{x}`    |
| `\sqrt{2}\sqrt{8}`       | `4`                   | `4`                   | `4`                   | `\sqrt{2} \times 2 \sqrt{2}` |

_Vérifié le 2026-12-08._

## Termes semblables

| entrée      | `cleanest` | `reduced` | `expanded` | `factored` |
| ----------- | ---------- | --------- | ---------- | ---------- |
| `2x+3x`     | `5 x`      | `5 x`     | `5 x`      | `5 x`      |
| `x+x`       | `2 x`      | `2 x`     | `2 x`      | `2 x`      |
| `x-x`       | `0`        | `0`       | `0`        | `0`        |
| `3x+2y+x-y` | `4 x + y`  | `4 x + y` | `4 x + y`  | `4 x + y`  |

_Vérifié le 2026-12-08._

## Développement

| entrée        | `cleanest`                                    | `reduced`                                     | `expanded`         | `factored`                                    |
| ------------- | --------------------------------------------- | --------------------------------------------- | ------------------ | --------------------------------------------- |
| `(x+1)^2`     | `\left( x + 1 \right)^2`                      | `\left( x + 1 \right)^2`                      | `x^2 + 2 x + 1`    | `\left( x + 1 \right)^2`                      |
| `(x+1)(x-1)`  | `x^2 - 1`                                     | `\left( x + 1 \right) \left( x - 1 \right)`   | `x^2 - 1`          | `\left( x + 1 \right) \left( x - 1 \right)`   |
| `(2x-3)(x+4)` | `\left( 2 x - 3 \right) \left( x + 4 \right)` | `\left( 2 x - 3 \right) \left( x + 4 \right)` | `2 x^2 + 5 x - 12` | `\left( 2 x - 3 \right) \left( x + 4 \right)` |
| `x(x+1)`      | `x^2 + x`                                     | `x \left( x + 1 \right)`                      | `x^2 + x`          | `x \left( x + 1 \right)`                      |

_Vérifié le 2026-12-08._

## Factorisation

| entrée         | `cleanest`                            | `reduced`                             | `expanded`                            | `factored`                                  |
| -------------- | ------------------------------------- | ------------------------------------- | ------------------------------------- | ------------------------------------------- |
| `x^2-1`        | `x^2 - 1`                             | `x^2 - 1`                             | `x^2 - 1`                             | `\left( x - 1 \right) \left( x + 1 \right)` |
| `x^2+2x+1`     | `x^2 + 2 x + 1`                       | `x^2 + 2 x + 1`                       | `x^2 + 2 x + 1`                       | `\left( x + 1 \right)^2`                    |
| `2x+4`         | `2 x + 4`                             | `2 x + 4`                             | `2 x + 4`                             | `2 \left( x + 2 \right)`                    |
| `x^2+2x`       | `x^2 + 2 x`                           | `x^2 + 2 x`                           | `x^2 + 2 x`                           | `x \left( x + 2 \right)`                    |
| `3x^2+6x+3`    | `3 x^2 + 6 x + 3`                     | `3 x^2 + 6 x + 3`                     | `3 x^2 + 6 x + 3`                     | `3 \left( x + 1 \right)^2`                  |
| `e^{x}+xe^{x}` | `x \exponentialE^x + \exponentialE^x` | `x \exponentialE^x + \exponentialE^x` | `\exponentialE^x + x \exponentialE^x` | `\left( x + 1 \right) \exponentialE^x`      |
| `-2x-4`        | `-2 x - 4`                            | `-2 x - 4`                            | `-2 x - 4`                            | `-2 \left( x + 2 \right)`                   |
| `x^2y+xy`      | `x^2 y + x y`                         | `x^2 y + x y`                         | `x^2 y + x y`                         | `x \left( x + 1 \right) y`                  |

_Vérifié le 2026-12-08._

## Fractions rationnelles

| entrée                        | `cleanest`                                | `reduced`                                 | `expanded`                             | `factored`                                |
| ----------------------------- | ----------------------------------------- | ----------------------------------------- | -------------------------------------- | ----------------------------------------- |
| `\frac{x^2-1}{x+1}`           | `x - 1`                                   | `\dfrac{x^2 - 1}{x + 1}`                  | `\dfrac{x^2 - 1}{x + 1}`               | `x - 1`                                   |
| `\frac{x^2-y^2}{x-y}`         | `x + y`                                   | `\dfrac{x^2 - y^2}{x - y}`                | `\dfrac{x^2 - y^2}{x - y}`             | `x + y`                                   |
| `\frac{x^2-y^2}{x^2+2xy+y^2}` | `\dfrac{x - y}{x + y}`                    | `\dfrac{x^2 - y^2}{2 x y + x^2 + y^2}`    | `\dfrac{x^2 - y^2}{x^2 + 2 x y + y^2}` | `\dfrac{x - y}{x + y}`                    |
| `\frac{x}{x}`                 | `1`                                       | `\dfrac{x}{x}`                            | `\dfrac{x}{x}`                         | `1`                                       |
| `\frac{(x+y)^2}{x+2y}`        | `\dfrac{\left( x + y \right)^2}{x + 2 y}` | `\dfrac{\left( x + y \right)^2}{x + 2 y}` | `\dfrac{x^2 + 2 x y + y^2}{x + 2 y}`   | `\dfrac{\left( x + y \right)^2}{x + 2 y}` |

_Vérifié le 2026-12-08._

## Puissances

| entrée        | `cleanest`            | `reduced`             | `expanded`            | `factored`                            |
| ------------- | --------------------- | --------------------- | --------------------- | ------------------------------------- |
| `x^{2}x^{3}`  | `x^5`                 | `x^5`                 | `x^5`                 | `x^2 x^3`                             |
| `(x^{2})^{3}` | `x^6`                 | `x^6`                 | `x^6`                 | `x^6`                                 |
| `e^{x}e^{2x}` | `\exponentialE^{3 x}` | `\exponentialE^{3 x}` | `\exponentialE^{3 x}` | `\exponentialE^x \exponentialE^{2 x}` |
| `(e^{x})^{3}` | `\exponentialE^{3 x}` | `\exponentialE^{3 x}` | `\exponentialE^{3 x}` | `\left( \exponentialE^x \right)^3`    |
| `x^{a}x^{b}`  | `x^{a + b}`           | `x^{a + b}`           | `x^a x^b`             | `x^a x^b`                             |

_Vérifié le 2026-12-08._

## Exponentielle et logarithme

| entrée                 | `cleanest`        | `reduced`         | `expanded`                                     | `factored`                                     |
| ---------------------- | ----------------- | ----------------- | ---------------------------------------------- | ---------------------------------------------- |
| `e^{x}`                | `\exponentialE^x` | `\exponentialE^x` | `\exponentialE^x`                              | `\exponentialE^x`                              |
| `\ln(e^{x})`           | `x`               | `x`               | `\ln\left( \exponentialE^x \right)`            | `x`                                            |
| `\frac{e^{2x}}{e^{x}}` | `\exponentialE^x` | `\exponentialE^x` | `\dfrac{\exponentialE^{2 x}}{\exponentialE^x}` | `\dfrac{\exponentialE^{2 x}}{\exponentialE^x}` |
| `e^{0}`                | `1`               | `1`               | `1`                                            | `1`                                            |

Le moteur pédagogique a aussi `exp-n-ln` : `e^{n \ln x} = xⁿ`, n entier (tidy-conditions § 4.2 :
`e^{\ln(x^2)}` passait par `e^{2\ln x}` et s'arrêtait là). Dans l'atelier, ces réécritures qui
changent le domaine passent au bouton « Simplifier pour … ». La réponse de `.simplifier`, dans l'Atelier comme au registre, est
`simplifiedKeepingDomain` (`pedagogical-simplify/keep-domain.ts`), appelée au registre par
`simplifyWithCondition` (`under-condition.ts`), qui y ajoute la simplification SOUS CONDITION que
`avec` / `dans` permettent ; `.développer` s'en sert pour dire « On peut simplifier davantage pour x ≠ … » quand `tidy` seul n'y arrive pas, V152, 2026-12-07 ; le même fichier porte `erasedRestriction`, la restriction
que `.dériver` dit avec sa réponse, `1/x, pour x > 0`) : le domaine gardé, pas
la colonne `cleanest` telle quelle. Quatre familles de calculs de nombres ont leurs
étapes dans `cleanest`, avant `tidy` (`number-calculation.ts`, outil 122, 2026-12-13) : quotient de
complexes par le conjugué (`(3+i)/(2−i)` → `1 + i`), racine chassée d'un dénominateur a ± b par la
quantité conjuguée (`1/(√2−1)` → `1 + √2`, `2/(√3+1)` → `√3 − 1`), valeurs remarquables d'arcsin,
arccos, arctan (`arctan(1)` → `π/4`), factorielles et binomiaux (`10!/6!` → `5040`) ; chaque
étape est vérifiée égale à l'entrée, et chaque famille s'abstient au-delà de ses seuils écrits (`16!`, `20!`, `1/∛2`, `arctan(2)` restent ; une racine n'est chassée que si la réponse coûte moins que l'écriture tapée ;
`arcsin(2)` et `(1,5)!` aussi, avec une note de l'Atelier qui dit pourquoi). Sans étape du moteur
pédagogique, l'expression reste écrite, sauf un calcul de nombres (`binom(2, 5)` → `0` ;
`1 − 1/e` et `0,5π` restent) : le
résultat de `simplify()` n'est plus montré en repli (`without-steps.ts`, chantier fusion-moteurs,
2026-12-13, ADR 0007) : un calcul de nombres se montre par sa valeur exacte (`evaluate` + `exactValueToShow`, `i³` → `−i`), jamais mis au même dénominateur ; un calcul interne demande la forme réduite (`withoutSteps: 'computed'`, `reducedUnderCondition`). `simplify()` n'est plus appelé par `.simplifier` (PR 4 du chantier fusion-moteurs) : le bouton sans étape vient de `reducedUnderCondition`, et quatre familles du bouton ont leurs étapes — factoriser puis simplifier un facteur à racine, y compris opposé ou proportionnel (`(x²−2)/(√2−x)` → `−x − √2`, pour x ≠ √2), racine au dénominateur (`x/√x` : `x = (√x)²` → `√x`, pour x > 0), `exp-n-ln-inverse` (`exp(2 ln x)` → `x²`, pour x > 0). Le calcul du bouton est fini sous condition
(`finish.ts`, 2026-11-29 : `ln(6x) − ln(2x)` → `ln 3`, pour x > 0) et `e^{ln a} = a` se lit
avant l'intérieur (`e^{\ln(x^2)}` → `x^2` sans passer par `2 ln x`, L63). Hors panel : aucune
ligne ci-dessus ne change.

_Vérifié le 2026-12-08._

## Trigonométrie

| entrée                    | `cleanest`               | `reduced`                | `expanded`                                           | `factored`               |
| ------------------------- | ------------------------ | ------------------------ | ---------------------------------------------------- | ------------------------ |
| `\sin(x)^2+\cos(x)^2`     | `1`                      | `1`                      | `\sin\left( x \right)^2 + \cos\left( x \right)^2`    | `1`                      |
| `\frac{\sin(x)}{\cos(x)}` | `\tan\left( x \right)`   | `\tan\left( x \right)`   | `\dfrac{\sin\left( x \right)}{\cos\left( x \right)}` | `\tan\left( x \right)`   |
| `\sin(2x)`                | `\sin\left( 2 x \right)` | `\sin\left( 2 x \right)` | `\sin\left( 2 x \right)`                             | `\sin\left( 2 x \right)` |
| `\cos(-x)`                | `\cos\left( x \right)`   | `\cos\left( x \right)`   | `\cos\left( -x \right)`                              | `\cos\left( -x \right)`  |

_Vérifié le 2026-12-08._

## Signes et neutres

| entrée     | `cleanest`              | `reduced`               | `expanded` | `factored`              |
| ---------- | ----------------------- | ----------------------- | ---------- | ----------------------- |
| `-(x+1)`   | `-\left( x + 1 \right)` | `-\left( x + 1 \right)` | `-x - 1`   | `-\left( x + 1 \right)` |
| `0\cdot x` | `0`                     | `0`                     | `0`        | `0 \cdot x`             |
| `1\cdot x` | `x`                     | `x`                     | `x`        | `1 \cdot x`             |
| `x+0`      | `x`                     | `x`                     | `x`        | `x`                     |
| `-x-1`     | `-x - 1`                | `-x - 1`                | `-x - 1`   | `-\left( x + 1 \right)` |

_Vérifié le 2026-12-08._

## Factorielle et coefficient binomial

Hors panel (2026-10-05) : `normalize` calcule `factorial` / `binom` à arguments entiers
(n ⩽ 200), donc la forme canonique (`canonicalForm`) rend `6!` → `720`, `\frac{10!}{7!}` → `720`, `\binom{10}{3}` → `120`,
`2\times 3!` → `12` ; `n!` et `\binom{n}{2}` restent tels quels. Notation et verdicts :
`docs/systeme/mathast/convention-equivalence.md` (§ Notation combinatoire).

_Vérifié le 2026-12-08._

## Où `simplify` et `auto` divergeaient

Historique : `simplify()` est retiré le 2026-12-13 (chantier fusion-moteurs). Mesuré le
2026-12-08, 4 lignes divergeaient (les 3 ci-dessous et `e^{2x}/e^x`, que `cleanest` réduit).

Mesuré sur le panel ci-dessus : **3 lignes sur 49** (mis à jour le 2026-10-23, chantier
simplify-carte § 33). `cleanest` ne développe plus que si c'est plus court, avec la règle de
`simplify`, et ne factorise plus : les huit divergences d'écriture et de décision ont disparu
(`(x+1)^2`, `x^2+2x+1`, `-(x+1)`… rendent la même chose dans les deux colonnes). Restent des
écarts de capacité.

| entrée        | `simplify`                         | `cleanest`            | nature                                                              |
| ------------- | ---------------------------------- | --------------------- | ------------------------------------------------------------------- |
| `\sqrt{x^2}`  | `\sqrt{x^2}`                       | `\left\| x \right\|`  | ⚠️ **capacité** — `simplify` ne réduit pas                          |
| `(e^{x})^{3}` | `\left( \exponentialE^x \right)^3` | `\exponentialE^{3 x}` | ⚠️ **capacité** — `simplify` garde la puissance (barrière de coût)  |
| `x^{a}x^{b}`  | `x^a x^b`                          | `x^{a + b}`           | ⚠️ **capacité** — `cleanest` sait depuis la PR #394, `simplify` non |

**Écriture** : les deux sont justes, la forme diffère.
**Décision** : `simplify` et `cleanest` comparent les coûts et gardent la forme la
moins chère, là où `expanded` développe toujours. C'est voulu, et c'est la
raison d'être des intentions.
**Capacité** : une colonne sait ce que l'autre ignore. C'est là qu'il y a du
travail, et le panel le rend visible.

⚠️ **Écarts relevés à la première lecture de ce panel, et leur suivi :**

1. ~~`simplify((e^x)^3)` rend `e^x^3`, une écriture qui **ne se relit pas**.~~
   Corrigé dans les générateurs LaTeX et texte (une puissance en base est
   parenthésée) : `simplify` rend désormais `\left( e^x \right)^3`, juste mais
   non réduit.
2. ~~`simplify` ne combine pas `e^x · e^{2x}`~~ : comblé par
   `fix/normalize-ln-exp` (2026-10-05) — `normalize` applique les identités de
   `e^{…}` (ln(eᵃ) = a, e^{ln a} = a, eᵃ·eᵇ, (eᵃ)ⁿ) en gardant la puissance
   `e^{…}` (écrite `\exponentialE^{…}`) ; `simplify` et `expanded` rendent `e^{3 x}`, et `e^{\ln x}` se
   réduit à `x` (pas dans `expanded` : Q3 de normalize-usages). Reste : `x^a · x^b`, que `cleanest` sait faire et `simplify` non.
3. ~~`ln(e^x)` : `cleanest`, `reduced`, `expanded` et `factored` s'arrêtaient à
   `x ln(e)`~~ : la lettre `e` était lue comme une variable. Depuis le 2026-10-10,
   les parseurs la lisent comme la constante d'Euler : les colonnes rendent
   `x` (sauf `expanded`, qui n'applique aucune identité depuis normalize-usages), et `ln(e)` vaut `1` (test `pedagogical-simplify/__tests__/ln-exp-lettre-e.test.ts`).
   Les sorties écrivent la constante `\exponentialE` (`toLatex(euler())`).
4. ⚠️ Reste aussi : `simplify((e^x)^3)` garde `\left( e^x \right)^3`
   (barrière de coût). ~~Le **quotient** `e^{2x}/e^x` n'est réduit par aucune
   colonne~~ : `cleanest` et `reduced` le réduisent depuis le lot 5f-5 de
   simplify-carte (Q48, règle `same-base-div`, base `e` ou rationnel positive),
   et `3e^{2x}/e^x → 3e^x`, `x·e^x·e → x·e^{x+1}` depuis M2 (journal § 93,
   règles `same-base-div-spread` et `same-base-mul-spread`) ; `simplify`,
   `expanded` et `factored` le gardent.

_Vérifié le 2026-12-08._

## Longueurs de segments (mode `capitalPairs: 'length'`)

Une longueur `AB` est strictement positive par défaut (lot Q-F, 2026-10-12). Mesuré le
2026-12-08, hors panel (le panel lit en mode produit, défaut du parseur) :

| entrée          | `cleanest` | `reduced` | `expanded` | `factored`            |
| --------------- | ---------- | --------- | ---------- | --------------------- |
| `\sqrt{AB^2}`   | `AB`       | `AB`      | `AB`       | `AB`                  |
| `\|AB\|`        | `AB`       | `AB`      | `AB`       | `\left\| AB \right\|` | `AB` |
| `\sqrt{9AB^2}`  | `3 AB`     | `3 AB`    | `3 AB`     | `3 AB`                |
| `\frac{AB}{AB}` | `1`        | `1`       | `1`        | `1`                   |

Les intentions (`pedagogical-simplify/pipeline.ts`, décision de David du 2026-10-12) commencent
par une étape `length-radical` (« Une longueur est positive : √(AB²) = AB », catégorie
`radicaux`) : chaque racine carrée qui **disparaît** quand ses longueurs sont positives
(`normalize` avec l'oracle des longueurs) est remplacée ; `√(8AB²)` et `√(AA²)` restent à
l'intention. Non-régression : banc avant/après sur les 4 122 chaînes de l'empreinte —
3 328 saisies en mode produit et 3 143 sans longueur en mode longueur, `simplify`, `solve`,
`areEquivalent` et les 4 intentions (résultat et règles des étapes) identiques (une
différence de `simplify` sur `(x+y+…+d)^8`, due au délai de 300 ms du banc, absente au
re-tirage) (non vérifié le 2026-12-08).

_Vérifié le 2026-12-08._

## Non couvert

**Les grandeurs avec unités** n'entrent pas dans ce panel : elles ne se lisent
pas en LaTeX (`12000[m]` n'est pas du LaTeX) mais par le parseur maison. Elles
ont leur propre couverture dans `src/lib/mathAST/tidy/__tests__/`.

**Les étapes** non plus : ce panel ne compare que le RÉSULTAT. La narration des
étapes pédagogiques — « On reconnaît un trinôme carré parfait » — est pinnée
par les snapshots de `pedagogical-simplify/__tests__/`.

_Vérifié le 2026-12-08._
