---
rubrique: outils
couvre:
  - 'src/lib/mathAST/**'
verifie: 2026-12-08
---

## En clair

### Ce que ça fait

**mathAST** est le **moteur de maths** de Chiphre : la partie qui **comprend** une expression
comme un prof la comprend, et pas comme une suite de caractères. Pour lui, `2(x+1)` est « le
produit de 2 par la somme de x et de 1 », et il sait que cela vaut `2x+2`.

Il fait quatre choses :

- **lire** ce qu'on tape : la réponse d'un élève dans une case, une ligne de l'Atelier, une
  formule d'énoncé ;
- **calculer** : mettre au propre (`2x+3x−x` → `4x`), réduire, développer, factoriser, dériver,
  trouver une primitive, une limite, le signe, les variations, résoudre une équation ou une
  inéquation, trouver l'ensemble de définition, convertir des unités ;
- **juger** : deux expressions sont-elles égales ? La réponse est-elle bien écrite ?
- **écrire** le résultat proprement et, quand on le demande, **les étapes en français**, comme
  dans un cahier, adaptées au niveau de l'élève.

Il n'a pas d'écran à lui : on le voit à travers les autres parties de Chiphre.

- **La correction des réponses** : quand un élève tape `2x+2` et que l'attendu est `2(x+1)`, le
  moteur dit d'abord si la **valeur** est juste (oui), puis si l'**écriture** convient à la
  consigne. Si la consigne demande une forme factorisée, la réponse est fausse. Un `+0` ou un
  `1×` inutile vaut un avertissement, ou une faute, selon le réglage du modèle de question.
- **Le type d'erreur** : une réponse fausse est examinée pour deviner l'erreur faite (signe
  oublié, inverse, carré en trop, terme oublié…). Le prof la voit dans le détail des erreurs
  d'une évaluation et dans le suivi d'un point du programme ; la note ne change jamais.
- **L'Atelier** : chaque commande (`.simplifier`, `.développer`, `.factoriser`, `.dériver`,
  `.résoudre`, `.limite`, `.réciproque`…) est un calcul du moteur, et le « Comment ? » donne ses
  étapes (voir [Atelier](../atelier.md)).
- **Les modèles de questions** : les nombres tirés au hasard, les calculs de l'énoncé
  (`{{eval:…}}`), les corrections détaillées générées.
- **Le grapheur, la géométrie, la Structure d'une expression** : les courbes, les calculs des
  figures, la lecture en français d'une expression.

Il est gros (plus de 600 fichiers de code et environ 15 000 tests, compte du 2026-12-08),
parce que chaque notion du programme y a sa partie.

### Comment s'en servir

**L'élève** ne le voit pas : il tape sa réponse, et le verdict, les messages (« écris le nombre
devant la lettre ») et les étapes de la correction viennent du moteur.

**Le prof** s'en sert sans le savoir, en réglant un **modèle de question** : la forme demandée
(développée, factorisée, fraction irréductible…), ce qui est toléré (un signe `+` inutile, un
zéro inutile), les hypothèses de l'énoncé (« x > 0 », « n entier »). Pour essayer un calcul,
l'**Atelier** suffit.

**David, ou Claude pour lui** :

- sonder le moteur depuis le terminal : `pnpm math` (voir [pnpm math](../pnpm-math.md)), qui
  répond comme l'Atelier ;
- un défaut de calcul trouvé → au registre des écarts (domaine `mathAST`) ;
- un changement dans le moteur passe par l'agent spécialisé `mathast-expert` et une relecture en
  modèle Opus, parce qu'une erreur ici rend fausses des réponses justes dans toutes les questions.

### Les décisions et pourquoi

- **La correction se fait dans le navigateur de l'élève** (ADR 0001, 2026-09-13) : réponse
  immédiate, sans serveur. Pour une **évaluation notée**, le serveur refait la correction
  (ADR 0015, 2026-09-30), pour qu'un élève ne puisse pas tricher.
- **Un moteur écrit pour Chiphre**, plutôt qu'une bibliothèque existante : il fallait des étapes
  en français, au niveau de l'élève, et un juge qui sait ce qu'est une « forme factorisée ».
- **Comparer et écrire sont deux choses** (ADR 0006, 2026-09-20) : pour juger, le moteur a le droit de tout
  développer et de tout réduire en coulisse ; pour écrire, il ne montre que ce qu'un prof
  écrirait.
- **Deux expressions sont égales quand elles ont la même valeur partout où toutes deux existent**
  (voir [Ce que l'équivalence veut dire](convention-equivalence.md)) : `(x²−1)/(x−1)` vaut
  `x+1`. Les hypothèses de l'énoncé (« x > 0 ») restreignent la comparaison (ADR 0012, 2026-09-29).
- **Un seul moteur pour réécrire, avec quatre consignes** : réduire, développer, factoriser, et
  « le plus propre » (ADR 0007, 2026-09-21). Il y en avait deux, qui ne donnaient pas toujours la même chose ;
  la fusion est finie depuis le 2026-12-13. La factorisation a son moteur commun (ADR 0024, 2026-10-11).
- **La forme montrée dépend du but** (ADR 0032, 2026-10-22) : la même dérivée est réduite pour
  répondre à « calculer f′(x) » et factorisée pour étudier son signe. Le moteur ne devine
  jamais le but : c'est la question ou la commande qui le dit.

### Ce qu'on pourrait améliorer

- **35 écarts du registre** concernent le moteur, dont 15 visibles. Exemples : des limites de Terminale
  (arctan en +∞, `x e^{1/x} − x`) restent sans réponse ; `∛(1/2)` et `1/∛2` ne sont pas jugés
  égaux, alors qu'un élève pourrait écrire l'une pour l'autre.
- **Des questions laissées à David** : un `(eˣ)²` tapé doit-il rester tel quel, alors que
  `.simplifier` le récrit en `e^{2x}` ? Quand passer les anciens modèles à la correction générée
  automatiquement (« plus tard », décision de David) ?
- **Des cas rares non simplifiés**, sans élève concerné : `√(x²y²)`, `⁴√(x⁴)`, `x/(2√x)`.
- **Quand un calcul ne marche pas**, les fonctions de calcul ne réagissent pas toutes de la même
  façon (certaines rendent une valeur vide, d'autres une erreur) : une règle commune reste à
  écrire.

# Le moteur de maths (mathAST)

> Code : `src/lib/mathAST/` · Agent spécialisé : `mathast-expert` (`.claude/agents/mathast-expert.md`).
> Cette page remplace la vue d'ensemble de juin 2026 et le `README.md` de `src/lib/mathAST/`
> (janvier), écrits avant `tidy`, la réécriture de `simplify()` (#378 → #389) et l'ADR 0007.
> Revérifiée en entier le 2026-12-08 (`verifie:`). Depuis le 2026-12-01, chaque section porte sa propre date (« _Vérifié le AAAA-MM-JJ._ » en fin de section).

## À quoi ça sert

C'est le moteur mathématique de Chiphre : il **lit** une expression (LaTeX de MathLive ou
syntaxe maison des gabarits), la **représente** en arbre immuable (`MathNode`), **calcule**
dessus (mise au propre, simplification, équivalence, dérivée, primitive, limite, signe,
variations, résolution, domaine, unités) et **écrit** le résultat (LaTeX, syntaxe maison),
avec au besoin les **étapes pédagogiques** en français, adaptées au niveau scolaire.

Deux usages portent tout le reste :

- **la correction des réponses d'élèves** : `areEquivalent` (la valeur est-elle juste ?)
  puis `checkForm` (l'écriture est-elle acceptable ?). Elle tourne **dans le navigateur**
  (ADR 0001) ;
- **la génération et l'affichage** : gabarits de questions, corrections détaillées,
  atelier, grapheur et géométrie.

Bibliothèque pure : ni base de données, ni réseau, ni `eval` JavaScript. Consommateurs
principaux (imports de `#lib/mathAST/index.ts` hors du module) : `src/lib/atelier/`,
`src/lib/questions/`, `src/lib/geometry-core/`, `src/lib/math/`,
`src/lib/components/`, `src/lib/ubumark/`,
`src/lib/grapheur/`, `src/lib/worksheets/`.

Taille au 2026-12-08 : 624 fichiers `.ts` hors tests (~234 000 lignes), 652 fichiers de
test, ~15 000 cas (`it(`/`test(`).

_Vérifié le 2026-12-08._

## Carte du code

### Fichiers racine

- `types.ts` — l'union `MathNode` (31 variantes), `NodeMetadata`, styles d'affichage
- `factory.ts` — constructeurs de nœuds, regroupés dans l'espace de noms `MathAST`
- `guards.ts` — prédicats de type (`isAddition`, `isDelimiter`, `isFraction`, `isMinusOne`…)
- `transforms.ts` — `mapNode`, `mapNodeTopDown`, `findNodes`, `findFirst`, `replaceNode`, `withMetadata`, `getChildren`, `cloneNode`, `countNodes`, `getDepth`, `stripUnnecessaryBrackets`
- `visitor.ts` — `visitAST`, `transformAST`
- `flatten.ts` — `flattenSumShallow/Deep`, `flattenProductShallow/Deep`, `unflattenSum`, `unflattenProduct`, `unflattenRelationChain`, `flipSign`
- `comparison-backwards.ts` — `comparisonReadBackwards` : une inégalité ou un encadrement lu de droite à gauche (`3 ⩾ x > −2` → `−2 < x ⩽ 3`), pour `areEquivalent` et `checkForm` (outil n° 81)
- `equivalence.ts`, `equivalence-core.ts` — `areEquivalent` : le **décideur** de la correction
- `assumptions.ts` — hypothèses de l'énoncé (« x > 0 », « n entier », ADR 0012) traduites pour le décideur
- `digit-grouping.ts` — **la** règle des espaces de groupement (BIPM : facultative jusqu'à 4 chiffres, exigée dès 5, chaque côté de la virgule à part ; `SCHOOL_MIN_DIGITS_FOR_GROUPING` = 4 pour un modèle « Espaces dès 4 chiffres »), partagée par le juge, `french-math.ts` et l'atelier ; `ungroupNumbers`, le sens inverse à la saisie (`123 450 + 1` → `123450 + 1`, V353), pour la conduite et la calculatrice
- `cosmetic-transforms.ts` — `checkForm` et ses transformations (contraintes de forme de la correction) ; tests d'écriture d'un nombre (`isSimpleNumberLatex`, `isNumberOrNumberFractionLatex`, `isQuantityValueLatex` ; ce dernier veut une fraction écrite `\frac`, `6\div2` y est un calcul, alors que `isNumberOrNumberFractionLatex` accepte `6\div2` et `6/2`, mesuré le 2026-12-08)
- `expression-error-kind.ts` — `guessExpressionErrorKind(réponse, attendu)` : type d'une réponse **fausse** quand l'attendu contient une lettre (terme oublié, signe d'un terme, réponse opposée, signe dans une somme imbriquée, réponse = k × attendu avec k entier ou inverse d'un entier, au signe près, un exposant entier remplacé par un autre entier de [−9 ; 9], un quotient renversé hors exposant), lu par évaluation numérique en 10 points fixes ; les candidats sont fabriqués depuis l'arbre de l'attendu (`flattenSumShallow`) ; `null` si deux familles collent, si la réponse a la valeur de l'attendu, si l'attendu est constant, hors domaine sur trop de points, équation, inégalité, unité, pourcentage, vecteur, plus de 300 caractères (chantier `erreurs-expressions`, ne lève jamais)
- `error-kind.ts` — `guessErrorKind(réponse, attendu)` : type d'une réponse **fausse** (opposé, ×10ᵏ avec |k| ≤ 3, inverse, double, moitié, carré oublié / en trop), lu sur les valeurs ; `null` si la réponse n'est pas une écriture finale de nombre, si l'attendu vaut 0 ou ±1, est littéral ou en pourcentage, ou si deux types collent (chantier `type-erreur`, calculé à la lecture, ne change pas la note)
- `superflu/` — Registre des règles de superflu (`rules.ts` : identifiant, libellé, message, transformation) et leurs transformations (`transforms.ts`), lus par `checkForm`, l'éditeur de modèles, les messages et le schéma Zod
- `decimal-comma.ts` — la virgule décimale nue (`3,14`) : nombre ou séparateur
- `latex-generator.ts` — `toLatex`, `LatexGenerator` (options `renderMetadata`, `preserveHoles`) ; `\times` d'un produit implicite qui ne se relirait pas (`3 \times 3x^2`, `x \times 3^x`, `juxtaposesDigits`) ; un `\dfrac` tait la parenthèse de groupement qui enveloppe tout son numérateur ou dénominateur (`(x^2-1)/(x+1)` → `\dfrac{x^2 - 1}{x + 1}`, `fractionPart`, E9 : l'arbre la garde)
- `custom-generator.ts` — `toCustom`, `CustomGenerator` (syntaxe maison)
- `requested-form.ts` — `requestedForm`, `requestedFormTitle` : la forme de la réponse finale demandée par l'énoncé pour une dérivée ou une primitive (factorisée, développée ; D4), lue par `pedagogical-differentiation/tidy-step.ts` et `pedagogical-integration/pipeline.ts`
- `pretty-print.ts` — `prettyPrint` (débogage)
- `index.ts` — point d'entrée `#lib/mathAST/index.ts`

_Vérifié le 2026-12-08._

### Sous-dossiers

- **Lire et écrire** —
- `parser/` — `parseLatex`/`parseLatexSafe` (`latex/` : Pratt par défaut, `rd` en option) ; `custom/` : syntaxe maison (`parseCustom`), motifs (`parsePattern`), règles (`parseRule`), contraintes ; `security.ts` (plafonds)
- **Mettre au propre, comparer** —
- `tidy/` — `tidy` : mise au propre **sans jamais développer** ; raconte ses gestes (`TidyStepRecorder`) ; grandeurs (`unitChoice`, une unité tapée par défaut, durées en h-min-s : `tidy/duration.ts`, 2026-11-02) ; ordre des termes rangé ou écrit (`order`, `tidyTerms`) ; domaine gardé (S3 : `x/x` et `ln(x) − ln(x)` restent, `tidy/sign.ts` ; sin et cos bornés, `sin(x) + 2` ne s'annule pas : `tidy/bounds.ts`, rationnels exacts) ; ordre des facteurs : valeurs (`√2`, `ln 2` : comme un coefficient, Q30), lettres, parenthèses (ordre écrit), fonctions, exponentielles (Q13, `tidy/order.ts`, [tidy-spec.md](tidy-spec.md) étape 8) ; ordre des termes : le degré ne compte que les inconnues, une constante est de degré 0 (`x + √2`, `x² + 2x + √5`, `x + 1 + √2`, Q14)
- `normal/` — `normalize` → `NormalForm` (forme normale rationnelle ; la racine d'une fraction numérique y est rationalisée, `√(1/3) = √3/3` — [convention](convention-equivalence.md#racine-dune-fraction-numérique--même-valeur-que-sa-forme-rationalisée)), `denormalize`, `canonicalForm` / `exactRational` / `polynomialCoefficients` (`canonical-form.ts` : la forme normale réécrite en arbre et ce qu'on y lit, usage interne), `equivalenceForm`, `hashMathNode`, `nodesEqual`
- `pattern/` — motifs (`P`, `tryMatch`), règles, jeux de règles, `verifyForm` — voir [pattern-matching.md](pattern-matching.md)
- `common/` — fonction de coût portée du Compute Engine (`cost.ts` : `computeCost`), `numericNode`, interruption (`AbortError`), bases des enregistreurs et rendus d'étapes, constructeurs simplifiants (`common/simplify.ts`), `e`, `i` jamais variables (`common/reserved-letters.ts`), signe d'une constante sur sa valeur (`constantSign`, `common/constant-sign.ts`)
- `numtype/` — inférence du type numérique (entier, rationnel, réel…) et `TypeContext`
- **Calculer** —
- `eval/` — `substitute`, `evaluate`, `evaluateAstWithModifiers` (`{{eval}}`, grandeurs comprises), `exactValueToShow` (`exact-value.ts`, la valeur exacte à afficher commune, voir ci-dessous), l'encadrement garanti d'une valeur (`enclosure/`, voir « La valeur approchée garantie »), `compile`/`createSafeEvaluator` ; arrondi exact et écriture à N décimales (`decimal-rounding.ts` : `;aN`, `;pN`, `;dN`, `round(x, n)`, contrat dans [ubumark.md](../ubumark.md) « Décimales et arrondis ») ; `round(x)` : la moitié loin de zéro (`round(-2,5)` = −3) dans `normalize`, `evaluate`, l'encadrement et `compile` (`roundRational`, `roundHalfAwayFromZero` de `normal/rational.ts`, V225) ; avertissements non bloquants des tirages (`eval-warnings.ts`, `collectEvalWarnings` / `warnEval`, lus par `question:specs`) ; `indexVariables` / `hasIndexedVariables` (`index-variables.ts`, inconnues indicées `x_1` aplaties en une variable, console et `solve`) ; `forbiddenValue` (`forbidden-value.ts`, `.eval`) : la cause, la plus intérieure, qui prive un calcul sans lettre de valeur réelle (dénominateur nul, racine d'indice pair d'un négatif, logarithme ⩽ 0, 0 à une puissance négative, exposant non entier d'un négatif, tangente où cos s'annule, arcsin/arccos hors de [−1 ; 1]), lue exactement — à ne pas confondre avec `integration/forbidden-value.ts` ; `root(a, n)` (forme du solveur et de `denormalize`) s'évalue et se compile comme `\sqrt[n]{a}`
- `differentiation/` — `differentiate` ; `local-formula.ts` (2026-12-07) : la formule d'une expression là où le signe de ce qu'elle contient est connu. `differentiate` refuse |u| et ⌊u⌋ ; près d'un point où u a un signe strict, |u| vaut u ou −u, et ⌊u⌋ est constant là où u n'est pas entier. `derivativeAt` (en un point : `g'(3)` de |x − 2| → 1, la pente de `.tangente abs(x) en -3` ; là où u s'annule, formules à gauche et à droite, signe de u par sa première dérivée non nulle, comparées exactement : `x|x|` en 0 → 0 ; u(a) en rationnel exact) ; `formulaUnderSigns` (sur un ensemble : √(u²) → |u| → ±u sous une hypothèse) ; au point anguleux ou de saut, `NotDifferentiableAt` dit la raison
- `integration/` — `integrate` (primitives, intégrales définies, numérique)
- `limits/` — limites (dont `analyzeSign` unilatéral de `limits/one-sided.ts`)
- `solve/` — `solve`, `solveEquation` ; `solve/linear-system.ts` : systèmes 2 × 2 du premier degré (`solveLinearSystem`, voir « Systèmes de deux équations » plus bas)
- `reciprocal/` — `computeReciprocal` : f⁻¹ sur un intervalle, ensembles de départ et d'arrivée, étapes, refus (non bijective — sin, cos, tan : arcsin… nommée, sans commande —, constante, ne sait pas) — voir [reciproque.md](reciproque.md)
- `domain/` — `computeDomain`, `findZeros`, intervalles
- `periodic-points/` — **la** forme des valeurs qui reviennent (points de base + période commune + points isolés, ADR 0047) et ses opérations : réunion, points communs, différence, appartenance, mise en écriture. Exact quand les points se lisent `c + qπ` ; comparaison approchée sur demande de l'appelant (le solveur seul). N'importe ni `domain/` ni `solve/` : `PeriodicExclusion` (`basePoints`, `isolatedPoints`) et `PeriodicSolutionFamily` (`isolatedSolutions`) passent par elle
- `factor/` — noyau exact de factorisation (ADR 0024) : `factorPolynomial`, `factorizationToNode` ; lecture exacte des polynômes, racines ±p/q et Δ partagées avec `domain/` — voir [§ factor/](#factor--le-moteur-commun-de-factorisation)
- `sign/` — `analyzeSign` (tableaux de signes) : domaine, zéros (par `solve`), découpage, puis signe de chaque morceau par **règles** (`helpers/interval-sign.ts`) : nombre, variable selon les bornes (bornes exactes `7/3`, `√2` comprises), −u, règle des signes d'un produit et d'un quotient, puissance, a^u > 0 quand a > 0 (`eˣ`, `2^{−x}`), fonctions de signe connu ; **affine** du signe de a à droite de la racine, **trinôme** du signe de a hors des racines (Δ exact, Δ < 0 : partout) ; **somme** de termes tous ≥ 0 dont un > 0 → > 0 (de même ≤), avec « positif ou nul » interne au module pour x⁴, |u|, √u (x⁴ + eˣ > 0 sans les zéros). Faute de règle : échantillonnage **facteur par facteur** (`sampleSignByFactors`, `helpers/sampling.ts`) — chaque facteur non tranché se mesure seul, puis la règle des signes ; échantillonner le produit entier lisait « nul » un produit minuscule ((x − 50)·e^{−x} ≈ 10⁻²³ sur ]50 ; +∞[, V164, 2026-12-06). Le signe se lit sur la forme **écrite ou factorisée** : `solveInequality` étudie la forme écrite d'un produit ou d'un quotient comparé à 0 (`canonicalForm` développe), `computeVariations` reprend la forme factorisée de f′ (`displayedDerivatives`, produit ou quotient) quand f′ calculée, développée, est lue « nulle » sur un intervalle — seulement là : partout ailleurs, elle changeait le tableau des fonctions périodiques (cos(x°), ln(sin x)) ; au-delà de 100, f′ reste « inconnue » (refus de #3552)
- `variations/` — `computeVariations`

_Vérifié le 2026-12-08 (puces jusqu'à « `taylor/` — développements de Taylor » exclue)._

- `taylor/` — développements de Taylor, coefficients exacts (V325, 2026-12-26) : `seriesCoefficients` (`series.ts`) les calcule par récurrence sur les séries (somme, produit, quotient, puissance, `exp`, `ln`, trigonométrie), sans dérivée symbolique, qui grossit à chaque ordre ; la dérivée brute les vérifie tant qu'elle est courte. Une expression sans série (`√x` en 0) garde le chemin des dérivées, décimales si le calcul exact échoue. Un coefficient qui vaut une fraction s'écrit court (`sin(1)² + cos(1)²` → 1)
- `analysis/` — continuité (`analyzeContinuity`), périodicité, symétrie (f(−x) comparé à ±f(x) par la forme d'équivalence, ADR 0006), classification, détecteurs d'identités (`structures.ts`, lus par `algebraicFactoringRules`) ; zéros hybrides exact + balayage (`roots.ts`, `critical-points.ts`), où un échantillon presque nul ne compte que si |f| y est un minimum local (`touchesZero`, `near-zero.ts`)
- `piecewise/` — `extractPiecewiseBoundaries` : ruptures d'une fonction par morceaux. `cut-markers.ts` (2026-11-28) : `extractPiecewiseCuts` (abscisses de toutes les comparaisons de x, `=`/`≠`/« ou » compris), `exactPiecewiseCuts` (les mêmes avec leur borne écrite, `√2`, et `complete` : `false` quand une comparaison n'a pas été lue, `2x < 3`), `cutMarkers` (ronds d'une coupure d'après la VALEUR : f(a) comparée aux limites à gauche et à droite, trois sondes à 10⁻², 10⁻⁴, 10⁻⁶ × max(1, |a|) — limite si leur écart diminue en s'approchant, sinon côté infini écarté (`ln x`, `1/x`) ; bornes calculées par `compile`, `1/2`, `π`, `2k` compris), `avoidingCuts` — règle commune de `geometry-core` (`functionToSVG`) et du grapheur (`curveMarkers`). Le nœud `piecewise` se **calcule** dans `evaluate` (`eval/evaluate.ts`, `reducePiecewise`, avant les deux modes) : premier morceau dont la condition se tranche vraie (comme une comparaison tapée seule : égalité exacte, puis signe), seul ce morceau est calculé ; condition non tranchée avant → nœud gardé ; aucune vraie et pas de `sinon` → `unevaluable`, « Aucun morceau ne s’applique pour cette valeur » (`NO_PIECE_APPLIES`). Il se **relit** en LaTeX : `\begin{cases} v & c \\ … \end{cases}` (`parseCasesContent`, `parser/latex/parser-pratt.ts`), `\text{si}`/`\text{pour}` sautés devant la condition, dernière ligne `v & \text{sinon}` → `otherwise`, ligne sans condition refusée ; aller-retour avec `toLatex`. Le parseur maison ne relit PAS `{ v si c, … }` (seul `geometry-core/dsl/piecewise-parser.ts` le lit)
- `matrix/` — opérations matricielles
- `units/` — unités physiques (`parse`, `format`, conversions, `selectBestUnit`) ; dimension `information` (octet, bit, multiples nommés un à un, 2026-10-13 ; `Ko` accepté pour `ko`, 2026-10-18) — doc : `units/README.md`, notation : [notation-unites.md](../../pratiques/notation-unites.md), contrat : [grandeurs.md](../grandeurs.md)
- `dimensional/` — analyse dimensionnelle
- **Raconter** —
- `pedagogical-simplify/` — `rewrite` : quatre intentions (`RewriteToward`) ; `explainExpansion` (`expand-explained.ts`) : la seule rédaction montrée de `expanded` (atelier, corrections, démo), par `writeExpandSteps` (`expand-steps.ts`, ordre du manuel `expand-order.ts`) ; `simplifiedKeepingDomain` (`keep-domain.ts`) : simplifier sans changer le domaine (S3) — l'entrée reçoit ses parenthèses implicites (`withImpliedParentheses` : arbre de session, `u_{n+1}`) et l'expression gardée telle quelle garde l'ordre tapé de ses termes (`order: 'kept'`, 2026-12-13), coupé avant la première étape qui le change (un `ln-product` / `ln-quotient` qui ne sert qu'à une annulation qui le change part avec elle : la ligne garde l'écriture tapée, V82) — la réponse de `.simplify` du registre et de l'Atelier, qui y ajoute ses étapes et son bouton « Simplifier pour … » (registre-reference, 2026-11-03) ; `finishedUnderCondition` (`finish.ts`, 2026-11-29) : le calcul du moteur fini sous condition, en étapes (parenthèses après un −, termes qui s'annulent, `ln 6 − ln 2 = ln(6/2)`, règle `ln-quotient-combine`) ; dans `pipeline.ts`, `exp-ln` se lit de haut en bas avant le passage remontant (`e^{ln(x²)} = x²`, L63), et chaque étape d'un passage a son image (une étape par suite de réécritures d'une même règle, l'arbre entre deux règles rejoué par `applyRulesDeepOnceLimited`) ; une ligne ramenée à la saisie la garde telle quelle, dans l'ordre tapé (`KeptDomain.asTyped`) ; `cleanest` raconte aussi ce que le repli du moteur de calcul faisait en silence (chantier fusion-moteurs, 2026-12-13) : A/A dont A ne s'annule jamais (`nonzero-quotient.ts`, critère `domainChange`), une somme de fractions au même dénominateur si c'est strictement plus court (`same-denominator.ts`, `.simplifier` seul : option `sameDenominator` ; ailleurs la somme reste), `(a²)^{1/2} = |a|` (règle `half-power-of-square`), une parenthèse à somme intérieure enlevée avant de distribuer (`expand-steps.ts`), et, avant `tidy`, quatre familles de calculs de nombres (`number-calculation.ts`, outil 122 : quotient de complexes par le conjugué, racine chassée d'un dénominateur a ± b par la quantité conjuguée, valeurs remarquables d'arcsin / arccos / arctan, factorielles et binomiaux ; chaque image est vérifiée égale à l'entrée, sinon la famille s'abstient, et `numberCalculationRemark` dit pourquoi `arcsin(2)` ou `(1,5)!` restent écrits) ; sans étape, `.simplifier` garde l'expression écrite, sauf un calcul de nombres (`shownWithoutSteps`, `without-steps.ts` : sans lettre, résultat exact fait de nombres, π, e, i, opérations, puissances et racines, montré s'il évalue quelque chose ou raccourcit un nombre déjà exact — `10!/6!` → `5040`, `arctan(1)` → `π/4`, `1/(√2−1)` → `1 + √2` ; un décimal tapé ne devient pas une fraction ; `7y(9−2y)`, `1/√x`, `1 − 1/e`, `3 ln 4`, `0,5π`, `100 %` restent), le bouton « Simplifier pour … » inchangé ; `simplifyWithCondition(node, { withoutSteps: 'computed' })` rend le résultat du moteur de calcul à un calcul interne (`sequence-variations.ts`)
- `hypotheses/`, `pedagogical-simplify/under-condition.ts` — `avec CONDITION` / `dans ENSEMBLE` (`splitHypotheses`, `readHypotheses`, `hypothesisVerdict`) et la simplification SOUS CONDITION (`UnderCondition` : `x/x` → `1`, pour x ≠ 0 ; `simplifyWithCondition`, `literalKeepingDomain`) : lus par le registre (`.simplify`, expression seule : champs `note` et `underCondition`) et par l'Atelier, qui en fait son bouton « Simplifier pour … » (registre-reference, étape H, 2026-11-29) ; `erasedRestriction` : la restriction de f que l'écriture de f′ a effacée, dite par `.diff` dans `answer` (`1/x, pour x > 0`, champ `restriction`) et ôtée par l'hypothèse qui la garantit (`conditionsLeft`) ; `signed-line.ts` (V151, 2026-12-07) : `avec` / `dans` comptent aussi pour `.simplifier` et `.dériver` (`lineUnderSigns`, `outputWithTypedExpression`) — sous une hypothèse de signe, √(u²) → |u| → ±u (`.simplifier sqrt(x^2) avec x ≥ 0` → `x`, `.dériver abs(x) avec x > 0` → `1`), la réponse disant l'expression tapée ; l'hypothèse ayant servi, la note « ne change rien » ne se dit pas. `.limite … avec/dans` : la condition donne le côté du point (`concludeLimit`, V153), `.réciproque … avec/dans` est lu comme `sur` (`reciprocalLineParts`, V154), refus si la condition porte sur une autre lettre. _Vérifié le 2026-12-07._
- `pedagogical-simplify/factor-answer.ts`, `expand-answer.ts` — la réponse de `.factoriser` et de `.développer` (`factorAnswer`, `expandAnswer`), commune aux commandes `factor` / `expand` du registre et à l'Atelier : réponse, phrase « rien à faire / pas su » ou refus, et la simplification sous condition (Q1 de `registre-reference`, 2026-11-29) ; `.développer` dit aussi « On peut simplifier davantage pour x ≠ … » quand `tidy` n'y arrive pas mais que le calcul de `.simplifier` (`simplifyWithCondition`) y arrive (`(x+1)(x-1)/(x+1)`, V152, 2026-12-07). Refus écrits pour l'élève (`INPUT_REFUSED`, montrés tels quels par la conduite, 2026-12-07) : `.résoudre 2+2` → « L’entrée doit être une équation, comme 2x + 3 = 0. » (V216), `.dériver` seul → « Rien à dériver : écris une expression après « dériver », comme dériver x^3. » (V217)
- `cli/core/limit-answer.ts` — la réponse de `.limite`, commune à la commande `limit` du registre et à l'Atelier : lecture de `EXPR en POINT` (`splitLimitLine`, `readLimitPoint`, `limitLetter`), puis `concludeLimit` — le point peut préciser le domaine (`0 avec x > 0`, `0 dans ]0;+∞[` : la condition devient le côté, V153) ; la valeur seule (`answer` : `2`, `+\infty`, `\dfrac{1}{k}` « pour k ≠ 0 ») avec la formule `\lim … = 2` à côté, une phrase sans réponse (« Pas de limite … », « Je ne sais pas … ») ; une équation est refusée (`relationRefusal`) (Q1 de `registre-reference`, 2026-11-30)
- `cli/core/reciprocal-answer.ts` — la réponse de `.réciproque`, commune à la commande `reciprocal` du registre et à l'Atelier : `reciprocalOfExpression` (expression sans nom : lettre, paramètres, ensemble après « sur ») et `reciprocalOfNamedFunction` (fonction de la session), puis `concludeReciprocal` — la formule et **toujours** ses deux ensembles, départ → arrivée (`\dfrac{x - 3}{2}\text{,}\quad \mathbb{R} \to \mathbb{R}` ; nommée : `f^{-1}\left( x \right) = …`) ; une équation est refusée (`reciprocalRelationRefusal`), « sur » sans intervalle aussi (`reciprocalLineRefusal`), une fonction de la session à plusieurs variables de même (commande `reciprocal`, Q-R7) (Q1 de `registre-reference`, 2026-11-30)
- `cli/core/derivative-name.ts` — le nom d'une dérivée, commun à `.diff` du registre et à l'Atelier : une fonction de la session citée par son nom seul (`f`, `f(x)`, `f'` — `typedFunctionName`, `namesTheFunction`) répond `f'\left( x \right) = 2 x`, texte `f'(x) = 2x` (`namedDerivative`, qui préfixe `answer` et la réponse du champ `restriction`) ; une expression (`f(x)+1`, `f(2x)`, `f(t)` pour f en x, `f ; t`) rend la dérivée seule. Une fonction à plusieurs variables citée par son nom seul est refusée (« f a deux variables : écris par rapport à laquelle dériver, .dériver f(x,y) ; y. » — aucune mémoire ne range plus une telle fonction depuis la PR C9b), et `.diff` pose les valeurs du contexte dans les formules des fonctions (`a = 2`, f(x) = a·x+1 → `f'(x) = 2`) (registre-reference, 2026-11-30)
- `cli/core/definition-line.ts` — LA lecture d'une ligne qui définit (étape C de `registre-reference`, PR C2 ; ADR 0048), commune à l'Atelier, à `pnpm math` et à la porte du registre : depuis la PR C6a, elle rend à part l'ensemble écrit après « sur » ou « pour » (`DefinitionLine.set`, une écriture par morceaux restant entière dans `body`) et refuse « si » suivi d'une comparaison (« Écris « pour » : … ») ; `readDefinitionLine(ligne, noms)` répond « ceci définit f » (`DefinitionLine` : nom, paramètre, membre de droite), un refus, ou `null` (une question, un calcul) et n'écrit rien. La FORME du membre de gauche décide (David, 2026-12-02) : un nom d'une lettre seul (`a = 2`, `u_1 = 3`) ou `f(lettre)` (`f(x) = 2x+3`, `u(n) = 2n+1`, parenthèses de MathLive comprises) définit et redéfinit ; `f(2) = 4`, `2a = 4`, `sin(x) = 2`, `ab = 3` sont des questions ; « == » et « => » ne définissent jamais ; `f(a) = 4` quand `a` est une valeur PRÊTE et `f` une fonction ou une suite de l'appelant est une question (f absente, ou a en attente : la ligne reste une définition, le rangement refuse la lettre prise) ; plusieurs LETTRES entre parenthèses (`f(x,y) = …`, pas `f(1,5) = …`) → refus `SEVERAL_VARIABLES_MESSAGE`. La porte (`execute` / `executeTyped` de `web-repl-engine.ts`) rend cette lecture dans `ReplExecutionResult.definition` sans rien ranger ; le contexte porte pour cela `names`, tous les noms pris et leur genre (`calculation-context.ts`). Sans contexte, le contexte vide (`NO_CONTEXT`, PR C9b) : la ligne est lue de même ; `a := 2`, `b <- 5`, `f(x) := …` sont refusés d'une phrase, celle de l'Atelier (`cli/core/assignment-refusal.ts`). Le rangement en deux temps vit à côté de la mémoire (`src/lib/object-memory/definition.ts`, décrit dans [atelier.md](../atelier.md))
- `cli/core/calculation-context.ts` — le CONTEXTE DE CALCUL (ADR 0048), que la porte du registre reçoit avec chaque ligne et ne retient pas. Depuis la PR C6b il porte `reciprocals` (la réciproque d'une fonction, calculée par l'appelant quand une ligne la cite), lu par `context-reciprocals.ts`. Depuis la PR C6a il porte `sets` (l'ensemble de définition des fonctions qui en ont un) et `piecewise` (les fonctions par morceaux), lus par `context-sets.ts` et `context-pieces.ts`. Depuis la PR C5 de `registre-reference` (2026-12-02) il porte aussi `recurrences` (les suites récurrentes de l'appelant : relation, premier rang, premier terme — `RecurrenceSequence`, `eval-state.ts`, avec `waiting`, la phrase de l'appelant quand la suite attend une valeur : ses termes se refusent avec elle) et `firstRanks` (le premier rang des suites explicites qui ne commencent pas à 0, lu par `.variations u` et `.résoudre` sur les rangs via `EvalState.firstRanks`). Avec lui, le registre itère les termes d'une récurrence (`withRecurrenceTerms`, un refus cite `u_3` tel que tapé : `withTypedTerms`), refuse une récurrence dans une commande (`recurrenceRefusalIn`, `context-arguments.ts` ; `.diff u` et `.limit u` gardent leur phrase, une commande d'écriture écrit ce qui est tapé), et répond `.eval u en n=3` par le terme (`evaluatedTermLine`). `definition-line.ts` lit `u(n+1) = … [avec u(0) = 3]` (`DefinitionLine.recurrence`) et `u(0) = 3` seul quand u est une récurrence de l'appelant (`first-term`, champ `firstTerm` de la réponse de la porte). Une réponse sur les rangs entiers porte `onRanks` (refus compris), un calcul avec un terme approché `approximateTerms` ; `.résoudre u(n) > b` (une autre lettre que n) est refusé sur les rangs (`OTHER_LETTERS_ON_RANKS`) ; `withContextArgument` laisse à `.solve`, `.variations`, `.limit` l'argument qui cite une suite explicite (`RANK_COMMANDS`), sauf `onReals` (les étapes sur ℝ de l'Atelier). Depuis la PR C9a il porte aussi `mode` (exact / décimal ; absent : exact) et `previous` (la dernière réponse, `LastAnswer` : dernière expression, dernière grandeur et l'écriture que l'élève en a vue), tenus par la mémoire des objets de l'appelant ; la porte rend `ReplExecutionResult.mode` quand la ligne règle le mode et `lastAnswer` quand la dernière réponse change (`withAnswerState`) — le registre ne garde ni l'un ni l'autre d'un appel à l'autre. `.mode`, `.exact`, `.decimal` répondent les phrases de l'Atelier (`cli/core/calculation-mode.ts` : `MODE_MESSAGES`, `MODE_USAGE`, `currentModeMessage`, `requestedMode`, `décimal` lu avec ou sans accent), et `.latex` / `.custom` sans expression ou `.equiv` à un seul membre sont refusés (`unreadCommandRefusal`). Depuis la PR C9b, `NO_CONTEXT` est le contexte d'un appel sans contexte (le corpus, les questions du Grapheur) : le registre n'a plus de sac.
- `cli/core/context-sets.ts` — l'ENSEMBLE DE DÉFINITION des fonctions de l'appelant, lu dans une ligne (étape C de `registre-reference`, PR C6a ; ADR 0048). Le contexte de calcul porte `sets` (par nom de fonction : l'ensemble écrit après « sur » ou « pour », ou hérité des fonctions citées, son origine et ses conditions). `outsideSetRefusal` refuse une image hors de l'ensemble (`f(5)` avec f sur [0 ; 2], `f_3`, `f'(5)`, et quelle que soit l'écriture de l'argument : `f(sqrt(9))`, `f((-1))`, `f\left(-1\right)`, V179) à la porte du registre, pour toute ligne de calcul ; `citedSet` rend l'ensemble sur lequel une commande étudie les fonctions qu'elle cite (intersection ; `f(2x)` traduit par `affinePreimage`, `f(x²)` refusé par `composedMessage`) ; `valueOutsideRefusal` et `segmentOutsideRefusal` refusent `.eval` et `.integrate` hors de l'ensemble ; `sideWithinSet` garde `.limit` (point hors ensemble, côté qui en sort, bord pris du côté intérieur) ; `chosenSetAnswer` écrit la phrase de `.domain f`. Les fonctions lisent par un `SetLookup` : `setLookupOf(contexte)` pour le registre, `setLookupFrom` (`atelier/interval.ts`) pour la mémoire des objets, qui hérite les ensembles avec le même `citedSet`.
- `cli/core/context-pieces.ts` et `cli/core/piecewise-solve.ts` — les FONCTIONS PAR MORCEAUX de l'appelant (PR C6a). Le contexte porte `piecewise` (par nom : écrite par morceaux ou citant une telle fonction, sa lettre, ses morceaux — formule en x et ensemble —, la phrase de celle qui attend une valeur). `piecewiseCommandRefusal` : « f est définie par morceaux : .résoudre ne l'étudie pas encore… » ; `pendingPiecewiseRefusal` : ce qu'elle attend, à la porte. `piecewiseEquationOf` dit si `.solve f(x) = 4` se résout morceau par morceau (une seule fonction par morceaux, appelée en sa lettre, un seul signe de relation, pas de `dans`), `solveOnPieces` rend la réponse (`solve` ou `solveInequality` sur chaque morceau, les solutions du morceau gardées, la réunion écrite en LaTeX et en texte). `SolveCommand.solveOnPiecewise` s'en sert d'après `EvalState.piecewise`. Les étapes restent à l'Atelier.
- `cli/core/context-reciprocals.ts` — la RÉCIPROQUE des fonctions de l'appelant, lue dans une ligne (étape C de `registre-reference`, PR C6b ; ADR 0048). Le contexte de calcul porte `reciprocals(base, on?)`, un accès que l'appelant sert quand une ligne cite `f⁻¹` (`ContextReciprocal` : la formule en x, l'ensemble de départ, la ligne de `.reciprocal f` et ses étapes, ou la phrase du refus) — rien n'est calculé avant. `reciprocalsWritten` écrit `f^-1`, `f^(-1)`, `f⁻¹` d'une fonction de l'appelant en `f^{-1}` (à la porte du registre) ; `reciprocalsReplaced` remplace `f⁻¹(5)` et `f⁻¹` par la formule dans un arbre (de l'intérieur vers l'extérieur ; appelée par `withContextCalls` et `contextExpression`) ; `citedReciprocalRefusal` refuse un nom à indice, `f⁻¹'(2)`, `f⁻¹(x) = 2x`, une fonction sans réciproque (code `NOT_BIJECTIVE` quand le message cite des formules `$…$`), une image hors de l'ensemble de départ (lue sur l'arbre, la regex en repli pour l'argument d'une commande) ; `citedReciprocalSet` rend l'ensemble sur lequel une commande étudie une ligne qui cite `f⁻¹` (par un `ReciprocalLookup` : le registre le fabrique d'après le contexte, la mémoire des objets d'après ses objets) ; `reciprocalOfCallerFunction` répond à `.reciprocal f [sur I]` quand la cible est un nom (une fonction de l'appelant, un autre objet, un nom que personne ne porte) et dit quelle carte l'outil peut poser (`ReplExecutionResult.reciprocal`) ; une expression suit la commande `.reciprocal`, qui rend ses étapes (`steps`).
- `cli/core/context-lists.ts` — les LISTES de l'appelant, lues dans une ligne (étape C de `registre-reference`, PR C7a ; ADR 0048). Le contexte de calcul porte `lists()`, un accès relu à chaque demande (par nom : les nombres de la liste, la ligne de la grille de chacun, `numeric`). `seriesWithLists` remplace, dans l'argument de `.stats` et `.linreg`, une liste citée seule entre deux séparateurs par ses nombres, apparie `L : M` par LIGNE (`commonRows`, `valuesOn`, note `droppedNote`, refus « aucune ligne remplie en commun ») et refuse une liste prise dans un calcul (`.stats 2L`) : « Dans .stats, écris L seule : .stats L » (`listInSeriesSentence`, V182). Les nombres d'une liste y sont écrits sans exposant, 15 chiffres au plus (`written` : `1e-7`, `1/3`, V181). `listCitedRefusal` (texte d'une commande, appelée par `withContextArgument`) et `withContextCalls` (arbre d'une ligne de calcul) refusent une liste citée comme un nombre : « L est une liste : utilise .stats L ». Sans contexte, rien ne change. `atelier/pairs.ts` et `atelier/list-cited.ts` s'en servent.

_Vérifié le 2026-12-08 (puces de « `taylor/` » à « `cli/core/series-values.ts` — les VALEURS d'une série » exclue)._

- `cli/core/series-values.ts` — les VALEURS d'une série (étape C de `registre-reference`, PR C8a ; Q-C8-1). `seriesWithValues` découpe l'argument de `.stats` et `.linreg` (séparateurs « ; » et « : », prévisions après `en` / `pour`) et remplace chaque élément qui n'est pas un nombre écrit par sa valeur décimale, calculée par le moteur comme la ligne de calcul qu'il ferait tapé seul, à pleine précision (`seriesItemValue` de `web-repl-engine.ts` : `a`, `2a`, `f(2)`, `u(3)`, `1/2`, `sqrt(2)` ; rien n'en reste, ni dernière expression ni grandeur ; `.linreg` garde une fraction exacte). Une lettre seule sans valeur est refusée (« « z » n’a pas de valeur. », `unvaluedSentence`) ; le reste est laissé tel quel, la commande dit que ce ne sont pas des nombres ; l'ancienne écriture à virgules (`.stats 12,15,9`) ne lit que des nombres. Avec ou sans contexte. La réponse de `.stats` et de `.linreg` porte en plus `quantities` (`AnswerQuantity` de `cli/web/types.ts` : `id`, `label`, `value`, `text` écrit comme `output`, `exact`, `fraction` quand le calcul est exact — Q-C8-6), à côté d'`output` inchangé ; `writeTyped` y écrit la virgule. PR C8a bis : `.stats` lit aussi les fractions (`seriesItemValue(item, true)`, forme « ; » seulement ; `seriesWithValues` rend dans `approximate` les rangs des valeurs seulement approchées, par côté), range la `fraction` de chaque grandeur rationnelle (`exactSummary` de `statistics/exact-summary.ts` ; aucune si elle dépasse 40 caractères ou contredit le flottant écrit, `keptFraction`) et le tableau `frequencyRows` (`FrequencyRowQuantities` : valeur, effectif, fréquence `40 %` / `2/5`, effectif cumulé), absent du texte. V188 (2026-12-06, K11b de la calculatrice) : `.linreg` range ses prévisions (`predictions`, `AnswerPrediction` : `axis`, `given` tel que tapé, `result` en grandeur `predictedY` « y pour x = 8 » ou `predictedX`, exacte en affine, `null` sans valeur, `interpolation`, `sentence` = la ligne d'`output`), dans l'ordre tapé, absent sans prévision (`answerPrediction`, d'après les `outcomes` de `exactPredictionLines` / `changedPredictionLines`) ; avec un changement de variable, les noms des grandeurs disent la droite et le nuage (« Coefficient directeur a de z = ax + b », « … du nuage (x ; z) ») ; `writeTyped` met la virgule dans `given`, le nom, le texte et la phrase. Lois post-bac, PR L3e (2026-12-08) : `.linreg` sans changement de variable rend aussi `cloud` (les valeurs lues `xs`, `ys` en langue interne, telles qu'écrites, et les prévisions tapées) ; l'Atelier en dessine le nuage aux points qu'on déplace, la réponse et `output` ne changent pas.
- `cli/core/law-commands.ts`, `cli/core/law-lines.ts` — les LOIS au registre (étape C de `registre-reference`, PR C8b ; Q-C8-2, Q-C8-3, Q-C8-6). `lawCommand(name, argument, valueOf, lawOf)` sert `.binomial`, `.geometric`, `.uniform`, `.exponential`, `.gaussian`, `.poisson`, `.student`, `.chisquared` (français `.khideux` ; lois post-bac, PR L1b : `degreesCommand` pour ν, une probabilité loin du centre rangée depuis « 6,2 × 10⁻¹⁶ »), `.fisher`, `.gamma`, `.beta` (français `.bêta` ; lot 4, PR L4b : `twoParametersCommand`, têtes `F(d₁ ; d₂), `.hypergeometric`(français`.hypergéométrique`; PR L4b-H :`hypergeometricCommand`, trois paramètres, tête `H(N ; K ; n)`, la phrase « n tirages sans remise parmi N individus dont K succès » ; `lawDeclarationOf`lit`X ~ H(…)`;`.approcher X par B`)`, `Γ(k ; λ)`, `Bêta(a ; b)` ; `lawDeclarationOf` lit aussi `F`, `Γ`, `\Gamma`, `fisher`, `gamma`, `bêta`), `.approximate` (français `.approcher X par N | P | Z`, PR L1d : relit par `lawOf` la loi retenue de X et celle de Z, rend la même tête suivie de `approximation: …` ; `lawEvent` rend alors la probabilité ET ses lignes approchées), `lawSum(line, lawOf)` (`S = X + Y`, PR L1e : relit les deux lois retenues, rend la tête `S = X + Y` suivie des deux lois ; la phrase dit « S suit B(15 ; 0,3) » pour une famille reconnue) et `.distribution` (alias `.loi`, la loi donnée par un tableau `X 1 ; 2 : 0,5 ; 0,5`, K12b de la calculatrice : tête retenue sur deux lignes `X = …` / `P = …`, `lawHeadSentence` la dit en français ; `P(X ⩽ a)` tapé ensuite ou écrit après les probabilités, `.loi X 1 ; 2 : 0,5 ; 0,5 ; P(X ⩾ 2)`, passe par `probabilités:` du bloc, K12c) : elle écrit le bloc ```loi (`ubumark/parser/stat-chart-parser.ts`) et en construit la scène — mêmes textes et mêmes valeurs qu'une fiche, aucun calcul en double ; une loi qui se dessine y reçoit aussi F, repliée (`withFoldedCdf`, `LawScene.cdfHidden`, bouton « Répartition » de l'Atelier, lois post-bac, PR L1f-b). La scène d'une commande de loi garde ses lignes (`LawScene.block`) : `lawChartFor(block, frame)` la refait sur un cadre imposé (`LawData.frame`), pour une loi qui suit un curseur dans l'Atelier (lois post-bac, PR L1h). Le moteur (`executeLawLine`, `web-repl-engine.ts`) répond la phrase puis les lignes du dessin (`output`), la scène (`chart`), la ligne de tête (`law.head`, `X ~ B(10 ; 0,3)`) et les grandeurs rangées (`quantities`, lues dans les lignes par `lawQuantities` : `expectation`, `variance`, `deviation`, `probability1`…, `intervalLow`, `intervalHigh`, `intervalProbability`, `threshold`, `thresholdProbability`, `quantile`, `quantileHigh` — `value` et `fraction` prennent la valeur sans arrondi de la ligne quand le dessin la rend, `LawScene.indicatorValues` ; ⚠️ sinon `value` est la valeur montrée, arrondie quand `exact` est faux). **Le registre ne retient pas la loi** : l'outil garde `law.head` à côté de ses objets (`ObjectMemory.rememberLaw`) et le contexte la rend (`lawOf`) ; `P(X ⩽ 3)` tapé seul (`isEventProbability`, `lawEvent`) la relit, un quantile aussi (`P(Y ⩽ ?) = 0,95`, `QUANTILE_PROBABILITY` ; deux lignes pour `P(? ⩽ Y ⩽ ?) = p` ; lois post-bac, PR L1c), de même `E(X)`, `V(X)`, `σ(X)` (`lawMomentOf`, `lawMoment` : la ligne de la carte) et plusieurs questions séparées par « ; » (`lawQueriesOf`, `lawQueries`, une ligne chacune ; V187, V191, 2026-12-04) — sauf `E(X)` quand l'appelant a un nom `E` (`context.names`) : c'est le sien, et le mêler à d'autres questions est refusé. Un paramètre qui n'est pas un nombre écrit est calculé comme un élément de série (`seriesItemValue`) ; sans valeur il reste tel quel. Une ligne de loi est déjà dans la langue de saisie du bloc (virgule décimale, « ; ») : la porte ne la traduit pas (`isLawLine`, `door.ts`), le moteur ne lui cherche ni hypothèse ni degrés. `law-lines.ts` est le module léger (reconnaître une ligne ; `lawDeclarationOf` lit `X ~ B(10 ; 0,5)` et `declaredLawLine` en fait la commande, outil 117 ; `.normale Y μ √σ²` reçoit la variance), `law-commands.ts` charge le bloc et sa scène. `cli/core/law-calls.ts` (`lawCallsIn`, outil 118) remplace `binomiale(10 ; 0,5 ; 3)`, `binomialecumul(…)`, `géométrique(…)`, `géométriquecumul(…)` par leur valeur, prise à `lawEvent`, dans la ligne de la calculatrice et de l'Atelier (pas au registre) ; un k non entier donne 0 (cumul : sa partie entière), une valeur exacte de plus de 15 chiffres s'écrit en flottant.
- `cli/core/tabulation.ts` — `.tabulate` (`.tabuler`) au registre (étape C de `registre-reference`, PR C8c ; Q-C8-4, Q-C8-6, Q-C8c-1 à 4). `readTabulation` lit `NOM [de A à B [pas S]]` (sans pas : 1 ; une expression → la phrase qui propose un nom libre), `tabulationDefaults` (de −5 à 5, ou l'intervalle fermé de la fonction, `context.sets`), `sequenceDefaults` (premier rang et dix suivants), les phrases des refus (communes avec l'Atelier). Le moteur (`executeTabulate`, `web-repl-engine.ts`) tabule une fonction, sa dérivée `f'`, ou une suite explicite ou récurrente de l'appelant (`kindOfName`, `firstRankOf` ; en attente, en erreur, par morceaux en attente : la phrase de `notReadyMessage`) ; `f⁻¹` est refusée (« tabule f, et lis son tableau à l'envers »). Bornes et pas comptent ce qui a une valeur ; chaque abscisse est calculée exactement (`(A)+k*(S)`) puis chaque image comme la ligne `f(x₀)` tapée seule (`quietLine` : rien ne reste, ni mode ni dernière expression), au plus 200 lignes (`TOO_MANY_ROWS`) ; une suite veut un début et un pas entiers, pas avant son premier rang. Réponse : une ligne de tête, une ligne par abscisse (`f(1/3) = 1/9`, `t(1) = sin(1) ≈ 0,8415` — un décimal ou une fraction sans arrondi —, `g(0) : pas de valeur (division par zéro)`), la note quand le pas ne tombe pas juste ; et le tableau rangé `tabulation` (`AnswerTabulation`, `TabulationRow`, `TabulationCell` de `cli/web/types.ts` : bornes à écrire, lignes avec texte, valeur, LaTeX de la valeur exacte (sauf un décimal), arrondi, ou la raison d'une case vide ; un terme sans écriture exacte — récurrence `√(u(n) + 2)` — porte `approximateOnly` : texte et arrondi à 4 décimales, sans LaTeX, ligne `m(1) ≈ 1,4142`, K10a du chantier calculatrice, 2026-12-06), que `writeTyped` écrit à la française. L'Atelier y prend la lecture et écrit ses formules dans la grille (`atelier/tabulate.ts`).
- `cli/core/written-pieces.ts` — l'ÉCRITURE d'une fonction par morceaux (`piecesOf`, `piecewiseNodeOf`), venue de `atelier/piecewise.ts` à la PR C6a : `readDefinitionLine` s'en sert pour ne pas couper une écriture par morceaux au mot « pour ».
- `cli/core/context-arguments.ts` — l'ARGUMENT D'UNE COMMANDE lu avec le contexte de calcul (étape C de `registre-reference`, PR C4 ; ADR 0048) : depuis la PR C6b, il refuse une réciproque citée qui n'existe pas (`citedReciprocalRefusal`) et lit lui-même l'ensemble de départ de `f⁻¹` (`citedReciprocalSet`) ; depuis la PR C6a, il rend aussi `study` (l'ensemble des fonctions citées sur lequel `.solve`, `.variations` et `.domain` travaillent, déjà écrit dans le `dans` de l'argument ; `.domain` le reçoit par `EvalState.studiedSet`), `pieces` (une équation à résoudre morceau par morceau), la variante `reads: 'answer'` (la phrase de `.domain f`), et refuse une fonction par morceaux dans une commande d'étude (`piecewiseRefusalIn`) ; `withContextArgument(commande, texte, contexte)` rend l'argument à donner à la commande (noms remplacés, variable dite), ses parties tapées et lues (`CommandArguments`), la note des lettres mêlées, la dérivée à nommer (`DerivativeName`), ou un refus. Chaque partie d'un argument à mots-clés (`readCommandArguments`, `variable-argument.ts` : expression, bornes, valeurs après `en`, seconde expression — jamais la variable ; un intervalle, ses valeurs mot à mot, `posedValuesIn`) est lue en arbre et ses noms remplacés (`contextExpression` : valeurs prêtes ou en attente, fonctions et suites explicites citées seules, appels, dérivées ; de l'intérieur vers l'extérieur, une seule passe, une formule remplacée n'est pas relue), puis récrite par `toCustom`, et l'argument par `writeCommandArguments`. La lettre de la fonction (`context.letters` : `g(t)` → calcul en t, `g'(t) = 3t^2` ; lettres mêlées → en x et `MIXED_LETTERS_NOTE`). Refus, dans l'ordre : objet de `context.refused` cité (`refusedObjectIn` : en erreur, en attente d'une fonction) ; `.solve`, `.variations`, `.limit`, `.domain`, `.reciprocal` qui citent un objet en attente d'une valeur (`awaitedRefusalIn`, « Le résultat dépend de a… », code `VALUE_AWAITED`) ; suite récurrente citée par une commande de calcul (`recurrenceRefusalIn`) ; réciproque citée qui n'existe pas ; fonction par morceaux dans une commande d'étude ; liste citée (`listCitedRefusal`, `context-lists.ts`) ; lettre nommée (`pour a`, `en a=1`) ou variable déjà posée (« a vaut déjà 2… ») ; `.diff` d'une suite. `'unreadable'` : une partie cite un objet mais ne se lit pas. Options : `label` (le mot de l'appelant pour la commande, dans un refus), `onReals` (la lecture sur ℝ d'une ligne qui cite une suite explicite, pour les étapes de l'Atelier ; sans elle `.solve`, `.variations`, `.limit` reçoivent l'argument tel que tapé et le lisent sur les rangs — `RANK_COMMANDS`, PR C5). `executeCommand` de `web-repl-engine.ts` l'appelle à chaque commande (le contexte vide quand l'appelant n'en donne pas), sauf si l'appelant l'a déjà fait (`execute(ligne, contexte, { argumentRead: true })`, l'Atelier) ; il met la dérivée au nom de la fonction et ajoute la note à la sortie
- `cli/core/context-calls.ts` — les appels d'une LIGNE DE CALCUL remplacés à partir du contexte de calcul (étape C de `registre-reference`, PR C3 ; ADR 0048) : `withContextCalls(arbre, contexte)` rend l'arbre lu, un refus ou « division par zéro ». Depuis la PR C4 : un objet de `context.refused` cité est refusé (code `INPUT_REFUSED`), et une égalité ou une comparaison à n'importe quelle profondeur (`f(2) > 1 && 2 > 1`) qui cite un objet en attente l'est aussi. Dérivées (`f'(2)`, `f''(x)`, `f'` : `finalDerivative` de la formule du contexte, toujours) ; objets EN ATTENTE d'une valeur (`context.pending` : `f(x) = a x` → `f(2)` = `2a`, `u(n) = a n`, `a = b + 1` → `a + 1` = `b + 2`), chaque appel réduit par `reduced` ; appel d'une fonction prête quand la ligne garde une lettre libre (`f(x+1)` → `(x+1)^2`, non réduit, fonctions par morceaux exclues) ; `f` seule → sa formule ; un terme indicé (`u_3`, u fonction ou suite explicite du contexte, aucun objet `u_3`) est d'abord lu `u(3)` (`indexedTermsAsCalls`). Hors du plafond de calcul (`isTooLongToCompute`), ni le dénominateur n'est réduit pour y chercher un zéro (`1/2^{30000000}` figeait 18 s), ni l'appel remplacé n'est réduit. Sans lettre libre ni objet en attente, rien n'est remplacé (`f(2)` est évalué par le calcul). Refus : égalité ou comparaison qui cite un objet en attente (« Le résultat dépend de a… », code `VALUE_AWAITED`), dérivée d'un nom inconnu, d'une suite, ou qui ne se calcule pas (`NOT_DIFFERENTIABLE`). Appelé par `calculation` (la ligne de calcul tapée, et `calculateRead`) et `executeEquality`, par `inContext` (sans contexte de l'appelant, `NO_CONTEXT` : rien à remplacer) ; un appel remplacé, le résultat porte `contextCalls: true` et `ast` la ligne LUE. Les commandes ne passent pas par là (PR C4). `readTypedLine` lit l'apostrophe typographique (`f’(2)`)
- `cli/core/session-values.ts` — les valeurs du contexte (`a = 2`), lues par `.diff`, `.simplify`, `.expand`, `.factor`, `.taylor`, `.variations`, `.domain`, `.asymptotes`, `.tangent`, `.divide` et `.decompose` du registre comme par l'Atelier (`.diff a*x+1` → 2) ; la variable du calcul reste une lettre ; `.diff` ne pose pas une valeur qui contient la variable (`a = 2x`)
- `cli/core/session-functions.ts` — les fonctions du contexte, lues par le registre sans Atelier devant lui (calculatrice, `pnpm math`) : `withSessionFunctions` déplie les fonctions à la lecture de la ligne (option `expandFunctions` de `parse`, `cli/core/pipeline.ts`) — appel `f(x+1)`, dérivées `f'(x)` et `f''(x)` (`withHigherDerivatives`), nom seul `f` lu `f(x)` dans la lettre de f (une variable), fonction définie à partir d'une autre dépliée jusqu'au bout (`g(x) = f(2x)+f(x)`, écart V155) — pour `.integrate`, `.solve` (systèmes compris), `.limit`, `.variations`, `.domain`, `.taylor`, `.eval`, `.asymptotes`, `.tangent` (leurs `parserOptions`), `.simplify`, `.expand`, `.factor` (`EXPANDING_COMMANDS`) et `.diff` (avant de dériver) ; `f'(x)` et `f''(2)` tapées seules se calculent (`citesSessionDerivative`) (registre-reference, 2026-11-30). La ligne `f(x) = 2x+3` est LUE (`definition-line.ts`) et rangée par la mémoire des objets de l'appelant, qui refuse les noms réservés et dit la fonction qui se cite ; le registre n'a plus de commande `.def` (retirée à la PR C9b)
- `cli/core/threshold-sum.ts`, `cli/core/sequence-walk.ts` — `.threshold` (`.seuil`) et `.sum` (`.somme`) d'une suite de l'appelant (K10b du chantier calculatrice, Q-K10-5 (a) et Q-K10-6 (a), 2026-12-06). `sequenceWalker` parcourt les termes en UNE passe, rang après rang (`u(k)` tapé seul réitère depuis le premier terme : 1 000 appels coûtaient 5 s) : une récurrente en fractions exactes tant qu'elles s'écrivent (`exactRecurrenceTerms`, générateur de `recurrence-exact.ts`, borne de 20 000 chiffres comme `u(12)`), puis en flottants ; une explicite terme par terme d'après sa formule. `readThreshold` lit `CONDITION` (un seul comparateur `<`, `>`, `<=`, `>=`, `⩽`, `⩾`, `≤`, `≥`, `\le`…) ; `prepareCondition` remplace `u(n)` (ou `u_n`) de chaque suite citée par une lettre (un autre rang, `u(n+1)`, est refusé), les fonctions et valeurs de la session par leur formule ; `findThreshold` cherche le premier rang depuis le plus grand des premiers rangs, comparaison en flottants quand les deux membres sont nettement séparés, en fractions près de l'égalité quand termes et membres sont exacts (`u(n) ⩽ 1/8` s'arrête sur 1/8), mille rangs au plus (« Pas atteint avant n = 1000. », ou « Pas atteint avant n = 30 : u(30) est trop grand… » quand un terme manque). Réponse `n = 7` (`answer`, `latex`) et en `note` les termes du rang d'avant et du rang trouvé (`thresholdTermText` du moteur). `readSum` lit `NOM [(n) | _n] de A à B` ; le moteur (`executeSum`) vérifie le nom (`kindOfName`), les bornes valuées et entières, le premier rang, mille termes au plus ; `sequenceSum` additionne en fractions (somme gardée si elle a au plus 1 000 caractères) ou en flottants, et la réponse est celle d'un calcul (`createAutoEvaluationResult`, « ≈ » par `saidApproximate`). `recurrenceRefusalIn` (`context-arguments.ts`) laisse passer les deux commandes. Tests : `atelier/__tests__/seuil-somme-au-registre.test.ts`
- `cli/core/session-sequences.ts` — les suites du contexte, lues par le registre sans Atelier devant lui : la ligne `u(n+1) = 0,5u(n)+3` (ou `u_{n+1} = 0,5u_n+3`, `withCallNotation`), avec son premier terme (`… avec u(0) = 3`, `splitFirstTerm`, `readFirstTermClause`) ou seul ensuite (`u(0) = 3`, `readTermLine`, `isFirstIndex`), est LUE par `definition-line.ts` et rangée par la mémoire de l'appelant, qui donne ses récurrences dans le contexte (`EvalState.recurrences` de `cli/core/eval-state.ts` : corps, premier rang, premier terme ; pas dans `functions`, une récurrence n'est pas une fonction de n) ; termes : `u_5`, `u_{12}` lus `u(5)` sur une ligne de calcul (`rankedTermsAsCalls`), terme d'une récurrence itéré en fractions EXACTES tant que chaque terme est un rationnel d'au plus 1 000 caractères (`cli/core/recurrence-exact.ts`, `exactRecurrenceTerm` ; son générateur `exactRecurrenceTerms` sert aussi `sequence-walk.ts` : `u(60)` de `2u(n)` → `1152921504606846976`, `u(n)/3` → `1/9`, une suite écrite en décimaux rend le décimal exact `5,90625`), sinon en flottant, 15 chiffres, et la réponse est alors dite « ≈ » (`saidApproximate` de `web-repl-engine.ts` ; mêlé à une fraction ou au-delà de 15 chiffres, `isFloatWriting`, le décimal du mode décimal), 1000 termes au plus (`withRecurrenceTerms`, écart V159), refus de l'Atelier (rang non entier d'une fonction de n, rang avant le premier, « limité aux 1000 premiers termes », terme trop grand) ; dans les commandes qui calculent, `u_n` et `u_{n+1}` d'une suite explicite lus `u(n)`, `u(n+1)` (`sequenceTermsAsCalls`, appelé par `withSessionFunctions`) ; `.limit u` sans point d'une suite explicite lue en +∞ (`sequenceLimitAtInfinity`) ; refusés à la porte : ordre 2 (`orderOneRefusal`) en montrant la forme lue (`u(n) = u(n-1)+2` est lue comme une définition et rangée par la mémoire de l'appelant, comme dans l'Atelier), `f_n = 3` quand le nom est pris (`sequenceNameRefusal`) ; dérivée et réciproque d'une récurrence refusées (`u'(3)`) ; lecteurs de texte partagés avec `conduite/line.ts` (registre-reference, 2026-12-01). La note « f est remplacée (elle valait x^2). Pour résoudre : .résoudre x^2 = 0 » est celle du rangement de la mémoire (`object-memory/definition.ts`, écrite par `cli/core/redefinition-note.ts`)
- `cli/commands/simplify.command.ts`, `taylor.command.ts`, `integrate.command.ts` — rendent aussi `answerText`, la réponse seule en texte (`{1/3}x^3 + C`, `≈ 0.7468`), écrite depuis le même arbre que `answer` (`writtenAnswer` pour `.integrate`) ; `output` garde le rappel et les autres écritures (V326, V327, 2026-12-27)
- `cli/commands/divide.command.ts`, `decompose.command.ts`, `integer-argument.ts` et `eval/integer-arithmetic.ts` — la division euclidienne (`.divide 17 par 5` → `answer` `17 = 5 \times 3 + 2`, `note` « quotient 3, reste 2 ») et la décomposition en facteurs premiers (`.decompose 360` → `2^{3} \times 3^{2} \times 5` ; un premier : lui-même et la note « 17 est un nombre premier. » ; 1 : une phrase sans réponse), K6 du chantier calculatrice (2026-12-03). Argument : tout calcul sans lettre libre qui vaut un entier (`readInteger` : valeur approchée d'abord, car l'exacte de `2^(10^9)` gèle ; « hors d'échelle » ou au-delà de 10¹² → « Nombre trop grand »), noms du contexte remplacés de part et d'autre de « par » (`dividedArgument`, `cli/core/context-arguments.ts`) ; BigInt, essais de diviseurs jusqu'à la racine (5 ms au pire sous 10¹²). Refus d'une phrase : forme, diviseur nul, non entier ou négatif, trop grand. Tests : `cli/commands/__tests__/divide-decompose.test.ts`
- `analysis/tangent.ts` et `cli/commands/tangent.command.ts` — la tangente (PR C10b-3 de `registre-reference`, 2026-12-04) : `.tangent f en a` (français `.tangente`, mots-clés `en`, `pour` de `variable-argument.ts` ; `centerText` garde le point tel que tapé, `1/3` reste exact ; pour `.tangent` seul, un point exact sans variable, `\pi/4`, `sqrt(2)`, `e`, `ln(2)`, `f(2)` développé (V207), `center` restant `null` ; refus d'un point avec unité (`45°`), infini, ou sans valeur réelle (`1/0`)) → `answer` `y = -2 x`, réduite en m x + p, exacte ; `points[0]` = le point de contact avec sa pente (`AnswerPoint.slope`) ; dérivée non calculable (`max(x, 0)` en 0) → pentes à gauche et à droite par différences finies ; |u| et ⌊u⌋ hors de leurs points anguleux ou de saut ont une pente exacte par `derivativeAt` (`.tangente abs(x) en -3` → `y = -x`, V208, 2026-12-07 ; au point anguleux, le repli mesuré répond) : égales, `approached` et `y \approx x - 2` ; différentes, refus « Pas de tangente en 2 : la courbe fait un angle (pente -1 à gauche, 1 à droite). » ; pente infinie (`sqrt(x)`, `x^(2/3)` en 0) → `verticalTangent`, `answer` `x = 0`, point sans pente ; refus en `INPUT_REFUSED` (f non définie ou non continue en a, angle) ; sans point, `COMMAND_SYNTAX`. `.integrate f a b` à bornes numériques et sans paramètre : sans primitive connue, la valeur approchée d'`integrateDefinite` (Gauss-Kronrod adaptatif G7-K15, `adaptiveGaussKronrod` de `integration/numeric.ts`, erreur visée 10⁻¹⁰ : une singularité intégrable intérieure, 1/√|x³ − 2| en ∛2, est cernée par les coupes ; le Simpson adaptatif borné en profondeur s'y trompait de 10⁻³ ; l'erreur estimée est rendue avec la valeur, et au-delà de 5·10⁻⁶ (arrondi à 4 décimales faussé : singularité d'ordre 0,7 à 0,85, oscillations trop nombreuses) refus « Je ne sais pas calculer cette intégrale avec assez de précision… » ; `\approx 0.7468`, `--numeric` n'a plus d'effet) ; la valeur rangée dans `integral` (`AnswerCoordinate`, exacte ou approchée à 4 décimales). R2 : le repli « dérivée non calculable » de `.variations` se reconnaît à `DerivativeFailureError` (`variations/types.ts`). La vue Graphe pose ces lignes (`tangentLine`, `integralLine` de `grapheur/registry-questions.ts`, appelées par `tangentQuestion` et `integralUnder` de `grapheur/analysis.ts`). Tests : `cli/web/__tests__/web-repl-tangente-integrale.test.ts`
- `analysis/asymptotes.ts`, `analysis/asymptotes-numeric.ts` et `cli/commands/asymptotes.command.ts` — les asymptotes (PR C10b-4 de `registre-reference`, 2026-12-04) : `.asymptotes f [dans I]` (alias `asymptote`, mots-clés `pour`, `dans`) → `asymptotesOf` : fraction rationnelle → division euclidienne (`rationalQuotient`, horizontale, oblique ou courbe des deux côtés) ; sinon par côté, L = lim f, puis m = lim f(x)/x et p = lim (f(x) − m x) (`safeLimit` / `knownValue` de `cli/core/limit-answer.ts`) ; verticales : `getAllDiscontinuities` et bornes finies du domaine, gardées quand une limite à gauche ou à droite est ±∞ (`divergesOnSide` quand la limite n'est pas calculée) ; famille périodique (tan) écrite `x = \dfrac{\pi}{2} + k\pi` sans intervalle, énumérée avec un intervalle borné jusqu'à 100 (`MAX_LISTED_FAMILY_MEMBERS`) ; sans analyse des discontinuités, balayage numérique avec `dans`, refus sans. Limite que le moteur ne conclut pas (arctan en ±∞, 1/(1 + e^(−x)) en +∞, x e^(1/x) − x) : asymptote APPROCHÉE par le sondage (`asymptotes-numeric.ts`, venu de `grapheur/analysis.ts` : `estimateLimit`, `fitPolynomialBranch`, `fitAsymptoteBranch`, `differsFromPolynomial`, `numericVerticalAsymptotes`…), `approached`, `y \approx 1.5708` ; l'exact, quand il conclut, fait foi. Une courbe qui se confond avec une droite n'a pas d'asymptote (`differsFromPolynomial` : |x − 2|, V195). Réponse : une phrase par asymptote (`output`, `answer` en LaTeX) et le champ rangé `asymptotes` (`AnswerAsymptote` de `cli/web/types.ts` : genre, côté, coefficients, `latex`, `family`), virgule à la porte (`door.ts`) ; lettre libre → `PARAMETER_DEPENDS`. La vue Graphe pose `.asymptotes <f> dans ]xMin ; xMax[` (`grapheur/registry-questions.ts`). Tests : `cli/commands/__tests__/asymptotes.command.test.ts`, `analysis/__tests__/asymptotes-numeric.test.ts`. _Vérifié le 2026-12-04._
- `cli/core/integer-ranks.ts`, `cli/core/sequence-variations.ts`, `cli/core/redefinition-note.ts` — une suite explicite lue sur les rangs entiers, registre et Atelier (écarts V158 et V160, 2026-12-01). `firstRankOf` : premier rang d'une formule de n (0, ou celui qui suit le dernier terme inexistant, lu sur l'ensemble de définition puis confirmé sur 200 termes ; `null` → refus `noFirstRankMessage`) ; `rankSetting` : premier rang, intervalle `dans`, phrase « u est étudiée à partir du rang k : u(k−1) n'existe pas. » (`studiedFromSentence` ; quand c'est la carte de l'Atelier qui fait commencer la suite plus loin que son premier terme, u(k−1) existe et la phrase s'arrête à « u est étudiée à partir du rang k. », pour `.résoudre` comme pour `.variations`), une seule fonction pour `.résoudre` au registre et dans l'Atelier (`commands/solve.command.ts` ; `conduite/line.ts` n'en prend que `sequencesCalledAtRank`) ; `startsAt` : le rang de départ de la carte de l'Atelier, le premier rang est le plus grand des deux ; `valueInWords` : une valeur écartée s'écrit `(5-3√5)/2` dans la note, pas `{5-3sqrt(5)}/2` ; `solveOnRanks` : résolution sur ℝ par `solve`, puis `ranksOf` / `ranksWritten` ramènent l'ensemble aux rangs (`S = {5}`, « aucun rang » avec la raison en `note`, `n ≥ 50`, `1 ≤ n ≤ 3`, `2 ≤ n ≤ 10` quand le premier rang n'est pas 0, « tous les rangs »), `'threshold'` laisse le seuil en ln au moteur (`2^n > 100` → `n > ln(100)/ln(2) ≈ 6,64`), échec du moteur → refus, jamais la réponse sur ℝ ; la décision se prend sur la ligne (`sequencesCalledAtRank` : une suite appelée au rang n, suite constante comprise), les valeurs de la session sont remplacées dans la formule (`explicitSequenceBody` de `session-sequences.ts`). `sequenceVariations` (`.variations u`, `u(n)`, `u_n`, `sequenceNamed`) : différence `u(n+1) − u(n)` en réponse, et en `note` (`CommandResult.note`, `cli/types.ts`) le signe sur les rangs, la conclusion (croissante, décroissante, constante, par morceaux, palier `u(2) = u(3) = -6`, plus petit ou plus grand terme), la limite en +∞ quand le moteur la trouve ; puissance `a^(c·n + k)`, a > 0, mise en facteur ; « ni croissante ni décroissante » prouvé par deux écarts numériques de signes contraires ; ni signe ni écarts contraires → second chemin `functionConclusion` (2026-12-01) : l'étude de fonction `computeVariations` de x ↦ u(x) sur [premier rang ; +∞[, retenue seulement si la fonction y est définie partout (ni trou ni point exclu), si les zéros de la dérivée sont trouvés et si le sens est le même sur tout l'intervalle (une dérivée nulle au premier rang seulement est admise), avec un garde-fou sur 50 termes ; la réponse est alors la fonction (`x \mapsto \sqrt{x}`) et la note dit la méthode (« x ↦ √x est croissante sur [0 ; +∞[, donc u est croissante. » : `sqrt(n)`, `ln(n)`, `3^n/n`, `ln(n) - n`) ; sinon refus (`sqrt(n) - n`, `n + sin(n)`, `2^n/n^100`), jamais l'étude sur ℝ. `recurrence-exact.ts` : un terme exact trop long pour un flottant s'écrit en scientifique à 15 chiffres (`termBeyondFloat`, `scientificNode`, borne `MAX_LARGE_TERM_CHARACTERS` = 20 000 chiffres, itération arrêtée avant le terme qui la dépassera), au-delà « trop grand pour être calculé ». `redefinitionNote` : la note de `f(x) = 0` quand f existe, appelée par le rangement de la mémoire des objets (`object-memory/definition.ts`). Tests : `atelier/__tests__/suites-n-entier.test.ts`
- `cli/core/interval-words.ts`, `cli/core/written-set.ts` — les mots qui suivent une formule (« sur » + ensemble, « pour » + condition : `intervalWord`) et la lecture de l'ensemble écrit (`readWrittenSet` : illisible, vide, réduit à un point) ; descendus de l'Atelier le 2026-11-30 (`atelier/interval-words.ts` réexporte, `readInterval` appelle) pour que `.réciproque` lise `EXPR sur I` au registre
- `pedagogical-solve/` — `generateEquationSteps`, `generateInequalitySteps` ; paliers par tables `STRATEGIES*`
- `pedagogical-arithmetic/`, `pedagogical-differentiation/`, `pedagogical-integration/`, `pedagogical-limits/`, `pedagogical-domain/` — `generatePedagogical…Steps` du domaine
- `pedagogical-evaluate/` — types seuls, aucune logique
- `structure/` — `structureFromLatex`, `buildStructure` : arbre des sous-expressions vu par l'élève (sommes et produits aplatis, signe « − » à la somme, `signs` gardés pour la lecture) et LaTeX marqué `\class{ubs-n<id>}{…}` au rendu identique à `toLatex` ; lecture en français (`readingOf`) et message « 6e ou avant » (`parenthesesAdvice`) ; déplacer une partie dans son groupe, glisser-déposer (`rearrange.ts` : `movableGroupOf`, `movedLatex`, `expressionLatex` pour la formule redessinée pendant le glisser) ; outil « Structure d'une expression » (`/dev/structure`), voir [structure-expression.md](structure-expression.md)
- **Outils** —
- `cli/` — les sous-commandes à un coup de `pnpm math` (`cli/cli.ts` : `parse`, `tree`, `latex`, `custom`, `simplify`, `normal`, `hash`, `equiv`) ; le terminal et le rejeu de lignes vivent hors de mathAST, dans `src/lib/math-terminal/` ([pnpm-math.md](../pnpm-math.md), registre-reference étape B, 2026-12-02 : `cli/repl.ts` et `startRepl` retirés) ; **contexte de calcul** (`cli/core/calculation-context.ts`, ADR 0048 ; registre-reference étape C, PR C1, 2026-12-02) : `execute(ligne, contexte)` et `executeTyped(ligne, contexte)` lisent les valeurs et les fonctions du contexte donné par l'appelant et ne retiennent rien de la ligne (`withContext`) ; son unité d'angle `angleUnit` (K0 du chantier calculatrice, 2026-12-02 : `'deg'` lit en degrés les sin, cos, tan, cot, sec, csc sans unité (`cos(60)` réduit comme `cos(60°)`, en nombre : `cos(arccos(1/2))` se calcule) et rend les réciproques en degrés, un nombre sans `°` — `cos(60)` → 1/2, `arccos(1/2)` → 60 — : `cos(60)` devient `cos(60·π/180)`, `arccos(1/2)` devient `(180/π)·arccos(1/2)`, `cli/core/angle-unit.ts` ; lignes de calcul seulement, pas les commandes ; absente ou `'rad'` : radians) — sans contexte, le contexte vide (`NO_CONTEXT`) : le sac d'avant est retiré depuis la PR C9b (2026-12-05) ; moteur web de Calcul (`cli/web/`, `WebReplEngine`, sans ce que seules `/cas` et `/calc`, retirées, lisaient) ; grandeurs de la console (`cli/quantities.ts`, contrat : [grandeurs.md](../grandeurs.md)) ; arguments à mots-clés des commandes (`cli/core/variable-argument.ts`, `readCommandArguments` → `CommandArguments`) : pour `.eval`, `assignments`, la liste des lettres et valeurs dans l'ordre tapé — `en x=3`, plusieurs lettres séparées par « ; » (`en a=1.5 ; b=2`, E6, 2026-10-14), point décimal seul (langue interne : la virgule de `en a=1,5` est traduite par la porte, voir plus bas) ; refus de la lecture : virgule entre deux valeurs (« Sépare les valeurs avec « ; » … »), lettre donnée deux fois, « ; » final sans valeur (« Il manque la valeur de b : … », « x a déjà sa valeur … ») ; refus de `cli/commands/eval.command.ts` : lettre absente de l'expression, valeur qui n'est pas un nombre, lettre sans valeur (« Il manque la valeur de b : … ; b=3, par exemple. »), valeur interdite citant toutes les valeurs (« Pour $a = 1$ et $b = 0$, ce calcul n'a pas de valeur : … ») ; fonction usuelle sans parenthèses (`sin x`, lu s·i·n·x) : `bareFunctionName` (refus des commandes du CLI, « Écris sin(x) avec des parenthèses. ») et `bareFunctionRefusal` (refus de l'atelier, qui cite le fragment tapé : « « ln 2x » : écris ln(2x) avec des parenthèses. », V59 ; refuse aussi le nom collé, `lnx`, `cost`, `ln2x` : `GLUED_FUNCTION`, que `bareFunctionName` ignore ; et la touche MathLive suivie d'un nombre puis d'un facteur, `\cos2\pi` : `LATEX_FUNCTION_NUMBER`, E1) ; réponse brute de chaque commande : champ `answer` (LaTeX de la réponse seule, `S = …` — `.solve` répond toujours par l'ensemble des solutions, une seule comprise (`S = {3}`), famille périodique dans S (`S = {a + 2kπ ; b + 2kπ, k ∈ ℤ}`), valeur approchée d'une solution en ln laissée au bouton ≈ sauf pour le seuil d'une inéquation au rang `n` d'une suite (`n > … ≈ 10,32`) — en toute autre lettre, l'ensemble (`ln(x) > 2` → `S = ]e² ; +∞[`, K9a du chantier calculatrice, 2026-12-06 ; `SEQUENCE_RANK`), `solve-latex.ts`, 2026-11-03 ; texte du terminal en S aussi, `S = {-2 ; 2}`, `S = {ln(3)}` et `S ≈ {1.0986}` au mode décimal, point décimal (`solutionsSetText`, `approximateSolutionsText`) ; lecture comme l'Atelier, 2026-11-09 : décimal tapé gardé (`x+0.5=2` → `S = {1.5}`, `SolutionWriting`), valeur remarquable calculée (`cos(60°)x=1` → `S = {2}`) et angle quelconque gardé en degrés (`cos(20°)x=1` → `1/cos(20°)`, `anglesAsTyped`), lettre posée remplacée (`a = 2` du contexte), refus `PARAMETER_DEPENDS` quand la résolution divise par un paramètre non posé (`a x = 4`, V57 : `cli/core/parameter-refusal.ts`, `parameterSolveRefusal`, message `dependsOnMessage`) ; `.integrate` écrit sa réponse comme l'Atelier (2026-11-29, `cli/core/integral-parameters.ts`) : valeur à paramètre réduite (`e^(a x) de 0 à 1` → `(e^a − 1)/a`), exposant réduit (`x^{a-1}` → `x^a/a`), un seul registre pour un décimal tapé (`0.5x` → `0.25 x^2 + C`), conditions introduites dans `answer` (`… \quad (a \neq 0)`) et au bout du texte, `\ln\left|x\right| `, et refuse `PARAMETER_DEPENDS` une intégrale bornée qui dépend du paramètre sans le dire (`1/x de 1 à a`, `1/(x-a) de 0 à 1`, `x^a de 0 à 1` : `parameterBoundsRefusal`) ; même refus dans un intervalle quand une solution dépend du paramètre et ne s'y place donc pas (`x^2=a dans [0;1]`, qui répondait `S = ∅` : `parameterIntervalRefusal`, 2026-11-29) ; une virgule entre deux chiffres dans l'ensemble de `dans` est refusée (`dans [-3,3]`, ni décimale ni séparatrice : « ; » sépare les bornes) —, `D = …`, `+ C` d'une primitive ; exacte dans les deux modes ; l'écriture gardée d'un résultat exact trop long, `exactTooLong` ; un quotient de factorielles court calculé, `1000!/999!` → 1000, `shortFactorialValue` de `cli/exact-size.ts`), écriture décimale d'un calcul ou d'une grandeur seule : `decimal` (LaTeX au point, sans `=`/`≈`) et `decimalExact`, et la même valeur à pleine précision, `fullDecimal` / `fullDecimalExact`, sur demande du contexte (`fullPrecision: true`, la calculatrice ; sinon ni champ ni coût) (jusqu'à 15 chiffres significatifs, tous justes : la fraction exacte quand il y en a une, sinon autant de chiffres que la borne d'erreur des flottants en garantit — `evaluateNodeToRationalWithError` d'`eval/evaluate.ts`, qui sonde chaque flottant à son tour et prend π et e à 50 décimales ; mêmes seuils ; `fullPrecisionDigitsOf` de `cli/approximation.ts`, K0 du chantier calculatrice : l'outil choisit combien de chiffres montrer) ; une égalité ou une comparaison tranchée (`2=2`, `2 = 2 = 3`) : `\text{vrai}`/`\text{faux}` (`booleanResult`, décision C du lot 2), une comparaison que le calcul ne tranche pas (`2 \approx 2`, `isBooleanExpression` d'`eval/evaluate.ts`) : refus `RELATION_UNDECIDABLE`, contrat : corpus `tests/fixtures/mathast/registre-corpus.ts` jugé par `cli/__tests__/registre-corpus/` (registre-reference, 2026-11-01) ; lecture de la ligne comme l'Atelier, avant tout parseur (`cli/core/typed-line.ts`, `readTypedLine`, 2026-11-03) : degrés en unité (`cli/core/degrees.ts`, `60°` → `60[°]` ; `20°C` collé se lit `20 °C`, une température, V258), `π` en constante, refus de `pi` en lettres, d'un `°` seul, d'une puissance d'angle — sauf `.stats`, `.linreg`, `.convert`, `.help` ; une commande de calcul reçoit la valeur remarquable d'un angle mesuré dans un sin, cos, tan (`remarkableValuesInTrigonometry`, `cli/core/angle-radians.ts` : `.simplify cos(420°)` → 1/2, `cos(20°)` gardé ; aussi une égalité tapée seule et `.equiv`), pas une commande d'écriture (`.latex`, `.tree`…) ; **langue interne et porte** ([ADR 0046](../../adr/0046-registre-en-langue-interne-une-porte-traduit.md), 2026-11-29) : toutes les commandes lisent et écrivent le point décimal (`.solve 2x = 0.6` → `S = {0.3}`, `answer`, `latex`, `decimal` et texte ; `.solve 2x = 0,6` est refusé comme `.integrate 0,5x`), le « ; » d'une commande reste sa ponctuation (`dans [0 ; 1]`, `en a=1 ; b=2`, `.stats 1.5 ; 2.5`) ; la virgule décimale est traduite par la porte seule, `cli/core/door.ts` : `readTyped` (ligne tapée → langue interne, ou refus de `1,2,3` et `max(1,5)` avec la forme corrigée) et `writeTyped` (réponse → `0,5` en texte, `0{,}5` en LaTeX, messages compris : un refus qui cite `[-3.3]` redit `[-3,3]`), réunies par `WebReplEngine.executeTyped` (`execute` reste en langue interne : c'est lui que juge le corpus et qu'appelle l'Atelier après ses propres substitutions) ; les fonctions de traduction sont écrites une fois, `cli/core/decimal-comma.ts` (sorti de `atelier/`), pour la porte et pour les objets propres à l'Atelier ; `.stats` et `.linreg` aussi : leur texte est celui du bloc de statistiques, phrases françaises et nombres au point (`Moyenne = 7.75`, `y = 1.95x + 0.1`, écriture `'internal'` de `statistics/format.ts`, espace des milliers gardée : `40 000.167`), la porte rend `Moyenne = 7,75` ; `pnpm math` passe, comme l'Atelier, par la conduite de l'Atelier (`runInput` de `src/lib/conduite/line.ts`, appelée par `math-terminal/session.ts`), qui appelle `execute` après ses propres substitutions — doc : `cli/README.md`, `cli/web/README.md`

_Vérifié le 2026-12-08 (puce « `cli/` »)._

- `__tests__/` — tests transverses (garde-fous, panel)

_Vérifié le 2026-12-08 (puces de « `cli/core/series-values.ts` » à « `cli/` — les sous-commandes à un coup » exclue, et puce « `__tests__/` »)._

## Le pipeline

```
LaTeX (MathLive) ── parseLatex ──┐
syntaxe maison ──── parseCustom ─┤
                                 ▼
                          MathNode (immuable)
     ┌───────────────┬───────────┼──────────────────┬───────────────────────┐
     ▼               ▼           ▼                  ▼                       ▼
   tidy          rewrite     areEquivalent      checkForm          differentiate / solve /
 (au propre,   (4 intentions (equivalenceForm   (forme de la       limits / sign / …
 sans dévelop.) + étapes)     + repli numérique) réponse)          + pedagogical-*
     └───────────────┴───────────┴──────────────────┴───────────────────────┘
                                 ▼
                     toLatex / toCustom / prettyPrint
```

**Trois formes, trois rôles** (ne pas les confondre) :

| Fonction          | Rend         | Développe ? | Sert à                                                                                                                                                                                                      |
| ----------------- | ------------ | ----------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `tidy`            | `MathNode`   | jamais      | écrire proprement : `2x+3x−x → 4x`, `(x+1)²` reste, un décimal reste décimal (`0,5+0,25 → 0,75`). Spec : [tidy-spec.md](tidy-spec.md) §A                                                                    |
| `normalize`       | `NormalForm` | toujours    | calcul exact, forme canonique (`denormalize` pour revenir à un arbre)                                                                                                                                       |
| `equivalenceForm` | `NormalForm` | toujours    | **comparer seulement** : y vivent les réductions trigonométriques (ADR 0006) et les règles d'[exposants littéraux](convention-equivalence.md#exposants-littéraux-521) et de racines n-ièmes au dénominateur |

_Vérifié le 2026-12-08._

### Quelle fonction pour quel besoin

Carte dressée par le chantier simplify-carte (2026-10-22 → 2026-10-25, lots 1 à 7,
[ADR 0032](../../adr/0032-la-forme-affichee-se-choisit-par-le-but.md)). On part du **besoin** de
l'appelant, jamais du nom d'une fonction qui « a l'air de convenir ».

- **Comparer** deux expressions (égalité, nullité, dédoublonner, parité) — Appeler : `areEquivalent` (ne lève jamais, repli flottant) ; `equivalenceForms` + `normalFormsEquivalent` quand l'échec doit se voir (égalité `a = b` de la console, coordonnées de vecteurs et de matrices) · Ne pas faire : `normalize` + égalité (rate `sin²+cos²`, `2^{x+1} = 2·2^x`) ; `tidy` + égalité d'écriture (dépend de l'ordre des facteurs)
- **Juger** la réponse d'un élève — Appeler : la chaîne de `validateAnswer` : valeur (`areEquivalent`), puis forme (`checkForm`, règles du registre `superflu/`, [questions.md](../questions.md)) · Ne pas faire : `tidy` comme juge : il range (`3+x` serait une faute), calcule (`400+80`) et ne nomme pas la faute
- **Écrire** une expression avec variable — Appeler : la **forme cible** du contexte (table ci-dessous), puis `tidy` ; `tidy({ order: 'kept' })` / `tidyTerms` quand l'ordre écrit compte · Ne pas faire : `denormalize(normalize())` à l'écran : développe, met au même dénominateur, réécrit les décimaux, simplifie en perdant le domaine
- **Écrire** une valeur exacte (sans variable) — Appeler : `evaluate` puis `exactValueToShow` (§ ci-dessous) · Ne pas faire : une mise au propre locale avec ses propres gardes (il y en avait 7, aux gardes divergentes ; non vérifié le 2026-12-08)
- **Appliquer une consigne**, avec étapes (réduire, développer, factoriser, simplifier) — Appeler : `rewrite` avec son intention (ADR 0007) ; « développer » est rédigé par `writeExpandSteps` / `explainExpansion` · Ne pas faire : montrer `canonicalForm` (pas d'étapes, développe tout)
- **Calculer en interne** (coefficients, degré, discriminant) — Appeler : `canonicalForm` (`denormalize ∘ normalize`), `exactRational`, `polynomialCoefficients` (`normal/canonical-form.ts` ; le nom est juste : une forme normale ; David, 2026-10-22) · Ne pas faire : montrer sa sortie à l'élève quand l'expression a une variable
- **Une valeur approchée** — Appeler : `computeNumericValue` (fini ou `null`), `computeNumericValueOrInfinity` (±∞ permis : bornes, images de la réciproque), `compile` dans les boucles (tracé, échantillonnage) ; invariant 11 · Ne pas faire : un `try/catch` + `isFinite` local ; une décision « vaut 0 » sur un flottant (le juge et `isZeroTerm` restent sur les rationnels)

**La forme cible se choisit par le but, déclaré par l'appelant** ; le moteur ne le devine jamais.
La même dérivée est réduite pour répondre à « calculer f′(x) » et factorisée pour lire son signe.
`cleanest` ne sert que là où il n'y a pas de but (`.simplifier`).

| Contexte                                                                                         | Forme cible                                                                   | Où                                                                                                                                          |
| ------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------- |
| Valeur exacte : Atelier, `.eval`, `{{eval}}`, limite, solutions, tableau de variations, grapheur | la plus calculée, décimal gardé (S1)                                          | `exactValueToShow`                                                                                                                          |
| Expression littérale tapée dans l'Atelier ou au registre                                         | `tidy`, ordre de l'élève, ni identité ni développement (D3)                   | `resultToShow` (`atelier/render.ts`), `tidiedExpression` (`cli/web`)                                                                        |
| Dérivée, étapes                                                                                  | la règle telle quelle, puis « On simplifie »                                  | `withTidyStep`                                                                                                                              |
| Dérivée, réponse finale                                                                          | réduite, exponentielle commune en facteur, rien d'autre de factorisé (D1)     | `finalDerivative` (`final-form.ts`)                                                                                                         |
| f′ dans l'étude des variations                                                                   | factorisée pour lire le signe, numérateur d'un quotient seul (D2)             | `displayedDerivatives` (`variations/display.ts`)                                                                                            |
| Primitive                                                                                        | ordre de la règle, exponentielle commune en facteur, un seul registre décimal | `tidyTerms`, `developAndFactor`, `withUniformCoefficients`                                                                                  |
| Dérivée ou primitive dont l'énoncé demande une forme                                             | la forme demandée (D4)                                                        | `finalForm` du modèle, `requested-form.ts`                                                                                                  |
| Étapes d'une limite                                                                              | décimaux gardés, développé et factorisé montrés                               | lot 5f-3, § Le moteur de réécriture                                                                                                         |
| Étapes du solveur                                                                                | écrites comme la réponse                                                      | `stepsAsShown`                                                                                                                              |
| `.développer`, `.factoriser`, corrections « réduire / développer / factoriser »                  | l'intention de la consigne                                                    | `rewrite`, `tidyEachFactor` pour `factored`                                                                                                 |
| `.simplifier` (calcul libre)                                                                     | la plus propre (`cleanest`), domaine gardé (S3)                               | `simplifyWithCondition` (`pedagogical-simplify/under-condition.ts`, sur `simplifiedKeepingDomain`) : la réponse du registre et de l'Atelier |
| `.simplifier … avec x ≠ 0` / `dans ]0;+∞[` (aussi une expression seule)                          | la simplification sous condition, si l'hypothèse la garantit                  | `hypothesisVerdict` (`hypotheses/`), `simplifyWithCondition`                                                                                |
| `.dériver` (avec ou sans `avec` / `dans`)                                                        | la forme finale de f′, suivie de la restriction de f qu'elle n'écrit plus     | `finalDerivative`, `erasedRestriction` (`under-condition.ts`), `conditionsLeft` (`hypotheses/`)                                             |

**`simplify()` est retiré** (module `simplify/`, 2026-12-13, chantier fusion-moteurs) : la
forme montrée sans but est `cleanest` (`rewrite`), la réponse de `.simplifier`
`simplifyWithCondition` ; sa fonction de coût vit dans `common/cost.ts`
(§ Deux moteurs de simplification, et leur fusion).

**`areEquivalent(a, b, options?)`** : `equivalenceForms` puis `normalFormsEquivalent` ;
repli numérique (`evaluate` en mode décimal) si la normalisation échoue. Sens exact
(domaines, intervalles, équations, vecteurs…) : [convention-equivalence.md](convention-equivalence.md).
`pedagogical-simplify` n'est pas sur ce chemin.

**`checkForm(réponse, attendu, contraintes, options?)`** (`cosmetic-transforms.ts`) :

1. chaîne : `removeZeros` (contrainte `zeros` ; avec l'option `meaningfulTrailingZeros` de
   `cosmeticViolations`, posée par le juge quand les zéros finaux tapés sont utiles — arrondi,
   centimes, `questions/meaningful-zeros.ts` —, seuls les zéros de tête sont jugés :
   `removeLeadingZeros`), `checkSpacesViolation` (`spaces` : espace
   exigée dès 5 chiffres, dès 4 avec l'option `spacesFromFourDigits` ; une espace mal placée,
   `10 24`, est toujours une faute — `digit-grouping.ts`), `removeSpaces`, `normalizeDecimalComma` ;
2. `parseLatexSafe` ;
3. arbre, dans cet ordre (`buildASTPipeline`) : unifications de notation sans contrainte
   (segments ; puissance d'une fonction, `\sin^3(x)` = `(\sin x)^3`,
   [convention](convention-equivalence.md#puissance-dune-fonction--trois-écritures-une-réponse) ; `e` : forme unique `euler()`, `\exp(u)` lu `e^{u}` ; `∞`, angles en π, complexes, fractions de monômes — `√` d'un nombre y compte comme une lettre, `(−3√2)/2` = `−3√2/2` —, `|x|` sous hypothèse) →
   les règles de superflu, dans l'ordre de leur registre (`superflu/rules.ts`, transformations
   dans `superflu/transforms.ts`) : `reduceRadicalsAST` (`reducedRadicals`, extraction des
   carrés par `extractPerfectPower`, comme `tidy`) → `reduceFractionsAST` (`reducedFractions` ;
   une fraction irréductible à numérateur positif n'est pas récrite, `(3 × √2)/2` n'y est pas
   signalée, outil n° 95) →
   `simplifyNullProductsAST` (`factorZero`) → `removeNullTermsAST` (`nullTerms`) →
   `stripUnnecessaryBrackets` (`brackets`) → `removeSignsAST` (`signs`) →
   `removeFactorsOneAST` (`factorOne`) → `numberFirstAST` (`numberFirst` : × devant un nombre,
   `x × 2` → `2x`, « écris le nombre devant » ; sans réglage propre, il prend celui de
   `products`, `withInheritedSuperfluSettings`) → `removeMultOperatorAST` (`products` ; le ×
   devant une fraction reste, `3 × 1/2` n'est pas « 3 ½ », outil n° 95) →
   notations log/exponentielle → `sortTermsAndFactorsAST` → `unifyAbsoluteOppositeAST` (somme
   entre barres premier terme positif : `|3 − x|` = `|x − 3|`, outil n° 79,
   [convention](convention-equivalence.md#valeur-absolue-de-deux-opposés--u--u-outil-n-79-2026-11-28)) ;
4. comparaison des `toLatex` (le signe `*` et `×` sont confondus ; une comparaison lue de droite
   à gauche, `3 ⩾ x > −2` pour `−2 < x ⩽ 3`, est aussi comparée retournée :
   `comparison-backwards.ts`, outil n° 81) ; cas du pourcentage.

Chaque étape qui modifie la réponse lève sa contrainte (`strict`, `warn` ou `off`, défaut
`warn`). L'ordre est testé par `__tests__/cosmetic-transforms.test.ts` et
`superflu/__tests__/registre.test.ts` : ne pas le changer sans relancer ces fichiers.

`tidy` n'appelle pas ces règles : il réécrit l'expression entière. L'accord entre écrire et
juger est gardé par `tidy/__tests__/tidy-passe-le-juge.test.ts` : pour chaque règle du
registre, au moins un cas fautif, que le juge nomme et dont la sortie de `tidy` passe le juge.

_Vérifié le 2026-12-08._

### Deux moteurs de simplification, et leur fusion (ADR 0007)

Il y avait **deux moteurs** qui ne partageaient pas leurs règles ; depuis le 2026-12-13
(chantier fusion-moteurs, PR 5), il n'en reste qu'un, `rewrite` :

- `simplify` (retiré) — `tidy` + quelques jeux de règles + `normalize` sous barrière de coût.
  Il avait **le juge** (la fonction de coût, gardée dans `common/cost.ts`).
- `rewrite` (`pedagogical-simplify/pipeline.ts`) — une boucle de
  règles de motifs choisies par intention (`selectRulesForIntent`, phase A), puis, selon
  l'intention, `tidy` raconté (`reduced`, `cleanest` : `runReduce`, voir plus bas) ou, pour
  `factored`, la mise en facteur du contenu, puis les **stratégies qui racontent** de l'ADR 0024 (voir
  [§ Les stratégies](#les-stratégies-de-factoriser-lot-2)) et `tidyEachFactor` ; `expanded`
  sort avant la phase A (`expand`). Aucune intention ne passe plus par `normalize`. Le contenu est numérique,
  monôme **ou non polynomial** depuis le 2026-10-11 (`xe^x - e^x` → `(x-1)e^x`,
  `(x+1)^2-(x+1)` → `x(x+1)` ; le facteur non polynomial s'écrit après la parenthèse). Il a
  **le vocabulaire** (les étapes nommées).

L'ADR 0007 (acceptée le 2026-09-21) décide **un seul moteur, quatre politiques sur
« faut-il développer ? »** : `réduire` jamais (= `tidy`), `développer` toujours, `auto`
seulement si moins cher, `factoriser` jamais et factoriser. Entrée : `rewrite(node, { toward, schoolLevel, … })`
(`pedagogical-simplify/pipeline.ts`, renommée le 2026-12-13, chantier fusion-moteurs) ; `toward` :
`reduced` (réduire), `expanded` (développer), `factored` (factoriser), `cleanest` (auto).

**État au 2026-10-23 : `reduced` et `cleanest` faits** (chantier simplify-carte § 33). Ni l'un
ni l'autre ne passe plus par `normalize` (`reduce-steps.ts`) : `reduced` = règles puis `tidy`
raconté (`2(x+3)`, `(x+1)²` restent) ; `cleanest` = `reduced`, puis les fractions de polynômes
simplifiées en montrant la factorisation et la condition (`(x²−1)/(x+1) = (x−1)(x+1)/(x+1) =
x−1`, pour `x ≠ −1`), puis le développement **s'il est plus court** (règle de l'ancien `simplify`),
rédigé comme `.développer` ; jamais de factorisation dans le résultat. Mesuré le 2026-12-08 sur
les 49 lignes du panel pinné : `cleanest` rend ce que rend `simplify`, sauf 4 lignes où `cleanest` réduit
davantage (`√(x²)`, `(eˣ)³`, `xᵃxᵇ`, `e^{2x}/eˣ`) ; la colonne `simplify` du panel est partie avec lui.

**État au 2026-10-25 : `expanded` fait** (chantier normalize-usages, § 23 de simplify-carte).
Son résultat est `expand` (`pedagogical-simplify/expand.ts`), plus `normalize` : distribuer un
facteur et le signe −, multiplier les parenthèses, puissance entière d'une somme ; une division
par un nombre se distribue (`(x+1)/2 → ½x + ½`, étape « On distribue ½ ») ; un quotient à
dénominateur littéral garde sa barre, son numérateur développé (`1/(x+1) + 1` et `(x²−1)/(x+1)` :
rien à développer) ; l'argument d'une fonction et un exposant se développent sur place. Chaque
terme calculé et la somme réduite par `tidy` (décimaux gardés), coefficient devant (`½x²`),
puissances de e regroupées (`eˣ·e^{−x} = 1`, `(eˣ)³ = e^{3x}`). Aucune identité qui perd le
domaine : `e^{ln x}` reste, `(√u)² → u` seulement si un `√u` reste écrit dans le résultat
(`√x(√x+1) → x + √x`). Pas de phase A : une seule étape `expand` dit qu'il s'est passé quelque
chose. `expandedForm` (même module) calcule les termes des étapes (`expand-steps.ts`).
**Valeurs remarquables (2026-10-27, chantier valeurs-remarquables, S4 de l'ADR 0032).**
`reduced` et `cleanest` calculent sin, cos, tan aux multiples de π/6, π/4, π/3 (et 0), avec une étape
nommée : « On utilise une valeur remarquable : cos(π/3) = 1/2 », au pluriel quand plusieurs
valeurs tombent dans le même passage (`withValuesTogether`, `pipeline.ts`). Règles
`trigRemarkableStepRules` (`pattern/rule-sets/trig.ts`) : la période d'abord (`cos(7π/3)` →
« cos est 2π-périodique »), puis la valeur ; la parité (`sin(−π/6)`) passe par
`trigNegativeAngleRules`. Les trois familles forment `TRIG_REDUCTION_RULES` (`intent-rules.ts`),
actives avec `enableTrig` (lycée par défaut). Un angle en degrés est lu tel quel (`cos(60°)`,
`cos(−60°)`, `cos(420°)` → 60°) ; hors table (`cos(π/5)`, `cos(20°)`) ou non défini (`tan(π/2)`),
il reste écrit. `tidy` ne calcule aucune valeur (une ligne tapée seule garde `cos(π/3)`).
`.solve` écrit en degrés, période comprise, une famille périodique venue d'un angle tapé en degrés
(`cos(x) = cos(20°)` → `−20° + k·360° ; 20° + k·360°` ; `familyInDegrees`, `cli/core/angle-radians.ts`,
`degreeMembers`, `cli/commands/solve-latex.ts` ; détail dans [atelier.md](../atelier.md)) ; le
`.integrate`, `.diff` et `.taylor` lisent les degrés comme `.solve` (2026-11-29) : valeur
remarquable calculée, angle quelconque calculé en radians puis réécrit comme tapé
(`anglesAsTyped`, qui compare aussi l'angle sous sa forme exacte réduite et laisse en radians un
angle qui mesure la variable, `cos(x°)` → `cos(πx/180)`), borne d'intégrale en degrés lue en
radians (`de 0 à 90°`), refusée si la variable est déjà comptée en degrés (`sin(x°) de 0 à 90°`,
`degreesCountedTwice`) ; une lettre posée (`a = 2`, du contexte) est remplacée dans l'intégrande et les
bornes avant le calcul, comme pour `.solve`. Le
solveur trigonométrique rend l'angle lui-même pour ± sin, cos, tan d'un angle connu
(`cos(x) = cos(π/5)` → `±π/5 + 2kπ`, `inverseOfKnownAngle`, `solve/solvers/transcendental.ts`), et
`dans [0;360]` se lit en degrés quand la réponse est en degrés ; sans mesure simple en degrés,
les solutions sont approchées au dixième de degré (`S ≈ {20,3° ; 159,7°}`, V136 ; non vérifié le 2026-12-08).
`expanded` n'a pas de phase A : `explainExpansion` calcule d'abord les valeurs
(`generateRemarkableValueSteps`, `pipeline.ts`, qui ne garde rien si aucune valeur n'est
atteinte), puis développe — `(x + cos(π/3))²` → étape de valeur, puis `x² + x + 1/4` ; l'atelier
fait de même avant `.résoudre` (`atelier/solve-steps.ts`). Le rendu d'une étape sur une équation
n'enchaîne pas par « = » (`renderer.ts`).

**État au 2026-12-13 : `simplify()` est retiré** (chantier fusion-moteurs, § 3.13 à 3.18 de
`docs/archive/wip/fusion-moteurs-progress.md` ; PR 4 #4013, puis PR 5 #4032 qui supprime le
module `simplify/`, PR 6 #4036 qui retire `rewriteToFixpoint` et `cheapest`). Sa fonction de coût est dans
`common/cost.ts` (`computeCost`, toujours exporté par `index.ts` ; `cheapest` et le moteur `rewriteToFixpoint`, restés sans appelant, retirés en PR 6), que lisent le
moteur pédagogique et `exact-value.ts`. Ses tests sont repris sur le bon outil : la forme montrée
(`rewrite` en `cleanest`, `pedagogical-simplify/__tests__/auto-*.test.ts`), la réponse de
`.simplifier` (`simplifyWithCondition`), la forme canonique (`canonicalForm`) ou le jeu de
règles `abs` sous hypothèses (`pattern/__tests__/abs-sign.test.ts`). Écarts relevés en les
reprenant : `cleanest` garde `x^{1/2}`, `(4x+1)^{1/2}` et `(∛x)³` écrits, ne fait pas
`sin(π − x)`, `sin(π/2 − x)`, `sin(x + π/2)` (identités de `normalize`), ni `cosh² − sinh²` sans
`enableHyperbolic`. Ses trois derniers usages avaient été remplacés :

- **Les étapes d'un calcul de nombres** (`number-calculation.ts`) : chaque famille vérifiait que
  sa dernière image s'écrivait comme `simplify()`. Elle dit maintenant elle-même quand elle
  calcule : `n!` jusqu'à 15! (`MAX_COMPUTED_FACTORIAL`, `16!` et `20!` restent écrits) ; la
  racine chassée d'un dénominateur seulement si la réponse a + b√r (le nombre d'abord, les racines
  par radicande croissant, un terme positif en tête) coûte moins que l'écriture tapée
  (`computeCost`) : `1/(√2−1)` → `1 + √2`, `1/(2−√2)` → `1 + √2/2`, mais `1/(√3−1)`,
  `4/(2+√2)`, `3/(1+2√5)` restent ; un quotient de complexes et une valeur remarquable
  d'arcsin/arccos/arctan, toujours. Chaque image reste vérifiée égale à l'entrée (`areEquivalent`).
- **Un calcul de nombres sans étape** (`without-steps.ts`) : la valeur exacte (`evaluate` exact,
  `exactValueToShow`), montrée si elle évalue quelque chose ou si elle raccourcit un nombre déjà
  exact (coût) sans le mettre au même dénominateur : `e²/2 − 1/2` et `1 − 1/e` restent (famille
  C) ; `(1+√2)²` reste ; une factorielle au-delà de 15! reste écrite ; une puissance de i se
  calcule toujours (`i³` → `−i`, `i^{2023}` → `−i`, n mod 4, même à coût égal).
- **Le bouton « Simplifier pour … » sans étape** (`simplifyWithCondition`, `under-condition.ts`,
  et `conduite/line.ts`) et le mode `withoutSteps: 'computed'` (`sequence-variations.ts`) :
  `reducedUnderCondition` (`reduced.ts`). Les boutons que seul `simplify()` savait faire sortent
  maintenant du moteur pédagogique, **avec leurs étapes** (`cleanest`) :
  - facteur à coefficients irrationnels (`reduce-steps.ts`, `readFactoredProduct` lit `x − √2`
    par son écriture) : `(x²−2)/(x−√2)` → on factorise, puis « On simplifie par le facteur
    commun, pour x ≠ √2 » → `x + √2` ;
  - facteur opposé ou proportionnel (`withProportionalFactorsTurned` ; coefficients
    irrationnels : rapport mesuré en trois points, puis calculé exactement) : `(x²−1)/(1−x)` →
    `(x−1)(x+1)/(−(x−1))` (« on écrit 1 − x = −(x − 1) ») → `−(x+1)` → `−x − 1`, pour x ≠ 1 ;
    `(x²−2)/(√2−x)` → `−x − √2` ; `(4x²−2)/(2x−√2)` (« on écrit 2x − √2 = 2(x − √2/2) ») →
    `2x + √2`, pour x ≠ √2/2. La condition s'écrit en texte, comme celle du bouton ;
  - racine au dénominateur (`sqrt-denominator.ts`) : `x/√x` → « On écrit x = (√x)² » → « On
    simplifie par √x, pour x > 0 » → `√x` ; `x²/√x` → `x√x`. Une racine qui ne s'annule jamais
    ne dit pas de condition, et la ligne la simplifie (`(x²+1)/√(x²+1)` → `√(x²+1)`). L'étape `sqrt-write-as-square`
    part avec la simplification sur la ligne, comme `fraction-factorise` (`PREPARATION_RULES`,
    `keep-domain.ts`) ;
  - `exp(n·ln x)` écrit avec la fonction `exp` (`exp-n-ln-inverse`, `rule-sets/log-exp.ts`) :
    `exp(2 ln x)` → `x²`, pour x > 0 ; `exp(10000000 ln 2)` s'arrête à `2^{10000000}` (V86 : le
    repli écrivait l'entier).

Garde : `atelier/__tests__/simplifier-sans-moteur-de-calcul.test.ts` (53 cas « simplifier sous
condition » et 65 calculs de nombres, réponse et bouton relevés avant le retrait).

Le tableau des écarts, pinné par un test : [panel-simplifications.md](panel-simplifications.md).
Spec de `cleanest` (colonne « attendu ») : [tidy-spec.md](tidy-spec.md) §C.

_Vérifié le 2026-12-13._

### La valeur exacte à afficher (`eval/exact-value.ts`, lot 5c)

`evaluate` rend une forme de **calcul** (`⅓ π`, `½ √2`) ; `exactValueToShow(valeur, { source?, decimal? })`
en fait la forme de **lecture**, la même pour tous les affichages d'une valeur calculée : ligne de
l'Atelier (`resultToShow`, `render.ts`), `.eval`, `{{eval}}` (`formatExact`), valeurs du tableau de
variations (`exactImageToShow`, `abscissaToShow`), ordonnées exactes du grapheur (demandées au
registre, `.variations`, `grapheur/registry-questions.ts`),
limites (`writeLimitValue`) et solutions (`solve-latex.ts`, `solve.command.ts`, ligne `S = …` de
l'Atelier). `evaluate` reste inchangé pour les calculs internes.

- **Registre décimal** (S1) : avec une `source` décimale, la règle de `tidy` sur la source
  (`0,1+0,2 → 0,3`, `1/4+0,5 → 3/4`, `1,5/3 → 1/2`) ; ce que `tidy` ne calcule pas
  (`max(2,5 ; 1)`) ou `decimal: true` sans source (équation à décimaux) : décimal si l'écriture est
  finie. Un irrationnel n'a pas d'écriture décimale finie (`0,5√2 → √2/2`, Q22), y compris dans
  `{{eval}}` : une coordonnée de figure s'écrit `{{eval:x;d}}`, le langage des figures ne lisant pas
  le LaTeX.
- **Notation scientifique tapée** (`a × 10ⁿ`, 1 ≤ |a| < 10, n ≠ 0) gardée avec `keepScientific` — la saisie
  de l'Atelier seulement : dans `{{eval}}` la forme dépendrait du tirage — écrite avec ×, sans zéro final à
  la mantisse (Q24). Un nombre seul (valeur approchée du mode décimal) est rendu tel quel.
- **Choix de l'écriture** : un rationnel s'écrit depuis la valeur seule ; sinon, entre la valeur, la
  forme normale de la source et la source (chacune passée par `tidy`, `exp(u)` réécrit `e^{u}`, puis
  regroupée sur un dénominateur commun), la plus calculée — le moins d'appels de fonction sans variable
  hors radicaux (`cos(π/6)` calculé), puis le moins de puissances entières d'une somme (`(1+√2)^{100}`
  développée), puis le moins de radicaux au dénominateur (`1/(√3 − 1) → (1 + √3)/2`) —, puis la moins
  chère (`computeCost`, la plus tardive gagne à 20 % près).
- **Logarithmes** (décision de David, 2026-10-24, « B ») : le logarithme d'une puissance d'un seul
  entier s'écrit `n ln p` (`ln 8 → 3 ln 2`, `ln 1000 → 3 ln 10`, `ln(1/8) → −3 ln 2`, `ln 4 + ln 2 → 3 ln 2`) ;
  sinon il reste tel quel (`ln 6`, `ln 2 + ln 3`), aucune décomposition en facteurs premiers — avec
  une `source` : sans elle, la valeur d'`evaluate` est la seule candidate (`ln 6 → ln 2 + ln 3`,
  `ln 1000 → 3 ln 2 + 3 ln 5`, mesuré le 2026-12-08). Un décimal tapé reste (L170, choix A de David,
  2026-12-26) : `ln(0,1)`, `ln(1,5)`, alors que `ln(1/10) → −ln 10` ; de même pour `log` (`log(0,02)`,
  V418 ; `log(0,01) → −2`). La règle Q22 ne vaut que hors d'un logarithme (`hasDecimalOutsideLogarithm`) :
  à côté, un décimal s'écrit en fraction, `ln(0,1) + 0,5 → 1/2 + ln(0,1)`, et tout le reste se calcule (`withDecimalLogarithmsKept`,
  V417, David, 2026-12-27). Un quotient de deux logarithmes — la borne d'un seuil — garde
  l'écriture de l'énoncé (« b » : `n > ln 1000 / ln 2`).
- **Dénominateur commun** (Q23) : une somme dont tous les termes sont des fractions de même
  dénominateur s'écrit en une seule (`1/2 + √5/2 → (1 + √5)/2`).

Tests : `eval/__tests__/exact-value.test.ts`, et un test par appelant (Atelier `valeur-exacte`,
`resoudre-valeur-exacte`, `variations/valeur-exacte-affichee`, grapheur `analysis-inputs`, limites
`valeur-ecrite`, `evaluate-with-modifiers`).

_Vérifié le 2026-12-08._

### La valeur approchée garantie (`eval/enclosure/`, PR 2 de `ecarts-mathast-refus-valeurs`)

Décision de David (2026-12-06, « être sûr des calculs est une des priorités ») : une valeur
approchée est **juste au dernier chiffre affiché** ; « = » seulement pour une valeur prouvée
exacte ; ce qui ne se tranche pas est refusé, jamais deviné (V170 à V173 : `ln(1 + 10⁻¹²)`
valait 1,0001 × 10⁻¹², `tan(1,5707963)` 37320539,6344, `floor(e^40)` …168, `floor(1 − π·10⁻²⁰)` 1).

- **L'encadrement** (`eval/enclosure/`) : deux nombres binaires (`binary.ts`) qui contiennent
  toujours la vraie valeur, chaque opération arrondie vers l'extérieur (`arithmetic.ts`). π (Machin)
  et ln 2 en virgule fixe (`constants.ts`) ; exp, ln, racines, trigonométrie et réciproques,
  fonctions hyperboliques (`functions.ts`) par des séries en grands entiers, chaque pas d'erreur
  borné, l'argument ramené près de 0 (sin et cos : moins le multiple de π/2 le plus proche, avec un
  π aussi long que la partie entière de l'argument l'exige — `cos(10^30)` juste). Une sous-expression
  que l'encadrement ne connaît pas (`binom`, `gcd`…) y entre par sa valeur exacte, si elle en a une.
- **Le pilote** (`guaranteed.ts`) : 256 bits, puis 512, … jusqu'à 4 096 bits ou 250 ms, tant que
  l'appelant ne tranche pas (`decide`). Rend `decided`, `unsupported` (variable, fonction inconnue,
  hors du domaine : l'appelant garde son chemin d'avant) ou `undecided` (`reason` : `value` ou
  `integer`).
- **Exact ou pas** : `evaluateNodeToRationalExactly` (`eval/evaluate.ts`) rend la fraction exacte,
  ou `null` dès qu'un flottant est entré (π, e, résultat d'une fonction transcendante, puissance non
  entière qui ne tombe pas juste). ⚠️ Jamais l'exactitude lue sur la fraction d'un flottant :
  `floatToRational` la simplifie (`e^{10^{-10}}` → 10000000001/10000000000, d'où un faux « = »).
- **L'affichage ≈** (`cli/approximation.ts`, `guaranteedApproximationOf`, derrière
  `approximateDigitsOf`) : exact → les règles de toujours ; sinon les deux bornes de l'encadrement
  arrondies à 4 décimales (ou 5 chiffres en notation scientifique) doivent s'écrire pareil. Au
  plafond : un encadrement resté autour de 0 sous 2⁻¹⁰⁰⁰ s'écrit « ≈ 0 » (une valeur nulle que le
  calcul exact n'a pas reconnue, `cos(π/5) − (1+√5)/4`) ; sinon refus — « Valeur trop proche d'un
  entier pour en donner la partie entière sûrement. » ou « Valeur impossible à calculer sûrement. »
  (`approximationRefusalOf`, rendu par `executeTyped`). Une expression que l'encadrement ne connaît
  pas garde son flottant, vérifié par la borne d'erreur (`evaluateNodeToRationalWithError`), sinon
  refus. La pleine précision (`fullPrecisionDigitsOf`, 15 chiffres) lit le même encadrement.
- **Les parties entières** (`floor`, `ceil`, `round`) se tranchent sur le rationnel exact ou sur
  l'encadrement (`sureIntegerPart`, `eval/evaluate.ts`, appelée par `normalize` et
  `evaluateRoundingFunctions`) ; à cheval sur un entier, la fonction reste écrite et la valeur
  approchée la refuse.

Tests : `eval/enclosure/__tests__/garanti.test.ts` (références de `bc -l`, un calcul indépendant),
`cli/web/__tests__/valeur-garantie.test.ts` (les cinq points de la phase 0 bis).

_Vérifié le 2026-12-08._

## factor/ — le moteur commun de factorisation

L'[ADR 0024](../../adr/0024-moteur-commun-de-factorisation.md) (2026-10-11) remplace la dizaine de
lieux qui factorisent chacun à sa façon par un module en deux couches : un **noyau exact sur ℚ**,
sans étapes, et des **stratégies qui racontent** (facteur commun, identités, racines du trinôme,
racine évidente) branchées sur l'intention `factored`. Livraison par lots : noyau → stratégies →
migration des appelants internes (`limits`, `integration`, `domain`, `normalize`) et suppression
du code mort → écriture des primitives (V18).

**État au 2026-10-12 : chantier clos.** Lot 1, le noyau (#1127) ; lot 2, les stratégies branchées
sur l'intention `factored`, donc sur l'atelier (#1134) ; lot 3a, limites et intégration (#1136,
[§ Les appelants](#les-appelants-migrés-lot-3a)) ; lot 3b, le ménage (#1141,
[§ Le ménage](#le-ménage-lot-3b)) ; lot 4, l'exponentielle commune d'une primitive mise en facteur
(#1143, voir « Dérivées et primitives finissent par « On simplifie » » plus bas). `normalize` et
`solve` factorisent encore comme avant (ADR 0006 : `normalize` est sur le chemin du décideur) :
leurs doublons sont rattachés à K3. Journal :
[moteur-factorisation-progress.md](../../archive/wip/mathAST/moteur-factorisation-progress.md).

Suites (K21, 2026-10-12) : `solve` ne rend plus la racine 0 en double (`4x³ − 2x² = 0` →
`{0 ; 1/2}`, « On factorise par x^2 », `solvers/polynomial.ts`), et résout en repli une
**différence de deux carrés** NON polynomiale (un polynôme garde ses étapes : `(x − 1)² − x² = 0` reste du premier degré), de même coefficient (`sin²x − cos²x = 0`, `2sin²x = 2cos²x` →
`(a + b)(a − b) = 0`, puis produit nul : π/4 + kπ/2), règle `difference-of-squares` de
`solve.ts`, motifs `P.*` construits à l'appel (cycle d'imports). Tests :
`solve/__tests__/{racine-nulle-sans-doublon,difference-de-carres}.test.ts`.

Écart V37 (2026-10-12) : `solve` résout en repli **P/c = 0, c constante sans lettre et non nulle**
(π, e, π + 1, √2/π) comme P = 0 (`tryConstantDenominator`, `solve.ts`). `solveInequality` ramène
`x < 2/π` à `(πx − 2)/π < 0` ; ni la décomposition rationnelle (dénominateurs en x seulement) ni
le solveur affine (division par 5 oui, par π non) ne le lisaient : zéros non résolus, signe
inconnu, ensemble ∅ (statut `partial`). Tests :
`solve/inequality/__tests__/denominateur-constant.test.ts` (bornes et échantillonnage de points).

Écart V38 (2026-10-12) : **une fonction dont l'argument ne contient pas l'inconnue est une
constante pour le classement**. `containsTranscendental` et `getTranscendentalType`
(`analysis/expression-classify.ts`) prennent une inconnue facultative : avec elle, `\ln 3`,
`\cos(1)`, `\log_{10}2` ne comptent plus, et `getPolynomialDegree` lit une puissance sans
l'inconnue (`2^π`) comme une constante (degré 0). `classifyEquation` et le solveur transcendant
passent l'inconnue ; sans elle, le comportement public est inchangé. Avant, `x = \ln 3`,
`x\ln 2 = 1`, `x^2 = \ln 5`, `\frac{1}{x} = \ln 2` répondaient « transcendante non supporte » et
`x < \frac{1}{\ln 2}` rendait ∅. Tests : `solve/__tests__/fonction-de-constante.test.ts`
(forme exacte, vérification numérique, échantillonnage des inéquations, témoins `\ln x = 2`,
`\cos x = \frac12`, `e^x = 3`).

Écart V41 (2026-10-12) : **un coefficient littéral devant ln, exp, sin, cos n'est plus remplacé
par 1**. `extractTranscendentalEquation` (`solve/solvers/transcendental.ts`) évaluait le
coefficient et, faute d'y arriver, le prenait pour 1 : `a\ln x = 1` rendait e, `k e^x = 2`
rendait ln 2, `a\cos x = 1` rendait 0. Désormais c = −b/a reste symbolique et `constantNumeric`
vaut `null` quand le coefficient porte une lettre. Convention suivie, celle de `ax = 1` → 1/a :
**la valeur porte le paramètre, sans condition sur lui** (aucun solveur n'écrit de condition ; le
champ `Solution.condition` n'est jamais rempli). ln et log en tirent une valeur juste pour tout
paramètre non nul (`a\ln x = 1` → e^{1/a}, `-a\ln x = 1` → e^{−1/a}, signe hors de la fraction
comme e^{−1/3}, `a\ln(2x + 1) = 3`), sans `approximate` ; tan aussi (`a\tan x = 1` → arctan(1/a),
période π). Un **décalage** paramétré (`\ln(2x + a) = 1`, `e^{2x+a} = 3`, `\sin(3x + a) = 0`)
donne de même une valeur exacte sans `approximate` (V42, 2026-11-01 : le décalage valait 0 dans
un `catch`, d'où une valeur approchée fausse) ; exp, sin, cos et les décompositions récursives **refusent** (le signe ou la taille de c décide de
l'existence) et le CLI répond « La solution dépend de a : je ne sais pas encore résoudre avec un
paramètre ». Un second membre littéral (`\ln x = a`) reste refusé : il peut venir du
développement `\ln(ax)` → ln a + ln x, valable pour a > 0 seulement. `filterSolutionsByDomain`
(`solve.ts`) garde une solution à paramètre sans la comparer au domaine (l'évaluation levait).
Tests : `solve/__tests__/parametre-litteral.test.ts` (vérification numérique pour plusieurs
valeurs du paramètre). ⚠️ Dépassé en partie le 2026-10-13, voir le paragraphe suivant :
`e^x = 1/a`, `\ln x = a` et `\ln(ax) = 1` sont résolues, avec condition quand il en faut une ; un
coefficient littéral devant exp aussi, par le changement de variable (`a e^x = 2` → ln(2/a), si a > 0).

Second membre littéral (2026-10-13, lot 1 « réciproque ») : **`y = f(x)` résolue en x, la
solution porte sa condition** (`Solution.condition`, désormais rempli). `tryLiteralParameter`
(`solve/literal-parameter.ts`), repli après la classification et avant le changement de
variable, seulement si l'équation a un paramètre : isole l'unique terme en x (k·T = c, k
numérique non nul ; littéral → refus), ôte UNE couche (eᵘ = c → u = ln c si c > 0 ; aᵘ = c →
u = ln c / ln a si c > 0 ; ln u = c → u = eᶜ ; log_b u = c → u = bᶜ (b = 10 sans base) ;
ⁿ√u = c → u = cⁿ, si c ≥ 0 quand n est pair) et rend `u = k` à `solve`, k lettre neuve remplacée ensuite par f⁻¹(c) (la
normalisation développerait ln(−y/(y − 1)) en ln(−y) − ln(y − 1), indéfini pour 0 < y < 1). Les
conditions des couches se cumulent ; `parameterCondition` les résout en la lettre quand il n'y
en a qu'une (`solveInequality`) : `(y + 1)/3 > 0` → `y > −1`, ensemble vide → la solution
tombe (aucune : `no-real-solution`, démontré). c doit être défini pour toute valeur du
paramètre, sauf si la condition de la couche, à une lettre, en tient compte. Le second degré
écrit `Δ ≥ 0` quand Δ porte un paramètre (`x² = y` → ±√y si y ≥ 0 ; toujours négatif →
`no-real-solution`) ; le changement de variable laisse passer une racine en u paramétrée
(`y = eˣ/(eˣ + 1)` → x = ln(−y/(y − 1)) si 0 < y < 1) et lit alors une équation en u
rationnelle. Le CLI affiche la condition (`.solve e^{2x+1}=a` : « S = {{ln(a)-1}/2}, si a>0 », `\quad \text{si }
a > 0`, une seule fois si toutes les solutions la partagent) et ne conclut plus « Δ < 0 » sur un
Δ littéral (`parseFloat` rendait NaN). ⚠️ `P.func` ignore `base` (indice de racine, base de log) : `peel` et
`extractTranscendentalEquation` la lisent (`logarithmBase`) — `\log_2(x) = 3` rendait 1000 sur
main. Chaque solution doit aussi être DÉFINIE : `\ln(ax) = 1` → e/a si a ≠ 0. Dans le changement
de variable, une racine en u paramétrée ne doit annuler aucun dénominateur en u
(`y = (e^{2x} − 1)/(e^x − 1)` → ln(y − 1) si y > 1 et y ≠ 2). Restent refusés : coefficient littéral devant ln
(`a\ln x + b = 1`), cos, sin ; plusieurs termes en x (`y = xe^x`). Tests :
`solve/__tests__/second-membre-litteral.test.ts`, `cli/commands/__tests__/condition-sur-parametre.test.ts`.

Inconnue non précisée (V65, 2026-10-20) : `detectVariable` ne choisit l'inconnue que s'il n'y a
qu'**une** lettre. Appelée sans `variable`, une équation à plusieurs lettres (`|x| = a`, `ax = 1`,
`a\cos x = 1`) était jugée **constante** : « contradiction », `no-solution` **sans** `error`, un ∅
affirmé. Elle rend désormais un échec (`isSolverFailure`) : « Plusieurs lettres (a, x) : précise
l'inconnue à chercher. » Seule une identité (`a + b = b + a`) se conclut encore sans inconnue.
Rappel du contrat (`types.ts`) : un échec du solveur vaut `no-solution` + `error`, sans
`conclusive` ; tout appelant teste `isSolverFailure` avant le statut. Tests :
`solve/__tests__/inconnue-non-precisee.test.ts`.

**Systèmes de deux équations à deux inconnues** (K9b du chantier `calculatrice`, 2026-12-06).
`.résoudre ÉQ1 et ÉQ2` (ou `ÉQ1 ; ÉQ2`) : `cli/commands/solve-system.ts` lit la ligne
(`systemEquations` coupe au premier niveau sur le mot `et` ou sur `;`, seulement si chaque morceau
porte un signe de relation — `x^2 = 4 ; t` reste une équation en t, `dans [0;1]` est déjà retiré
par la lecture des mots-clés), `solve/linear-system.ts` résout. Chaque équation est lue
a·u + b·v + c = 0 sur sa forme canonique (`linearCoefficientsOf` : `polynomialCoefficients` en u
puis en v, coefficients sans lettre), puis Cramer en valeurs exactes (`exactValueToShow`) ; un
déterminant nul est tranché sur les valeurs numériques (coefficients constants), puis : lignes
incompatibles → ∅, proportionnelles → une droite de solutions (v en fonction de u, ou u fixé et
v libre), deux identités → ℝ². Le couple unique est remis dans les deux équations avant d'être
rendu (garde-fou). Inconnues : les lettres libres après remplacement des valeurs du contexte
(`e`, `π`, `i` n'en sont pas), dans l'ordre alphabétique. Réponse (LaTeX) :
`S = \left\{ \left( 2 \,;\, 1 \right) \right\}` ; infinité :
`S = \left\{ \left( x \,;\, 1 - x \right),\; x \in \mathbb{R} \right\}` ; aucune : `S = \emptyset` ;
lettres autres que x et y : préfixe `\text{Couples } \left( a \,;\, b \right) : `. Le couple unique
range ses coordonnées (`quantities` : `solution1` = première inconnue, `solution2` = seconde,
`label` = la lettre, `fraction` si rationnelle) et sa valeur approchée (`approximateLatex`, 4
décimales). Refus (code `INPUT_REFUSED`, constantes exportées `SYSTEM_*_MESSAGE`) : pas du premier
degré, plus de deux équations ou d'inconnues, une inéquation, un intervalle, une seule inconnue.
Tests : `solve/__tests__/linear-system.test.ts`, `cli/web/__tests__/web-repl-solve-systemes.test.ts`,
`atelier/__tests__/resoudre-systemes.test.ts`.

Écart V40 (2026-10-13) : **valeur absolue d'une expression affine**. `tryAbsoluteValue`
(`solve/absolute-value.ts`), premier repli après la classification, remplace la valeur absolue
par une lettre neuve t, résout en t (premier degré, sans autre lettre : `2\left|x\right| = 6`,
`|x + 1| − 2 = 0`, `5 − |x| = 2` isolent |u| = c), lit le signe de c avec `constantSign`
(c < 0 → ∅, c = 0 → u = 0, c > 0 → u = c ou u = −c) ; |u| = |v| (forme a(|u| − |v|) = 0) donne
u = v ou u = −v, identité comprise (`|x − 1| = |1 − x|` → tout réel). Avant, `|x| = 3`,
`|x| = \pi`, `|x| = \ln 2` répondaient « Type d'equation non supporte: unknown ». Hors de ce
périmètre, |u| = v, u non affine ou v dépendant de l'inconnue (`|x^2 − 1| = 3`, `|x| = x + 1`), se
résout aussi : u = v ou u = −v, avec v ≥ 0 (`solveAbsoluteEqualsExpression`, sans rédaction pour
l'élève). Refusés (rend la main) : un paramètre (`|x| = a`), deux valeurs absolues hors de
|u| = |v|. Effet de
bord juste : les décompositions qui rappellent `solve` (`\ln|x| = 1`, `\sqrt{|x|} = 2`) et les
inéquations affines (`|x| < 3`, tableau de signes de |u| − c une fois ses zéros trouvés) se
concluent. Un facteur collé à une barre se lit en produit implicite (2026-10-13 :
`2|x|`, `x|x|`, `|x||y|`, `\frac12|x|`). Règle des barres nues (`parser-pratt.ts`,
`inBareAbs`) : dans un groupe (parenthèses, accolades, `\left…\right`, contenu d'une valeur
absolue), une barre qui suit un facteur ferme la valeur absolue ouverte s'il y en a une, en
ouvre une sinon ; après un opérateur ou au début, elle ouvre. Une barre ouvrante par produit
implicite après `|…|` suivi d'un facteur est refusée comme ambiguë (`|2|x|-1|`, `|x|y|z|` :
« écris \left| … \right| ») ; une relation lève l'ambiguïté (`|x|y=2|x|` se lit). Tests :
`parser/latex/__tests__/abs-implicit-multiply.test.ts`. Tests : `solve/__tests__/valeur-absolue.test.ts`.
`\vert`, `\lvert`, `\rvert` sont lus par le tokenizer comme la barre `|` (2026-10-13) : la touche
« valeur absolue » du clavier virtuel de MathLive rend `\left\vert2x+1\right\vert`, refusé
auparavant. `\mid` (divisibilité) et `\Vert`, `\|` (norme) restent refusés. Tests :
`parser/latex/__tests__/vert-commands.test.ts`, `utils/__tests__/answer-validator-vert.test.ts`.

Le parseur maison lit `×`, `·` et `⋅` tapés tels quels comme le `*` du produit (2026-10-20,
chantier lecture-grandeurs) : `2×3`, `2[m]·3[m]`. Ils étaient pris pour une lettre (`2×3` refusé,
`2×` lu « 2 fois la lettre × »). Entre crochets d'unité, `·` et `⋅` valent le point (`3[m·s^-1]` =
`3[m.s^-1]`), `×` vaut `*` (`unit-writing.ts`) ; le portier de l'atelier (`cli/core/input-detector.ts`)
reconnaît ces unités comme de la syntaxe maison, et depuis le 2026-11-03 tout `×`, `·`, `⋅` tapé hors unité (`2·x^2` : le parseur LaTeX y voyait une lettre, `.dériver 2·x^2` → `4x·` ; `cli/__tests__/input-detector-signe-produit.test.ts`). Le parseur LaTeX ne change pas : il lit `\times`,
`\cdot` et refuse le symbole Unicode (MathLive ne l'écrit jamais). Tests :
`parser/custom/__tests__/multiplication-symbols.test.ts`, `cli/__tests__/input-detector-units.test.ts`.

Accolade collée (E100, 2026-12-05) : un nombre, une lettre ou `)` collé à `{` (`3{x^2}/(x^3-2)`,
l'écriture de `toCustom` pour 3 × x²/(x³ − 2), que la vue Graphe pose au registre) désigne aussi la
syntaxe maison, même avec `^{` ailleurs : le parseur LaTeX refuse ce collage (« « { » inattendu
ici »). Derrière une commande (`\frac{`, `\sqrt{`) et pour la virgule décimale `0{,}5`, rien ne
change (`cli/__tests__/input-detector-accolades.test.ts`).

Exposants (2026-10-20, chantier lecture-grandeurs, `parser/exponent-rules.ts`). Le parseur maison lit
un signe suivi d'UN nombre ou d'UNE lettre comme l'exposant : `10^-3` = `10^{-3}`, `10^+3` = `10^{+3}`,
`10^-3+4` = `10^{-3}+4`, `10^-3[m]` = `10^{-3}[m]`. Avant, il exigeait les accolades (« Negative exponent
requires braces »), et l'atelier relisait `x^-1` en `x^(-1)` après ce refus (rattrapage retiré). Un signe
devant un groupe est refusé, `NEGATIVE_EXPONENT_BEFORE_GROUP` (`2^-sin(x)`, `2^-(x+1)`, `2^-f(x)` d'une
fonction générique : jusqu'où va l'exposant ?). Une espace après la lettre de l'exposant le ferme
(V161, 2026-12-04) : `2^x y` = `2^{x} y`, `2^-x y` = `2^{-x} y`, `(-1)^n u(n)` un produit, comme en
LaTeX ; deux lettres collées restent refusées (`2^xy`, `INVALID_SUPERSCRIPT`). Sur une fonction
générique, `f^-1(x)` est la réciproque, comme `f^{-1}(x)` (`parseGenericFunction`). Deux exposants à la suite sont refusés par les
QUATRE parseurs, `STACKED_EXPONENTS` (`2^3^2`, `e^x^2`, `2^{3}^{2}`) : le maison lisait (2³)², le LaTeX
2^(3²). On écrit `2^{3^2}` ou `(2^3)^2` ; `toLatex` et `toCustom` n'ont jamais écrit d'empilement, et
MathLive met toujours les accolades. Le RD maison lit aussi `x^(…)` comme Pratt (il le refusait). Tests :
`parser/custom/__tests__/exponent-sign-stacked.test.ts`.

Codes précis des refus (2026-10-20, chantier lecture-grandeurs, `parser/refusal-codes.ts`, partagé
par les quatre parseurs). La lecture ne change pas ; seul le code change, et le texte anglais reste
celui que traduit l'atelier (`cli/web/french-errors.ts`). `INVALID_UNIT` n'existe plus :
`UNKNOWN_UNIT` (`5[xyz]`), `EMPTY_UNIT` (`5[]`), `AMBIGUOUS_UNIT` (`3[kg/m.s]`), `SPACE_IN_UNIT`
(`3[m s]`), `UNIT_EXPONENT_OUTSIDE` (`10[m]^3`). `MISSING_DELIMITER` : l'écriture s'arrête avant le
`)`, `]` ou `}` attendu (`(1+2`, `5[m`). `MISSING_OPERATOR` : un nombre juste après un facteur, même périmètre dans le maison et le LaTeX
(refus « nombre après un facteur ») : lettre, nombre, `)`, `]`, `}`, `|` (`x2`, `x 2`, `(1+x)2`, `x^2 3`,
`|x|2`, `2[m] 3`, `\sqrt{2}3`). Dans le maison, un nombre qui porte son exposant, après une
espace, est un facteur : `(-1)^n 2^n` = (−1)ⁿ × 2ⁿ (V211, David, 2026-12-04 ; `2^n 3` reste refusé).
Le refus des parseurs LaTeX (le maison dit « Unexpected token ») se reconnaît à son texte par `numberAfterFactorIn` (`parser/number-after-factor.ts`), qui rend
le nombre mis en cause : le juge des réponses s'en sert pour dire à l'élève quoi écrire
([questions.md](../questions.md), étape « Valeur »).
`LEADING_DECIMAL_POINT` (maison seul ; le LaTeX lit `.5` ; un `.` collé à un facteur, `1.2.3`, `x.5`,
n'en est pas un) a un texte nouveau, « Missing zero before the
decimal point (write 0.5) », traduit par l'atelier. `UNEXPECTED_TOKEN` reste en dernier recours.
Tests : `parser/__tests__/codes-des-refus.test.ts`.

Virgule et point-virgule (2026-10-21, chantier lecture-grandeurs, PR 6). Le parseur maison est la
langue interne du moteur : **point décimal seul, virgule toujours séparatrice** (arguments d'une
fonction, éléments d'une matrice), pas de point-virgule. Le tokenizer (`parser/custom/tokenizer.ts`)
ne lit plus jamais la virgule comme décimale (`3,14` = `3` `,` `14`) et fait de `;` un jeton
`SEMICOLON` (il était une lettre : `x;y` se lisait x·;·y). Le refus naît au jeton refusé
(`refusal-codes.ts`) : `DECIMAL_COMMA` quand la virgule est collée entre deux entiers (`2,5`, `(1,2)`,
`[1,2]`, `max((2,5),3)`, `√2,5`), texte « Decimal comma: the decimal separator is '.' (write 2.5) »
avec le nombre tapé ; `UNEXPECTED_COMMA` pour toute autre virgule hors fonction et matrice (`1, 2`,
`,5`, `x,2`) ; `SEMICOLON` (`max(2;5)`, `f(x;y)`, `(1;2)`). `f(1,5)` est un appel à deux arguments
(il valait f(1.5)). Le français (virgule décimale, « ; ») est traduit AVANT le parseur : la porte du registre et
l'atelier (`decimalCommaInput`, `cli/core/decimal-comma.ts` ; `readTyped` pour une ligne entière, `readTypedPart` pour un morceau que l'atelier a déjà substitué, `cli/core/door.ts`), la lecture LaTeX (MathLive écrit `{,}`), les bornes des domaines d'élève.
À la sortie, `decimalCommaLatex` / `decimalCommaText` remettent la virgule ; `displayLatex` / `displayText` / `displayStep` groupent en plus les chiffres d'une réponse montrée (V341, règle de `digit-grouping.ts`, voir [ecriture-des-nombres.md](../ecriture-des-nombres.md#ce-que-répondent-les-outils)).
`groupedLatex` ne fait que grouper, sur un LaTeX déjà à la virgule : c'est l'affichage de la calculatrice (V354).
`commaRefusal` refuse une saisie ambiguë en texte (`max(1,2)`, `1,2,3`), `commaRefusalLatex` le même
`max(1,2)` dans le LaTeX d'une carte de l'Atelier (V360).
Pour relire à l'identique un texte écrit avant, `parser/custom/legacy-decimal-commas.ts`
(`legacyDecimalCommas`) applique la règle de l'ancien tokenizer — virgule collée entre deux entiers
décimale, sauf directement dans un appel de fonction connue ou une matrice : l'atelier pour ses
définitions rangées sans provenance (lien, stockage : `0,3` d'un curseur), la DSL géométrie pour
`sur ]0,5 ; 1,5[` et ses autres chaînes (`courbe("y = 0,5x")`). Les trois refus sont traduits par
`cli/web/french-errors.ts` (textes de la page virgule). Contenus de la base au point : `scripts/reecrire-virgule-decimale-base.ts`
(avant le `deploy:prod`). Tests : `parser/__tests__/virgule-point-virgule.test.ts`,
`atelier/__tests__/virgule-rangee.test.ts`.

Durées juxtaposées (2026-10-20, chantier lecture-grandeurs, PR 5 ; `parser/juxtaposed-quantities.ts`,
partagé par les quatre parseurs). `2[h] 30[min]`, `2[h]30[min]`, `{2[h]}{30[min]}`,
`2~\unit{h}~30~\unit{min}` se lisent comme UNE durée : la somme 2 h + 30 min, marquée
`displayStyle: 'juxtaposed'` (`AdditionNode`, `juxtaposedSum`, `isJuxtaposedSum`). Un bloc face à
`+` et `−` (`3[h] - 1[h] 30[min]` = 1 h 30 min ; signe en tête sur tout le bloc : `-2[h] 30[min]` =
−(2 h 30 min)) ; collé à `*`, `/`, `:`, d'un côté comme de l'autre, il est refusé
(`JUXTAPOSED_QUANTITIES`, « écris 2*(1 h 30 min) pour 3 h, ou 2*1 h + 30 min pour 2 h 30 min ») ;
entre parenthèses ou en `\frac`, il se lit. Seules les durées : `2[m] 30[cm]`, `2[m]3[m]`,
`2[h] 30[°]` et `2[h] 30` sont refusés (`JUXTAPOSED_QUANTITIES`), `2[m] 30` garde `MISSING_OPERATOR` ;
entre accolades, deux grandeurs qui ne sont pas des durées restent un produit (`{2[m]}{3[m]}`, que
`toLatex` écrit avec `\times`). Les angles attendent les unités ′ et ″, absentes. L'ordre et les unités
répétées ne sont pas jugés (`30[min] 2[h]` est lu). Écriture : `toCustom` `2[h] 30[min]`, `toLatex`
`2~\unit{h}~30~\unit{min}`, sans parenthèses après un signe ou un `−` (`juxtaposedTerms`,
`common/sign-parentheses.ts`) ; la structure en fait un bloc. Les recopies d'arbre (`mapNode`,
`mapNodeTopDown`, `cloneNode`, `stripUnnecessaryBrackets`, `transformAST`) gardent la marque ; un terme
changé (valeur négative, expression) fait retomber l'écriture sur la somme avec `+`, valeur juste.
Tests et garde (toute recopie `case 'addition' → add(…)` passe `displayStyle`) :
`parser/__tests__/juxtaposed-quantities.test.ts`.

L'unité multiplie tout le terme qui la précède (2026-10-20, chantier lecture-grandeurs, PR 4,
`parser/custom/unit-term.ts`, partagé par Pratt et RD) : `1/2[m]` = (1/2) m (avant 1/(2 m) = 0,5 m⁻¹),
`-5[m]` = (−5) m, `2*3[m]` = (2×3) m, `x:/2[m]` = (x:/2) m. Le terme s'arrête au `+`/`-` d'addition, à une
grandeur déjà formée (`6[m]/2[s]`), à des parenthèses ou des accolades (`2/{7[km]}`, valeur de `braceWrap`).
Après une grandeur, un terme de plusieurs nombres est refusé, `AMBIGUOUS_TERM` (`6[m]/2*3[s]`) ; une unité
seule en tête, `MISSING_NUMBER_BEFORE_UNIT` (`[m]` ; `[x]` reste un crochet de calcul). Espaces entre
chiffres ignorés (`12 500` = 12500), sauf en exposant ou en indice (`x^2 3` refusé). `π` tapé tel quel est la
constante (comme `\pi`) ; `pi` reste p × i, et un calcul de modèle (`{{eval}}`, `conditions`) qui l'écrit
nu est refusé (« écris \pi », `barePiRefusal` ; la tolérance qui le lisait π est retirée, `BARE_PI`
ne sert plus qu'à repérer ces `pi`). `toCustom` ne
parenthèse plus un signe (`-5[m]`) et ferme d'accolades l'opérande droit qui se relirait autrement
(`x:/{2[m]}`, `{6[m]}/2*{3[s]}`, `needsClosedRightOperand`). Calcul (`cli/quantities.ts`) : une unité sur un
terme qui porte déjà une grandeur le multiplie (`unitsOverQuantities`) ; `2*20[°C]` refusé, `-20[°C]` est
−20 °C (Q-T1, Q-T2). Les deux refus sont traduits par l'atelier. Tests :
`parser/custom/__tests__/unite-terme.test.ts`.

Les arguments d'une fonction connue entre `\left( … \right)` se lisent comme entre `( … )`
(2026-10-13, `parseFunctionArguments` de `parser-pratt.ts`) : `\max\left(2,x\right)`, la forme
qu'écrit MathLive et que rend `toLatex`, ne se relisait pas (« Expected \right to close
delimiter »). Tests : `parser/latex/__tests__/parser-pratt.test.ts` (« inside \left( \right) »).

**Ce que voit l'élève (2026-10-13, atelier seulement).** `generateEquationSteps` envoie toute
équation où l'inconnue paraît sous une valeur absolue vers `pedagogical-solve/absolute-value.ts`
(`equationType: 'absolute-value'`, rendu par `AbsoluteValueEquationRenderer`). La forme est lue
par `analyzeAbsoluteValue`, la même analyse que `tryAbsoluteValue` : u et v affines, refus
(`UnsupportedAbsoluteValueEquation`) ailleurs (|u| = v, que `solve` résout seul), et l'ensemble
conclu est celui de `solve`.
Rédaction validée par David : « Équation avec une valeur absolue » → « On isole la valeur
absolue » si besoin (`3\left|x-1\right| = 6` ⇒ `|x − 1| = 2`) → « Deux nombres ont pour valeur
absolue $5$ : $5$ et $-5$ » (`|2x + 1| = 5 ⇔ 2x + 1 = 5 ou 2x + 1 = −5`), « Seul $0$ a pour
valeur absolue $0$ », ou « Une valeur absolue est positive ou nulle » (c < 0, puis `S = ∅`) ;
|u| = |v| : « Deux nombres ont la même valeur absolue s'ils sont égaux ou opposés ». Chaque
équation du premier degré est résolue À PLAT (« On résout $2x + 1 = 5$ » puis les étapes du
pipeline linéaire, sans son titre ni son `S`), une branche dégénérée se conclut (`0 = 4` sans
solution, `0 = 0` tout réel), puis `S = {…}` ou `S = ℝ` (`read-all-reals`). L'atelier choisit le
renderer par un `switch` exhaustif (`rendererFor`, `atelier/solve-steps.ts`) — l'ancien
`linear ? Linear : Quadratic` annonçait `|2x+1|=5` « Équation du second degré » — et son
garde-fou vérifie `S = ℝ` contre le moteur (`solve-steps-check.ts`, qui ne prend plus un échec
du moteur, statut `no-solution` + `error`, pour un ∅). Les modèles de questions n'ont pas encore
de `generatedSteps.kind` pour la valeur absolue (PR suivante). Tests :
`pedagogical-solve/__tests__/valeur-absolue.test.ts`, `atelier/__tests__/resoudre-valeur-absolue.test.ts`.

_Vérifié le 2026-12-08._

Écarts d'écriture vue par l'élève (2026-11-01, chantier `ecarts-ecriture`) :

- **V39** : `toLatex` parenthèse la base `ln` ou `log` d'une puissance, (ln 5)² s'écrit
  `\left( \ln\left( 5 \right) \right)^2` et non plus `\ln\left( 5 \right)^2`, lisible ln(5²)
  (`wrapsAsLatexPowerBase`, `latex-generator.ts`). LaTeX seul : `toCustom` ne change pas. Les autres
  fonctions (`\sin\left( x \right)^2`) restent telles quelles. Tests : `__tests__/latex-puissance-logarithme.test.ts`.
  **Lecture (2026-11-27)** : une fonction nommée écrite sans parenthèses prend sous elle la puissance
  qui suit son argument, comme dans les manuels : `\ln 5^2` est ln(5²), `\sin x^2` est sin(x²),
  `\log 10^{-3}` est log(10⁻³), `\sin^2 x^3` est sin²(x³), `\cos 60^\circ` est cos(60^∘) (avant :
  (ln 5)², (sin x)²…). Les deux parseurs LaTeX (`parseFunctionArguments`, argument « un seul
  jeton » ou entre accolades, `withFollowingPower`). Depuis le 2026-12-07 (L138, L139), l'indice et la factorielle suivent la même règle : `\ln u_n` est ln(uₙ), `\ln x!` est ln(x!), `x^2_1` et `x!^2` se lisent comme seuls. Des accolades ne changent rien, elles ne
  s'affichent pas : `\ln{5}^2` est ln(5²), et c'est l'écriture d'une variable remplacée, si bien que
  `{{eval:\ln a^2}}`, `{{eval:\ln {{a}}^2}}` et `{{eval:\ln(a^2)}}` disent la même chose. Inchangé
  avec des parenthèses écrites : `\ln(5)^2` et `\ln\left(5\right)^2` restent (ln 5)² ; `\ln 2x^2`
  reste ln(2)·x² (l'Atelier le refuse avant) ; `\sqrt 5^2`
  reste (√5)². Mesuré avant le changement : aucun modèle de question de la prod ni aucune réponse
  d'élève enregistrée n'avait cette forme (non vérifié le 2026-12-08). Tests : `parser/latex/__tests__/puissance-sous-fonction.test.ts`,
  `ubumark/__tests__/parameterization/resolver/variable-resolver.test.ts`.
- **V51** : le transfert du lycée (`transpose-terms`) n'écrit plus `0` devant le terme déplacé :
  `5=2x+1` donne `\textcolor{blue}{-2x} = 1 \textcolor{blue}{- 5}` (`transposedMember`,
  `linear-renderer.ts`, LaTeX et console). Tests : `pedagogical-solve/__tests__/transfert-membre-vide.test.ts`.
- **V52** : premier degré, les termes en x que `canonicalForm` laisse séparés (coefficient
  irrationnel, `-\pi x + 9x`) sont regroupés en `\left( 9 - \pi \right) x` (`groupVariableTerms`,
  `addToBothSides` avec la variable, `pedagogical-solve/_helpers.ts`) ; la division du collège se fait
  par `9 - \pi` (`groupedCoefficient`). La solution reste écrite par `canonicalForm`
  (`x \leqslant \dfrac{-6}{\pi - 9}`). Tests : `pedagogical-solve/__tests__/coefficient-irrationnel-reduit.test.ts`.
- **V44, V46** : console, « Mismatched environments… », « Expected ')' after \right, got ] »,
  « Expected delimiter after \left, got … » et « Cannot compute derivative » (`.variations` d'une
  expression bien lue que le moteur ne sait pas dériver, `\frac{1}{|x|-2}`) sont traduits
  (`cli/web/french-errors.ts`) ; la garde `ENGLISH` de `cli/web/__tests__/messages-francais.test.ts`
  couvre « Mismatched » et « got ».

Écart D36 (tranché par David le 2026-11-24, corrigé le 2026-12-24) : **une inéquation rationnelle annonce la fraction écrite**, pas sa
forme simplifiée (`shownFraction`, `pedagogical-solve/rational-inequality.ts`). `(x − 0,5)/(x + 1) > 0`
donne P(x) = x − 0,5 (avant : 2x − 1), et `(x − 1)/(x² − 1) ⩾ 0` garde ses deux valeurs interdites
dans l'ensemble et le tableau (avant : le 1 disparaissait). « Écrite » = tapée, ou obtenue en
réduisant au même dénominateur. Au-delà du degré 2, ou avec une fraction imbriquée, la forme simplifiée sert si elle garde toutes
les valeurs interdites (`1/x² + 1/x`), sinon pas d'étapes (`x²/(x³ + x)` annonçait « D = ℝ »). La
division par −1 et « on multiplie par 1,5 » restent : David n'a voulu corriger que ce qui trouble
l'élève. Tests : `pedagogical-solve/__tests__/fraction-tapee.test.ts`.

Écart V43 (2026-10-13) : **une identité résolue « dans » un intervalle** rendait tout
l'intervalle, valeurs interdites comprises (`.résoudre \frac{|x|-2}{|x|-2}=1 dans [-5;5]` →
`[-5 ; 5]`, `\frac{3x}{3x}=1 dans [-1;1]` → `[-1 ; 1]`). Le domaine de `solve` était exact
(`ℝ \ {−2 ; 2}`, zéros de |u| − c lus par `invertMonotone` dans `domain/compute.ts`) : c'est la
branche « identité » de `solveInInterval` (`cli/commands/solve.command.ts`) qui ne le lisait pas.
Elle rend maintenant le domaine de `solve` intersecté avec l'intervalle, mis en forme par
`normalizeExcludedPoints` (exporté de `domain/compute.ts` : point hors de l'intervalle effacé,
point sur une borne qui l'ouvre — `\frac{2x}{2x}=1 dans [0;1]` → `]0 ; 1]`), et refuse
(« Je ne sais pas encore résoudre ») un domaine à exclusion périodique, qu'`intersect` perdait
(`\frac{\sin x}{\sin x}=1 dans [-1;3]` gardait 0 ; depuis le 2026-10-19, `intersect` garde ces
valeurs interdites sur un ensemble borné, voir « Variations et valeurs interdites » plus bas). Tests :
`cli/commands/__tests__/identite-dans-intervalle.test.ts`.

**Zéros transcendants d'un dénominateur** (2026-10-15). `nonZeroSet` (`domain/compute.ts`) lit
u ≠ 0 comme u > 0 ∪ u < 0, et `invertMonotone` remonte ces inéquations à travers A ± k, k·A, A/k,
−A, √, |·|, ln et exp. Il n'inversait `ln u ⊳ c` que pour c = 0 et `e^u ⊳ c` que pour c = 1 (la
borne devait rester rationnelle) : `\frac{1}{e^x-2}` avait pour domaine ℝ, `\frac{1}{\ln x-1}`
oubliait e (contrainte `unresolved`, qu'`analyzeContinuity` ne lit pas). Désormais, quand la borne
devient irrationnelle, `ln u ⊳ c` donne u ⊳ e^c et `e^u ⊳ c` (c > 0) donne u ⊳ ln c, et
`solveAffineAgainstConstant` reporte cette borne EXACTE sur x quand u = ax + b (coefficients
rationnels) : ln 2, e, e^{-2}, e², (ln 3 − 1)/2, −ln 3, 2e. Même mécanisme pour les inéquations de
domaine (`\sqrt{\ln x - 1}` → [e ; +∞[, `\ln(e^x-2)` → ]ln 2 ; +∞[). Sans solution réelle
(eˣ + 2) : rien d'exclu. Non couvert : u non affine (`\ln(x^3)-1`, `\ln(x^2+x)-1` restent
`unresolved` ; `\ln(x^2)-1` exclut ±√e), `log`, `log10`, `log2` quand la borne n'est pas rationnelle
(`\log x - \frac{1}{2}` reste `unresolved` ; `\log x - 1` exclut 10), écriture non simplifiée de
ln(1/2). Tests :
`domain/__tests__/denominateurs-transcendants.test.ts`,
`analysis/__tests__/continuity-denominateurs-transcendants.test.ts` (discontinuité `infinite` à
la valeur exacte) ; oracle : `comp-16` (1/(1 − ln x)) n'est plus un refus connu.

**Pôle isolé à côté d'une famille périodique** (L60, 2026-11-28 ; V138, L117, 2026-11-29,
ADR 0047). Le domaine sait écrire « plusieurs familles + points isolés » : `PeriodicExclusion`
porte `basePoints`, `period` et `isolatedPoints`, fabriqués en calcul exact par la brique
`periodic-points` (`domain/periodic-families.ts` : `asExclusion`, `excludeIsolatedPoints` ;
`algebra.ts` : `intersectPeriodicExact`, `excludePoints`). `tan(x) + 1/(x − 3)` rend
ℝ ∖ {3 ; π/2 + kπ}, `1/((x − 1) cos x)` rend ℝ ∖ {1 ; π/2 + kπ}, `1/(sin x cos 2x)` rend
ℝ ∖ {−π/4 + kπ ; kπ ; π/4 + kπ}. Écriture : celle du solveur (points isolés d'abord, bases en
ordre croissant, base la plus proche de 0 pour des familles réunies ; une famille d'origine garde
son écriture ; quand une valeur de la famille s'écrit sans π, c'est elle la base, et les bases de
même décalage s'écrivent de part et d'autre d'elle : `tan(x + 1) + cot(x + 1)` rend
ℝ ∖ {−1 + kπ/2}, `1/(sin(x + 3) cos(2x + 6))` rend ℝ ∖ {−3 − π/4 + kπ ; −3 + kπ ; π/4 − 3 + kπ},
amendement de l'ADR 0047, `hasPiFreeSibling` de `periodic-points/exact.ts`). Refus gardés : famille à côté d'un intervalle (`tan x + √x`), périodes sans commune
mesure, plus de 512 points, point qui ne se lit pas `c + qπ`. Les lecteurs d'une seule famille
(`singlePeriodicFamily` : variations, réciproque, inéquations, intégrale bornée, étapes du
domaine) refusent la nouvelle forme ; `.variations` le dit par `VARIATIONS_UNSUPPORTED`.

**Solution isolée à côté d'une famille, famille privée de ses pôles** (V143, V144, 2026-11-29,
ADR 0047). `PeriodicSolutionFamily` porte `isolatedSolutions`. Le produit nul (`productFamily`,
`solve/solve.ts`), les sous-équations d'une décomposition (`familyOfSubResults`) et le retour d'un
changement de variable (`mergedWithIsolated`, `solve/substitution.ts`) y rangent les solutions des
branches sans famille, réunies à la famille par la brique : `(x − 1) cos x = 0` rend
S = {1 ; π/2 + kπ}, `x sin x = 0` reste kπ (0 est un kπ). Réunion impossible : la famille seule,
comme avant. Un quotient dont la famille du numérateur touche les pôles en est privé par la
différence de la brique (`familyWithoutPoles`, `solve/rational.ts` ; `differencePeriodicFamily`,
`solve/periodic.ts`) : `sin 2x / sin x = 0` rend π/2 + kπ, `sin 2x / cos x = 0` rend kπ. Famille
privée d'un membre de bord : rangs restreints (`quotientFamilyOnDomain`, `solve/rational.ts` ;
`familyOnCuts`, `solve/family-domain.ts`) — `sin x / x = 0` rend kπ, k ∈ ℤ*, `cos x / √x = 0`
rend π/2 + kπ, k ∈ ℕ. Différence impossible (`sin x / (x(x − π))`) : `droppedPeriodicSolutions`,
et la console refuse.
L'affichage (`periodicMembers`, `cli/commands/solve-latex.ts`) écrit les solutions isolées d'abord,
en ordre croissant, puis les familles ; `displayFamilies` reste prioritaire. Même règle d'écriture
que le domaine : `sin(x + 2) = 0` rend −2 + kπ, `sin(x + 3) cos(2x + 6) = 0` rend
{−3 − π/4 ; −3 ; π/4 − 3} + kπ (`aroundPiFreeBase`, `periodic-points/operations.ts`). Tests :
`solve/__tests__/points-isoles-et-poles.test.ts`, `solve/__tests__/ecriture-base-sans-pi.test.ts`.
`analyzeContinuity` (`analysis/continuity.ts`, `isolatedPointsBesidePeriodic`) garde son
rattrapage des points exclus à côté d'une exclusion périodique. Tests :
`domain/__tests__/familles-et-points-isoles.test.ts`, `analysis/__tests__/continuity.test.ts`.

Écart V45 (2026-10-13, en partie) : quand `computeDomain` ne résout pas une contrainte
(`unresolved` : `x^5 − x + 1 ≠ 0`, deux exclusions périodiques croisées), `solve` le dit dans
`SolveResult.domainUnresolved` (absent si le domaine est exact) et la console refuse une
identité sur un tel domaine, avec ou sans `dans`, au lieu de « S = ℝ » ou de tout l'intervalle.
Les solutions finies sont vérifiées sur l'équation elle-même (`filterSolutionsByDefinition`,
`solve.ts`, 2026-11-01) : chaque fonction, quotient ou puissance est évaluée à part avec ses
opérandes (`definitionChecks`) ; interdite au point et de part et d'autre, ou en un pôle, la
solution est écartée (`2√(x⁵−x+1)/√(x⁵−x+1) = x + 4` rendait x = −2, où x⁵ − x + 1 = −29). Un
dépassement flottant (`e^{900}`, `x^{200}` en 100) ne conclut rien (revue #2064) ; une solution
paramétrée ou une équation à plusieurs lettres n'est pas vérifiée. Reste (V45) : les autres
lecteurs de `solve` (atelier `engineSaysAllReals`, signe, variations) ignorent le champ.
Écart V47 (2026-10-13) : **les inéquations lisent le domaine de définition sur l'inéquation
écrite**. `solveInequality` étudie le signe de la forme canonique de f − g, où `normalize`
simplifie `\frac{3x}{3x}` en 1 et `\ln x − \ln x` en 0 ; le domaine se calculait sur cette forme
(`\frac{3x}{3x}\geq 1` → S = ℝ, `\frac{2x^2-2}{x+1}\leq 0` → `]-∞ ; 1]`, −1 compris). Il se calcule
maintenant par `computeDomain` sur f − g avant simplification, intersecté avec le domaine imposé
(qui remplaçait le domaine de définition au lieu de le restreindre), et passé à `analyzeSign`
après `normalizeExcludedPoints`. Statut `all-real` lu sur le découpage (chaque morceau convient),
`difference` ne voyant pas « tout ℝ \ {0} ». Contrainte non résolue (`x^5 − x + 1 ≠ 0`) →
`InequalityNotSolvable` ; exclusion périodique (`\frac{\sin x}{\sin x}`), que le découpage du
signe lit comme ℝ → statut `partial`, sauf si aucun pôle ne tombe dans le domaine imposé
(`\tan x \geq 0` sur [-1 ; 1] reste `complete`). La console (avec ou sans `dans`) en hérite ; elle
résout sur ℝ puis intersecte avec `dans` (`solveInequalityInInterval`, `cli/commands/solve.command.ts`) :
un statut `partial` sur ℝ y est refusé même sur un intervalle borné (`.résoudre \tan x \geq 0 dans
[-1;1]` → « Je ne sais pas encore résoudre cette inéquation. »). Le pipeline
pédagogique du premier degré, dont la conclusion est une forme résolue (`x ≥ 0`), refuse une
inéquation à valeur interdite (`rejectForbiddenValues`, `pedagogical-solve/_helpers.ts`) ; le
second degré refuse aussi depuis V48 (`\frac{2x^3}{x}<2` se rédigeait 2x² − 2 < 0 sans exclure 0) :
l'appelant (atelier, `correction-generator`) se replie sur la réponse du moteur. Tests : `solve/inequality/__tests__/domaine-de-definition.test.ts`,
`pedagogical-solve/__tests__/inequation-valeurs-interdites.test.ts`.
**`dans` lit tout ensemble d'élève** (2026-10-13, lot 2 de l'intervalle de l'atelier) : hors d'un
intervalle borné à la française, `solveInInterval` (`readSolvingDomain`) et `.variations` lisent
l'ensemble par `parseStudentDomain` — borne infinie (`[0 ; +∞[`), réunion, `ℝ \ {0}` ; l'intersection
`∩` seulement sur option (`{ intersections: true }`, `avec`/`dans` de l'atelier, 2026-10-26 : une
réponse d'élève ne l'accepte pas). L'option `bound` (chantier fonctions-morceaux, 2026-11-28)
reçoit chaque borne lue d'un intervalle, d'un point exclu ou d'une condition (`x > k`, `k < x < 5`,
`x ≠ k` : chantier fonctions-domaines, 2026-11-28) AVANT le contrôle « nombre réel » :
l'atelier y remplace `k` par sa valeur (`f(x) = x sur [k;5]`, `f(x) = x pour x > k`) ; sans elle, une lettre dans une
borne est refusée, comme avant. Pour
`.variations`, `studyDomain` (`domain/study.ts`) le croise avec le domaine de l'expression avant
`computeVariations`, qui depuis le 2026-10-19 fait aussi ce croisement lui-même. `writeCommandArguments` écrit `dans` en
dernier : un intervalle semi-ouvert ne referme pas ses crochets, et un `pour t` placé après y
restait collé (et `dans [0;+∞[ pour t` tapé se relit). Une famille périodique sur un ensemble non borné est refusée (« Une infinité de solutions »), `findZeros` n'en rendant que les premiers termes. Tests : `atelier/__tests__/intervalle-calculs.test.ts`.
**Signe d'une fonction à zéros périodiques** (2026-10-19, PR « 60° » de l'atelier). Sur un domaine
non borné, le solveur ne rend que les zéros d'une période, et l'échantillonnage (5 points dans
[−100 ; 100]) ne voyait pas les autres : `cos(πx/180)` était « négatif sur ]90 ; +∞[ », et
`.variations cos(x°)` annonçait un maximum local en 0 ; `eˣ·cos x`, `e⁻ˣ·sin x` recevaient de même un
signe constant faux. Trois règles (`sign/analyze.ts`, `sign/helpers/zeros.ts`,
`sign/helpers/periodic-sign.ts`) :

1. sur un intervalle **non borné**, le signe ne s'échantillonne plus : quand f est elle-même
   périodique (`detectPeriodicity`, prouvée, continue), il se lit entre les zéros consécutifs d'**une
   période** — un même signe partout vaut pour tout le domaine (`1 + cos x`, `sin²x` positifs ;
   f′ = 1 − cos x ≥ 0, donc x − sin x croissante) ; sinon il reste **inconnu** (`cos x` au-delà de
   ±π/2, `eˣ·cos x`), et aucun extremum ne s'en déduit ;
2. `findZerosWithStatus` ajoute les membres de la famille compris **entre** les zéros connus et la
   borne finie du domaine (`(x − 20)·sin x` : 2π … 6π entre π et 20) et rend la famille
   (`periodicFamily`) ;
3. une énumération tronquée (plafond de 500 zéros, ou plus de 1000 périodes) rend
   `resolved: false` au lieu d'une liste incomplète tenue pour complète (`sin 2x` sur [0 ; 360]).

Les domaines bornés ne changent pas. Tests : `sign/__tests__/periodique-non-borne.test.ts`,
`variations/__tests__/periodique-non-borne.test.ts`.

**Signe au-delà de 100** (écart V162, 2026-12-01). Sur un intervalle infini, les points d'essai
(`getSamplePoints`, `sign/helpers/sampling.ts`) étaient tirés jusqu'à ±100 quelle que soit la borne
finie : sur ]100 ; +∞[ il n'en restait aucun, le signe de `x − 100` y était « inconnu », et
`x > 100`, `1/x < 1/100`, `u(n) > 1000` (u(n) = 2n+1) étaient refusées — `x > 99` répondait. Ce qui
tient lieu de ±∞ part maintenant de la borne finie quand elle est au-delà de ±100
(`infinityStandIn` : ]100 ; +∞[ se lit jusqu'à 200, ]1000 ; +∞[ jusqu'à 2000) ; en deçà, rien ne
change. Garde-fou (`afterFarBound`, revue) : au-delà de ±100, un consensus « nul » ne se croit pas —
`(x − 100)·e^{−x}` y vaut 10⁻⁴⁴, sous la tolérance — et le signe reste inconnu, donc la ligne
refusée comme avant, jamais `S = ∅`. Tests : `sign/__tests__/zero-au-dela-de-100.test.ts`.

**Extrema périodiques et valeurs interdites** (2026-10-19). Quatre défauts de `computeVariations`,
corrigés à la cause :

1. **les points critiques sont les zéros du tableau de signes de f′** (`findZerosWithStatus`),
   plus une résolution à part : le solveur ne rend que les zéros d'une période (`cos x = 0` → π/2),
   et `critical-points.ts` s'en contentait. `sin x` sur [0 ; 2π] perdait son minimum −1 en 3π/2 et
   annonçait 0 et 2π « minimum global » (valeur 0) ; même chose pour `sin 2x`, `3 cos 2x`,
   `sin x + cos x`, `eˣ cos x`… Le tableau, lui, coupait bien en 3π/2. Effet de bord voulu :
   `computeRange` de `sin x` sur [0 ; 10] rend [−1 ; 1] (il rendait `null`) ;
2. **le domaine fourni est restreint au domaine de f** (`restrictToNaturalDomain`, comme
   `studyDomain`) : `tan x` sur [0 ; π] était étudiée sur [0 ; π] entier, « croissante » à travers
   π/2 ; `\frac{2x-1}{x+3}` sur [−10 ; 10] annonçait des extrema globaux ; `ln x` sur [−3 ; 3] un
   « minimum local en 0 ». Intersection vide (`ln x` sur [−3 ; −1]) : `VariationError` « f n'est pas
   définie sur l'intervalle d'étude ». Domaine de f non résolu ou conditionnel : le domaine fourni
   est gardé ;
3. **`intersect` garde les valeurs interdites périodiques sur un ensemble borné**
   (`restrictPeriodicExclusion`, `domain/algebra.ts`) : il rendait l'ensemble tel quel. Une valeur
   sur une borne l'ouvre (`tan ∩ ]−π/2 ; π/2[` reste `]−π/2 ; π/2[`), les autres sont exclues, écrites
   mises au propre (`tidyPeriodicMember` : 3π/2, pas 3/2·π). Sur un ensemble non borné il le rend
   encore tel quel (une infinité de points, que `interval_set` ne sait pas écrire). Conséquence :
   une inéquation à exclusion périodique sur un domaine imposé BORNÉ est `complete`
   (`\tan x > 0` sur [0 ; π] → ]0 ; π/2[), `partial` seulement sur un domaine non borné ;
4. **le sens ne traverse pas une valeur interdite périodique** (`cutAtPeriodicExclusions`,
   `variations/monotonicity.ts`) : 1/cos²x est positive partout où elle est définie, et `tan x` était
   « croissante sur ℝ ». Un intervalle borné est coupé en chaque valeur interdite ; un intervalle non
   borné garde son sens sur l'intervalle de définition voisin de sa borne finie (ou de 0 sur ℝ :
   `tan x` croissante sur ]−π/2 ; π/2[), **inconnu** au-delà, avec un avertissement (« le sens de
   variation ne se conclut que sur chaque intervalle de définition, jamais sur leur réunion »).

Côté réciproque (`reciprocal/index.ts`, décision (5) de David) : quand aucun morceau listé n'a de
formule et que la commande proposée échouerait (`tan` sur ]−1 ; 4[, `sin` sur ]−1 ; 4[), aucune
commande n'est proposée — refus périodique honnête (« Sa réciproque y est la fonction arctan… »)
si f est périodique, conseil sans commande sinon.

Et : **un sens inconnu quelque part interdit tout extremum global** (`e^{−x} sin x` sur [0 ; +∞[
annonçait f(0) = 0 minimum ET maximum global). Le membre a + kT s'écrit par `periodicMember`
(`common/periodic-member.ts`, partagé avec l'énumération des zéros). Reste connu : un maximum
global atteint à la fois en un point intérieur et en une borne n'est donné qu'au point intérieur
(`3 cos 2x` sur [0 ; 2π] : π, pas 0 ni 2π). Tests : `variations/__tests__/periodique-non-borne.test.ts`
— oracle numérique, 55 fonctions × 7 domaines plus 4 domaines contenant une valeur interdite : tout
signe et tout sens affirmés vérifiés sur une grille, aucun sens à travers une valeur interdite,
chaque extremum vérifié (valeur, position, nature locale et globale), aucun extremum de la grille
manquant quand le tableau se conclut sur un domaine borné.

**Zéros périodiques d'un quotient, quartiques** (2026-10-19, suite). Quatre défauts, corrigés à la
cause :

1. **la famille périodique du numérateur traverse la décomposition rationnelle**
   (`solve/rational.ts`) : `N/D = 0` rendait les zéros d'une période de N (±π/2) sans
   `periodicSolutions`. Sur un domaine borné, 3π/2, 5π/2… manquaient : `cos x/(x² + 1)` restait de
   signe « inconnu » sur ]π/2 ; 2π], `1/sin x` et `ln(2 + sin x)` (f′ = cos x/(2 + sin x)) de sens
   « inconnu » sur [0 ; 2π] ; `cos x/eˣ` était « positive sur ]π/2 ; +∞[ » et « croissante sur
   [0 ; +∞[ » (faux). La famille n'est propagée que si numérateur et dénominateurs sont définis
   sur ℝ (`definedEverywhere` : sinon `cos x/√x` affichait des zéros en −π/2, −3π/2 et
   `cos x/tan x = 0` rendait « aucune solution » ET une famille) et qu'AUCUN membre n'annule un
   dénominateur, démontré en résolvant D = 0 (`familyAvoidsDenominators`) : pas de solution
   réelle (`x² + 1`, `2 + sin x`), solutions isolées hors famille, ou famille disjointe de périodes
   commensurables (`sin²x` : kπ). Sinon elle est d'abord privée des pôles par la brique
   `periodic-points` (V144, 2026-11-29 : `sin 2x / sin x` → π/2 + kπ, cf. « Solution isolée à côté
   d'une famille ») ; quand cette différence ne s'écrit pas, la famille est rendue à part,
   `droppedPeriodicSolutions` — jamais affichée comme ensemble de solutions — et le tableau de
   signes l'énumère membre à membre en ne gardant que ceux où l'expression est définie
   (`definedMemberFilter`, `sign/helpers/zeros.ts`) : `sin x/x` sur [0 ; 2π] a pour zéros π et
   2π (pas 0), `cos x/√x` sur [−5 ; 5] π/2 et 3π/2. Domaine de l'expression non déterminé : zéros
   non résolus, rien ne se conclut. Un contrôle numérique (« finie au membre et de part et
   d'autre ») a été essayé puis retiré : il gardait des membres où f n'est pas définie (0/0 de
   `sin 2x/(sin x·√(2 + sin x))` en π et 2π, `cos x/ln(sin x + 1)` en 3π/2). `2√(sin x)` sur
   [0 ; π] a pourtant un signe aujourd'hui (zéros 0 et π, positif entre) ;
2. **le premier membre de la famille au-delà d'une borne finie compte** (`familyBetweenKnownZeros`,
   `sign/helpers/zeros.ts`) : `ln(2 + sin x)` sur [0 ; +∞[ était « positif » sans aucun zéro (le
   solveur rend −π/2, hors du domaine), au lieu de 0 en 3π/2 ; `cos x/eˣ` sur [0 ; +∞[ se lit
   maintenant « décroissante sur [0 ; 3π/4[ », inconnu au-delà ;
3. **Ferrari** (`common/quartic-roots.ts`, `realQuarticRoots`, désormais partagé par
   `solve/solvers/quartic.ts` et `domain/preimage.ts`, qui en avaient chacun une copie) : la
   résolvante est écrite pour y = m/2, la factorisation employait y au lieu de m = 2y. Toute
   quartique non bicarrée une fois dépréciée (B ≠ 0) avait des racines fausses
   (x⁴ + x³ − 7x² − x + 6 = 0 rendait −3,13 ; −0,29 ; 0,15 ; 2,26), d'où les points critiques faux
   de `(x−1)²(x+2)³` : le tableau a maintenant un maximum en −1/5, un minimum en 1, rien en −2
   (zéro double de f′). Aucun discriminant n'est arrondi à zéro : une tolérance relative fondait
   deux racines proches (3 et 3,002) en une seule, ensuite écartée — « aucune racine réelle ». Un
   discriminant légèrement négatif (racine double à ~1e-8 près) donne deux candidats de part et
   d'autre du sommet ; chacun est poli par Newton sans s'éloigner (un pas pouvait sauter sur une
   autre racine) ; on ne fusionne qu'après, deux racines entre lesquelles P reste au niveau du
   bruit de calcul — la borne de Horner Σ|cₖ|·|x|ᵏ·ε, pas Σ|cₖ|·max(1, |x|)⁴, qui fondait
   1000 et 1001 et acceptait 7500 pour (x − 3)(x − 5000)(x − 10⁴)(x + 2·10⁴) — et une racine multiple est affinée comme racine simple d'une dérivée (5/3,
   triple, sortait doublée). Testé sur 200 quartiques tirées à graine fixe (racines simples,
   doubles, triples, proches en valeur relative, jusqu'à ±2·10⁴, facteur x² + 1) ;
4. **domaine de f non déterminé** (`ln(sin x)` : le domaine fourni est gardé tel quel) : un sens
   n'est affirmé que là où f est numériquement définie (`withoutClaimsWhereUndefined`,
   `variations/compute.ts`), et le signe de f′ s'étudie sur le domaine de f′ quand il est
   déterminé (`withinDerivativeDomain` : coupure en 0 pour cos x/sin x) ; `ln(sin x)` sur
   [0 ; 2π] était « décroissante sur ]3π/2 ; 2π] », où f n'existe pas. `ln(x + sin x)` sur
   [1 ; +∞[ reste inconnu : main concluait « croissante » par échantillonnage, non démontré.

Reste connu : `ln(2 + sin x)`, `1/(2 + cos x)`, `√(2 + cos x)` sur ℝ sont refusées (domaine
2 + sin x > 0 non déterminé) ; `1/sin x` sur ℝ a un signe « inconnu » partout (pôles périodiques non
découpés) ; sur un domaine fourni BRUT qui déborde l'ensemble de définition, le tableau de signes
ne coupe pas aux valeurs interdites non périodiques (`cos x/ln x` sur [−π ; π] : pas de coupure
en 1) ni ne retire ce qui sort du domaine (`ln(sin x)` « négatif » sur ]π ; 2π[) — les appelants
passent l'ensemble d'étude restreint ; `cos x/(x² + 1)` a des variations non résolues (tan x = −2x/(x² + 1), honnête). Tests :
`solve/__tests__/rational.test.ts`, `solve/__tests__/quartic.test.ts`,
`domain/__tests__/preimage-quartic.test.ts`, `variations/__tests__/periodique-non-borne.test.ts`.

_Vérifié le 2026-12-08._

### Carte du code

| Fichier              | Rôle                                                                                                                                                                                                                                                              |
| -------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `index.ts`           | point d'entrée du module                                                                                                                                                                                                                                          |
| `factor.ts`          | `factorPolynomial` et ses types (`Factorization`, `IntegerFactor`, `SurdFactor`), les bornes                                                                                                                                                                      |
| `render.ts`          | `factorizationToNode` : la factorisation en `MathNode`                                                                                                                                                                                                            |
| `polynomial.ts`      | `Poly` (coefficients `Rational` par degré croissant), arithmétique, `deflate`, lecteur `toRationalFunction` — repris de `domain/exact-roots.ts` ; `toPolynomial` (dénominateur constant exigé), `divideOutRoot` (division par (x − r) avec multiplicité)          |
| `rational-roots.ts`  | `extractRationalRoots` : x = 0 puis ±p/q, avec multiplicités — repris de `domain/exact-roots.ts`                                                                                                                                                                  |
| `quadratic.ts`       | `discriminant` (Δ exact, partagé avec les stratégies) ; `quadraticRootParts` : racine double, racines rationnelles ou `centre ± écart·√m` — repris de `domain/exact-roots.ts`                                                                                     |
| `polynomial-node.ts` | `polynomialNode`, `monomialNode`, `integerNode` : un polynôme entier en nœud, négatifs en soustractions — repris de `normal/rules/trig-multiple-arcs.ts` ; `rationalPolynomialNode` (coefficients rationnels)                                                     |
| `common-root.ts`     | `divideOutCommonRoot` : sortir de N et D le facteur **entier** `q·x − p` de la racine p/q (`2x − 1`, pas `x − 1/2`), fraction restante réduite de son contenu (`(2x + 2)/2` → `x + 1`) ; `linearFactorText` (`(2x − 1)`, `(x − 1)²`, texte sans LaTeX) — K21, V23 |

`factor.ts` exporte aussi `compareFactors` (l'ordre des facteurs, réutilisé par les stratégies) et
`primitivePart` (contenu et partie primitive entière). `common-root.ts` exporte aussi
`integerLinearFactorNode`, le facteur entier `q·x − p` en nœud (`2x - 1`), lu par l'intégration
(éléments simples, dénominateur du second degré, `pedagogical-integration/`) et par
`pedagogical-limits/`. `MAX_DIVISOR_SEARCH` est exportée de `rational-roots.ts`, les autres bornes
de `factor.ts` (`MAX_FACTOR_DEGREE` vaut `MAX_POLYNOMIAL_DEGREE` de `polynomial.ts`).

`domain/exact-roots.ts` et `normal/rules/trig-multiple-arcs.ts` importent ces pièces de
`factor/` : aucune copie.

_Vérifié le 2026-12-08._

### Le noyau

`factorPolynomial(node, variable, { field?: 'Q' | 'R' })` lit `node` comme un polynôme en
`variable` à coefficients rationnels exacts (la forme d'entrée n'importe pas :
`(2x+1)^2-(x-3)^2` est lu `3x² + 10x − 8`) et rend `P = constant × Π factors^multiplicité × rest` :

- `constant` : le contenu, avec son signe (`Rational`) ;
- `factors` : irréductibles dans le corps demandé, à coefficients **entiers primitifs**,
  dominant > 0 (`IntegerFactor`, coefficients par degré croissant), ou, dans ℝ, `x − (c ± e√m)`
  (`SurdFactor`) ;
- `rest` : la partie de degré ≥ 3 non décomposée, ou `null` ; **sans racine rationnelle quand `complete` vaut `true`** ;
- `complete` : `false` quand une borne a coupé le travail (le produit reste exact). `true` ne veut pas dire « irréductible » : `rest` est sans racine rationnelle, mais peut encore se factoriser (`x^8-1` laisse `x^6+x^4+x^2+1`).

Corps : `Q` (défaut), racines rationnelles seulement ; `R`, un facteur de degré 2 à Δ > 0 non
carré se scinde (`x^2-2x-1` → `(x-1-√2)(x-1+√2)`, le dominant `a` en constante) ; Δ < 0 reste
irréductible dans les deux.

`factorizationToNode` écrit le produit par la fabrique, coefficients entiers dès que possible
(`2x^2+x-3` → `(x-1)(2x+3)`, jamais `2(x+3/2)(x-1)`), sans littéral négatif, les sommes entre
parenthèses de regroupement, la constante −1 en signe (`-(x-3)(x+3)`). Ordre des facteurs,
déterministe et sans valeur de produit : premier degré par |racine| croissante, la racine
positive d'abord (donc `x` en tête) ; puis les facteurs irrationnels ; puis le degré 2 ; le reste
en dernier.

**Hors champ → `null`, sans lever** : pas un polynôme en la variable (`xe^x-e^x`, `\sin x`,
`\frac{1}{x}`), coefficient non rationnel ou symbolique (`\sqrt2 x`, `ax+ay` en x), degré au-delà
de la borne. Ces cas relèvent de la passe de motifs de `factored` (facteur commun non
polynomial, plusieurs lettres).

**Bornes** (constantes exportées) :

| Borne                          | Valeur | Au-delà                                                                                              |
| ------------------------------ | ------ | ---------------------------------------------------------------------------------------------------- |
| `MAX_FACTOR_DEGREE`            | 8      | `null` (borne du lecteur `toRationalFunction`, `domain` aussi)                                       |
| `MAX_DIVISOR_SEARCH`           | 10⁶    | \|a₀\| ou \|aₙ\| plus grand : pas de recherche ±p/q, `complete = false` si le reste est de degré ≥ 3 |
| `MAX_RATIONAL_ROOT_CANDIDATES` | 1 000  | candidats rangés par hauteur, les suivants pas essayés, `complete = false`                           |
| `MAX_RADICAND`                 | 10¹⁰   | ℝ seulement : le facteur de degré 2 n'est pas scindé, `complete = false`                             |

Un reste de degré 2 est toujours tranché exactement par Δ (racine carrée entière de Newton),
même au-delà de ces bornes : `1000000000000x^2-1` → `(1000000x-1)(1000000x+1)`. (Écrit
`10^{12}x^2-1`, le coefficient n'est pas lu : un exposant au-delà de `MAX_POLYNOMIAL_DEGREE` rend
`null`, même sur une base constante.)

**Limites assumées du lot 1** : pas de recherche de facteur de degré 2 dans un reste de degré ≥ 3
(`x^8-1` → `(x-1)(x+1)(x^6+x^4+x^2+1)`, `x^4+4` reste) ; pas de décomposition sans carré
(`(x^2+1)^2` développé reste entier) ; dans ℝ, seul le degré 2 se scinde (ni `x^3-2`, ni le
bicarré `x^4-5x^2+6`, que `domain` sait pourtant résoudre).

Tests : `factor/__tests__/factor-core.test.ts` (panel de l'ADR, ℝ, hors champ, bornes ; chaque
rendu comparé à l'entrée par `areEquivalent`).

_Vérifié le 2026-12-08._

### Les stratégies de `factoriser` (lot 2)

Le noyau trouve, la stratégie **raconte** : chaque étape porte un nom de règle, un titre français
(`pedagogical-simplify/descriptions-fr.ts`) et l'expression avant / après. Deux fichiers :

| Fichier (`pedagogical-simplify/`)            | Rôle                                                                                                                                                                                                                                                                                                       |
| -------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `factor-strategies.ts`                       | `runFactoriserStrategies` : l'enchaînement, le produit en cours (`ProductView`), la réduction des facteurs, Δ (`analyzeTrinomial`), la racine évidente (`evidentRoot`), la stratégie 6                                                                                                                     |
| `pedagogical-rules/polynomial-identities.ts` | lecture d'un polynôme **tel qu'écrit** (`readWrittenPolynomial` : réduit ? développable ?), identités par coefficients (`polynomialIdentity`), et `factoriserIdentityRules` : les quatre règles numériques de `algebraicFactoringRules` relues par coefficients, **mêmes noms**, pour `factored` seulement |

**Enchaînement**, la suivante si la précédente ne factorise pas :

- **1 · facteur commun**, **2 · identité remarquable** (coefficients compris : `4x^2-25` →
  « On reconnaît a² − b² avec a = 2x et b = 5 » → `(2x-5)(2x+5)`), **3 · facteur commun puis
  identité** (`2x^2-8` → `2(x^2-4)` → `2(x-2)(x+2)`) : d'abord sur l'expression telle
  qu'écrite, par la passe de motifs (`commonFactorRules`, `factoriserIdentityRules`, contenu des
  sommes maximales) ; puis sur chaque facteur polynomial du produit obtenu, **réduit** s'il le
  faut (étape `reduce-factors`, « On réduit chaque facteur » : `(2x+1)^2-(x-3)^2` →
  `(3x-2)(x+4)`) ;
- **4 · racines du trinôme** (lycée) : « On calcule Δ = 25 : deux racines, x₁ = 1 et x₂ = −3/2 »
  → `2(x-1)(x+3/2)` (`trinomial-roots`), puis `(x-1)(2x+3)` (`trinomial-integer-form`) ; une
  seule ligne si les racines sont entières ; racines irrationnelles comprises
  (`x^2-2x-1` → `(x-1-√2)(x-1+√2)`) ;
- **5 · racine évidente** (lycée, degré ≥ 3, essais ±1, ±2, ±3) puis division
  (`evident-root`) : `x^3-6x^2+11x-6` → `(x-1)(x^2-5x+6)` → `(x-1)(x-2)(x-3)` ;
- **6 · développer pour refactoriser**, en dernier recours, sur une somme qui contient un produit
  de sommes : le développement tient en **une** étape (`develop-to-factor`, « On développe et
  on réduit »), jetée si rien ne factorise ensuite (l'expression rendue est alors l'entrée). Au
  collège, seules 1 à 3 peuvent conclure (`x(x+1)-6` reste inchangé ; `x(4x+4)+1` →
  `(2x+1)^2`).

a² − b² se lit aussi écrit constante devant, aux deux niveaux et avant Δ : `9-x^2` → « a = 3 et
b = x » → `(3-x)(3+x)` ; `-x^3+x` → `x(1-x)(1+x)`. **Chaque étape part exactement de la ligne
précédente**, et la dernière ligne est le résultat (test d'invariant) : la réduction d'un facteur
(`(x+3)-x` → 3) est une étape, la mise au propre finale (ordre du noyau, `tidy` des facteurs
écrits) se fait dans la dernière étape, les parenthèses doubles `3((2x-1)(2x+1))` sont retirées
(`flattenGroupedProducts`). `x-x` → `0`.

**Niveau** : `college` → 1, 2, 3, 6 ; `lycee` et `superieur` → toutes (pas de distinction 1re /
terminale). **Ordre des facteurs** : celui du noyau (`compareFactors`) partout où le produit
n'a que des facteurs polynomiaux réduits ; les facteurs non polynomiaux suivent, dans l'ordre
écrit (`x^2e^x-4e^x` → `(x-2)(x+2)e^x`). Une entrée déjà produit sans étape n'est pas réordonnée
(`(x+1)(x-1)` reste tel quel).

**Champ** : un polynôme d'**une** lettre (`soleVariable` ; `e` est une constante). Plusieurs
lettres (`x^2-y^2`, `ax+ay`) : la seule passe de motifs, comme avant. « Factorisé » veut dire une
étape de factorisation **et** un résultat qui n'est plus une somme. Aucune stratégie ne conclut
« ne se factorise pas » : rien ne bouge, sans phrase.

**Limites** : la stratégie 6 ne s'applique qu'à l'expression entière (`runFactoriserStrategies`,
et seulement sur une somme ; `2x(x+1)-12` n'en a pas besoin : le facteur commun rend déjà
`2(x^2+x-6)`, que Δ finit au lycée en `2(x-2)(x+3)`) ; un facteur à coefficients non entiers (`x/2 - 1/4`) n'est pas
repris par les stratégies ; une identité ne se lit que sur une partie primitive (`4x^2-16` passe
d'abord par `4(x^2-4)`).

Tests : `pedagogical-simplify/__tests__/factoriser-strategies.test.ts` (rendu, `areEquivalent` de
chaque étape avec l'entrée, suite des règles, titres, collège et lycée, atelier).

_Vérifié le 2026-12-08._

### Les étapes de « développer » (`expand-steps.ts`)

**Une intention, une seule rédaction** (décision de David du 2026-10-14, option B) : tout chemin qui
montre à un élève les étapes de l'intention `expanded` passe par `explainExpansion`
(`expand-explained.ts`) — le « Comment ? » de `.développer` (atelier), les corrections d'exercices
générées (`generatedSteps: { kind: 'simplify', intent: 'expanded' }`, `correction-generator.ts`)
et la démo du module (`demo-helpers.ts`, script `pedagogical-simplify-demo`). Son chemin : valeurs
remarquables d'abord, avec leur étape (`generateRemarkableValueSteps` : `(x + cos(π/3))²` se
développe comme `(x + 1/2)²`) → résultat du pipeline (`-(x+1)` écrit `-1(x+1)`, parenthèses de tête retirées) → `orderExpanded` → décimaux
(un décimal écrit dans l'expression, ou `decimal: true` pour le mode décimal de l'atelier ; sinon
des fractions) → `writeExpandSteps` → rendu détaillé et résumé au niveau demandé. Trois issues :
`expanded` (réponse, étapes ou `null`), `unchanged` (rien à développer), `unfinished` (réponse que
le pipeline n'a pas su finir, `2 x 1`). Les exceptions du pipeline remontent à l'appelant. Le
générateur de corrections retombe en silence sur le mode A pour une relation, `unchanged`,
`unfinished` ou des étapes `null` — jamais sur la trace.

L'ancienne trace (passe `normalize`) répétait la même ligne, collait les produits (`2 x 1`) et
cachait la distribution ; depuis normalize-usages, le pipeline ne rend plus qu'une étape `expand`.
Ce n'est pas un moteur de plus (ADR 0007) : `writeExpandSteps(node, answer, { format })` **reçoit**
la réponse — le résultat de `expanded` (`expand`), que l'intégration et la stratégie 6 emploient
tel quel, rangé par
`orderExpanded` (`expand-order.ts`, l'ordre du manuel : puissances décroissantes de x, sinon
alphabétique, lettres indicées comprises — pour une somme de **monômes** seulement ; un terme sans
degré, `eˣ`, `√x`, garde l'ordre du module ; avec `i`, les termes sans i d'abord : `(x+iy)²` →
`x² − y² + 2ixy`, D64, David, 2026-12-26 ; i² est calculé au numérateur d'une fraction aussi :
`(x+i/2)²` → `x² − 1/4 + ix`, V411 ; au dénominateur de même, V427, comme les racines d'entiers et
les exponentielles d'un numérateur : `((√6+√2)/4)²` → `1/2 + √3/4`, V426) — et rédige le chemin jusqu'à elle.

Chaque terme de la somme principale se lit comme un produit (`readChunk` : signe, facteurs simples,
sommes entre parenthèses et leur puissance). Puis des phases, la première qui s'applique faisant la
ligne, pour tous les termes où elle vaut : cube → carré × parenthèse ; identités remarquables (une
seule : ligne à ×, puis « On calcule chaque terme ») ; réduction d'une parenthèse d'un produit ;
double distribution (ligne à ×, puis « On calcule chaque produit ») ; facteur et signe − devant une
parenthèse ; enfin la ligne jusqu'à la réponse (`closingOf`) : « On réduit » si des termes se
regroupent, « On ordonne les termes » si seul l'ordre change dans une somme de monômes, l'ordre du
module fondu dans la ligne précédente, « On écrit chaque terme avec son coefficient » ou « On
calcule chaque terme » si un terme change d'écriture. Exposant ≥ 4 : une seule ligne. Une division
par un nombre se lit comme un facteur `1/n` (« On distribue ½ »). Chaque terme
est calculé par `expandedForm` (`expand.ts`, le moteur de la réponse) ; chaque image est vérifiée par `areEquivalent`, sauf la réponse reçue ; jamais deux images
identiques de suite ; `format` (les décimaux de l'atelier) s'applique à chaque image, la dernière
comprise. La version résumée fond chaque ligne à × dans le calcul qui la suit. Ce qui ne se lit pas
(somme sous une fonction, une racine, dans un exposant ou une fraction à dénominateur littéral, qui s'y
développerait — `√(2(x+1))` ; plus de `MAX_PRODUCTS` produits sur une ligne) rend `null` : pas d'étapes, la
réponse reste. Un terme dont la somme intérieure reste telle qu'écrite au développement (`1/(n+1)`,
`0,8^{n+1}`, `√(x+1)` : `isInert`, `expand-steps.ts`) se lit comme un terme ordinaire, et la somme qui le
porte se rédige (`3(n+1) − 1/(n+1)`, `.simplifier u_{n+1} − u_n`, chantier `fusion-moteurs`, 2026-12-13). Titres : la `description` de
chaque étape ; « pourquoi » : règles `expand-*` de `descriptions-fr.ts`.

Les deux instantanés qui figeaient l'ancienne trace (`pedagogical-simplify-demo`,
`questions/generated-steps-demo`) figent la rédaction.

Tests : `pedagogical-simplify/__tests__/expand-steps.test.ts` (équivalence de chaque image),
`expand-explained.test.ts` (trois issues, réponse = résultat rangé, décimaux, niveau),
`atelier/__tests__/developper-commande.test.ts` (titres et images rendus, résumé),
`questions/generator/__tests__/correction-developper.test.ts` (la correction d'exercice montre la
même rédaction que l'atelier ; repli au mode A), `__tests__/prose-maths-delimitees.test.ts` (titres
à maths entre `$…$`), `developper-sans-normalize.test.ts` (Q1-Q3 de normalize-usages : fractions,
division par un nombre, identités).

_Vérifié le 2026-12-08._

## Les nœuds

31 variantes dans `types.ts`, discriminées par `type` :

| Famille    | `type`                                                                                                                                      |
| ---------- | ------------------------------------------------------------------------------------------------------------------------------------------- |
| feuilles   | `number`, `variable`, `greek`, `symbol`, `constant` (`euler`, `pi`), `hole` (trou d'exercice), `segmentLength` (`AB`), `figureName` (`ABC`) |
| opérations | `addition`, `subtraction`, `multiplication`, `division`, `opposite`, `positive`                                                             |
| structure  | `delimiter`, `subscript`, `superscript`, `function`                                                                                         |
| relations  | `relation`, `boolean`, `logical`, `logical-not`                                                                                             |
| domaines   | `unit`, `percentage`, `matrix`, `composition`, `complex`, `infinity`, `signed-zero`, `limit`, `piecewise`                                   |

- `multiplication.displayStyle` : `'implicit' | 'dot' | 'cross' | 'star'` ;
  `division.displayStyle` : `'fraction' | 'inline' | 'ratio'`. Le style ne change pas la
  valeur, il change l'écriture (et donc `checkForm`).
- `NodeMetadata` (couleur, style, annotation) : indications de rendu, jamais de sens
  mathématique ; rendues par `LatexGenerator` avec `renderMetadata: true`.
- `function` porte `name`, `args`, et en option `power` (`\sin^2 x`) et `base`
  (indice de racine `\sqrt[3]{x}`, base de logarithme).
- **Longueurs de segments** (2026-10-12, chantier clos : [journal](../../archive/wip/longueurs-segments-progress.md)) :
  `segmentLength` porte deux `PointName` (`{ letter, primes, index? }` : `A`, `A'`, `A_1`) dans
  l'ordre écrit ; `figureName` (`ABC`, trois points ou plus) s'affiche tel quel et ne se calcule
  pas. Le parseur LaTeX (Pratt et rd) les lit selon l'option **`capitalPairs`**, transmise aussi
  par `areEquivalent` (`math/index.ts`) et `checkForm` : `'product'` (défaut,
  `DEFAULT_CAPITAL_PAIRS`, décision Q-M : seuls les questions, les exercices (selon leur thème)
  et `/dev/structure` demandent la longueur) — l'arbre d'avant, à l'identique ; `'length'` — deux majuscules **collées dans la source**, primes
  et indices compris (`AB`, `A'B'`, `A^{\prime}B^{\prime}`, `A_1B_1`) ; `A B` (espace), `x_{AB}`
  (indice) et les minuscules restent des produits (empreinte de 4 122 chaînes, dont environ 2 400 formules, `parser/latex/__tests__/capital-pairs-empreinte.test.ts`). Lecture
  sur les jetons : `parser/latex/point-names.ts`, qui fournit aussi `separateSpacedCapitals` :
  `stripLatexSpacing` et `removeSpaces` gardent une espace entre deux majuscules (`A\,B` reste
  un produit). `toLatex` écrit `AB`, `A'_{1}B` (relu à
  l'identique). **Calcul** (lot 2, toujours en mode `'length'`) : la longueur
  est un facteur symbolique de `normalize` dont l'identité est la paire de points triée
  (`hashMathNode`) — `AB` = `BA`, `3AB+2BA` → `5AB` (ordre de la première écriture gardé) ;
  `getVariables` la nomme une fois, comme sa première écriture ; `substitute`/`containsVariable`/
  `differentiate` l'acceptent sous `AB` ou `BA` ; `solve` change toutes les longueurs en variables
  (paire triée) puis les rend écrites comme l'élève (Thalès, Pythagore littéraux) ; sans valeur, `evaluate()` la dit
  `unevaluable` en français ; `checkForm` laisse libre l'ordre des points, les parenthèses
  autour d'une longueur seule et le `×` entre deux longueurs (`unifySegmentNotationAST`). Un nom de figure (`ABC`) n'est équivalent qu'à la même
  écriture et est refusé par `evaluate()` et `checkForm`, avec le message de `figureNameRefusal`
  (`common/segment-names.ts`). **Positivité** (lot Q-F, 2026-10-12) : une longueur entre deux
  points distincts est **strictement positive** par défaut — `numtype` la type en réel positif
  (`inferSegmentLengthType`, `numtype/rules/literals.ts`), sauf hypothèse déclarée sur `AB`/`BA`
  (priorité) ou points identiques (`AA` vaut 0 : rien n'est supposé, `isDegenerateSegment`).
  `areEquivalent` et `rewrite` posent l'oracle des hypothèses (`assumptionOracle(…, [a, b])`,
  `segmentLengthOracle`) dès qu'une longueur est mentionnée : `√(AB²)` → `AB`, `|AB|` → `AB` ;
  `solve` ne garde que les valeurs positives d'une longueur inconnue (domaine ]0 ; +∞[, sauf
  domaine passé par l'appelant) et écrit `√(−c/a)` pour `a·L² + c = 0` (Pythagore littéral →
  `√(AC² + BC²)`, aucune solution si `−c/a` est négatif ou nul : `AB² = −CD²`) ; les quatre
  intentions pédagogiques commencent par l'étape `length-radical` (`√(9AB²)` → `3AB`). Non-régression : 3 327 saisies du corpus en produit et 3 143 sans longueur
  en mode longueur, `simplify`/`solve`/`areEquivalent` identiques avant/après (mesure ponctuelle
  sans test, non vérifié le 2026-12-08).
  **Lecture** (lot 4) : `structureFromLatex(latex, { capitalPairs })`
  (sans option : le parseur par défaut, produit) ; une longueur est une feuille de genre `length`
  (un bloc, comme une lettre), lue « la longueur AB » (mot du dictionnaire `longueur`) ; un nom
  de figure rend `{ status: 'figureName', message }` (message de `figureNameRefusal`), sans
  lecture. En mode produit, lectures identiques à avant (empreinte des 200 saisies du corpus,
  `structure/__tests__/reading-mode-produit.test.ts`). **Syntaxe maison** (lot 5) : `parseCustom`
  et ses variantes (Pratt et rd) prennent la même option `capitalPairs` (défaut `'product'`), avec
  les mêmes règles et le même scanner de jetons (`scanPointNames`, réglage
  `bareMultiDigitIndex` : `A_12B` a l'indice 12, comme `x_12`) ; `toCustom` relu en mode longueur
  rend le même arbre. Non-régression : empreinte de 1 299 saisies (dont les 678 formules `~…~` à
  majuscules des exercices de prod, 355 à majuscules collées) identique sans option et en
  produit, et aucune saisie lisible en produit ne devient une erreur en longueur
  (`parser/custom/__tests__/capital-pairs-empreinte.test.ts`).
- **Noms indicés** (2026-10-19, relevé de l'atelier) : `a_1`, `a_{12}`, `\alpha_1` — une lettre
  latine (`variable`) ou grecque (`greek`, nommée `alpha_1`) munie d'un indice ENTIER — sont UN nom
  (`indexedNameOf`, `common/indexed-names.ts`). L'indice reste tel qu'écrit : `a_{01}` et `a_1`
  sont deux noms. L'arbre reste un `subscript` ; `substitute` le remplace en entier par la liaison
  `a_1`, et la liaison `a` ne touche plus sa base (avant : `a = 10` faisait `10_1`, que rien ne
  lisait). Un seul masquage, `hideIndexedNames` / `revealIndexedNames` (avec un filtre : l'atelier
  y laisse `u_3`, terme d'une suite), sert `substitute`, `hasAllBindings`, `getMissingBindings`,
  la liste « (variables: a_1, x) » du REPL web et `variablesOf` (`atelier/parse.ts`). Un indice non
  entier (`x_n`, `u_{n+1}`) n'est pas un nom : sa base se remplace comme avant. ⚠️ `getVariables`
  rend toujours la base (`a`) : ses quelque 290 appels (≈ 110 fichiers : solveur, validation des réponses…) n'ont pas été
  revus pour un changement de sens. **Le pipeline de la console** (`cli/core/pipeline.ts`, `parse`,
  2026-10-19) lit chaque nom indicé LATIN comme une variable entière `x_1` (`hideIndexedNames`) :
  dans le REPL et les commandes (`.variations`, `.solve`, `.integrate`, `.eval`, `.diff`…),
  `x_1` est donc une autre lettre que x, comme `a`. Le grec indicé reste un `subscript`.
  `toLatex` écrit une telle variable `x_1`, `a_{12}` (`indexedVariableLatex`), plus `\mathit{x_1}`.
  **`solve` (l'API) aplatit aussi les inconnues indicées** (V13, 2026-11-01) : `indexVariables`
  (`eval/index-variables.ts`, partagée avec la console) fait de `x_1`, `u_n`, `u_{n+1}`, `e_1` UNE
  variable nommée par son LaTeX ; `solve` résout puis rend l'indice tel qu'écrit dans les
  solutions, conditions, familles périodiques et étapes (`withIndexedRestored`). `variable: 'x_1'`
  nomme l'inconnue ; une variable demandée qui disparaîtrait à l'aplatissement (`x` pour
  `x_1 = 2`) garde l'arbre d'origine. Les filtres de noms `e`, `i`, `pi` sur `getVariables`
  (console, `atelier/solve-steps.ts`, `constantNames` de `questions/calculus/calculus-reading.ts`)
  sont retirés (L22) : le parseur lit déjà `e`, `i`, `π` en constantes, ces filtres ne voyaient
  plus que des bases indicées (`e_1` → `e`).
  `.variations` ne conclut pas sur un sens indéterminé : tous les intervalles « ? » → « Signe …
  et sens de variation : non déterminés » et « Extrema : non déterminés » ; des « ? » parmi des
  sens connus, sans extremum trouvé → « Extrema : non déterminés », jamais « aucun ».

_Vérifié le 2026-12-08._

## Invariants structurels non évidents

1. **Pas de nombre négatif littéral.** `number('-5')` **lève une exception** (`factory.ts`) ;
   écrire `opposite(number('5'))`, ou `numericNode(-5)` (`common/numeric.ts`) quand la
   valeur vient d'un calcul. `isMinusOne` ne reconnaît que `opposite(number('1'))`. Garde :
   `__tests__/no-negative-number-node.test.ts`. Dans `NormalForm`, en revanche, le signe
   vit dans le numérateur rationnel.
2. **Les nombres sont des chaînes** (`NumberNode.value: string`) : l'écriture de l'élève
   est conservée, pas de dérive flottante. `number(3)` accepte un nombre et le convertit.
3. **Nœuds immuables, par convention.** Champs `readonly`, aucun `Object.freeze` :
   toute transformation rend un nouvel arbre (`mapNode`, constructeurs). Des littéraux
   `{ type: … }` construits à la main existent hors de `factory.ts` : ils contournent la
   garde de `number()`, ne pas en ajouter.
4. **Les parenthèses sont une frontière.** `flattenSumShallow`/`flattenProductShallow`
   s'arrêtent aux `delimiter` : `a+(b+c)` a deux termes. Donc les motifs `P.sum`/`P.prod`
   ne voient pas à travers une parenthèse, et `P.add` ne filtre pas `(a+b)`.
5. **Arbres binaires, aplatis à la demande.** `unflattenSum` reconstruit à gauche
   (`((a−b)+c)`) ; dans un produit aplati, chaque facteur garde le style de son `×`.
   Une chaîne `a < b < c` est une `relation` imbriquée à gauche.
6. **Une valeur, plusieurs représentations** — la source n° 1 des règles mortes :
   - `-3y` se lit `opposite(3)·y`, **pas** `opposite(3·y)`. Ne pas « corriger » le parseur
     sans étude d'impact large : concevoir l'analyse pour les deux formes ;
   - la lettre `e` est la **constante** `euler` dans les quatre parseurs (LaTeX et custom,
     pratt et rd), comme `\pi` est `constant` — **sauf suivie d'un indice** : `e_1`, `e_n`
     restent des variables indicées. `toLatex(euler())` écrit `\exponentialE` (MathLive et le
     parseur le relisent), `toCustom` écrit `e` ;
   - la lettre `i` est l'**unité imaginaire** `complex(0, 1)` (`imaginaryUnit()`,
     `isImaginaryUnit`) dans les quatre parseurs, comme `\imaginaryI` et `\mathrm{i}` —
     **sauf dans un indice** (`u_i`, `x_{i+1}`, `x_{2i}` : un rang) **ou suivie d'un indice**
     (`i_1`, `i_{n}`) : là, une variable. `toLatex` écrit `\imaginaryI`, `toCustom` écrit `i`.
     Une `variable('i')` est donc toujours une vraie variable : rien ne la lit comme l'imaginaire
     (ni `normalize`, ni `evaluate`) ; `tidy` range `i` comme π et `e`, devant les lettres
     (`x i` → `i x`, `\pi i` → `i\pi`). Les deux parseurs LaTeX (pratt et rd) lisent
     `\imaginaryI` et `\exponentialE` (L21, 2026-11-01) ;
   - calculer « par rapport à `e` » ou « à `i` » (intégrer, dériver, résoudre, limite, Taylor,
     variations, `; e` / `pour i` en CLI) est **refusé** : « e est la constante d'Euler, pas une
     variable », « i est l'unité imaginaire, pas une variable » (`reservedVariableRefusal`,
     `common/reserved-letters.ts`), sauf si l'arbre contient une variable de ce nom (base
     indicée `e_1`, `i_1`, ou `i` dans un indice) ;
   - **le signe d'une constante se lit sur sa valeur, pas sur son type** : `-\frac23` est
     `opposite(division)`, `\frac{-3}{4}` une division, `-0.5` devient `-\dfrac12` après
     `canonicalForm`, `-\sqrt2` un opposé de racine. `literalNumberValue` ne voit que `number` et
     `opposite(number)` : pour décider d'un signe (sens d'une inéquation, tableau de signes),
     `constantSign` (`common/constant-sign.ts` : rationnel exact, sinon valeur approchée hors
     d'une marge de 10⁻⁹, `null` si indécidable). Écart V36 : `-\dfrac{2}{3}x+1<5` concluait
     x < −6 ;
   - `\sin^2 x` est une `function` avec `power`, `(\sin x)^2` un `superscript` ;
   - la virgule : MathLive écrit `3{,}14` (lu `3.14`) ; la virgule nue passe par
     `decimal-comma.ts` ;
   - **pas de notation scientifique en LaTeX** (pratt et rd, tokenizer commun
     `parser/latex/tokenizer.ts`) : `3e-2` se lit 3e − 2, `3E-2` 3E − 2 (variable `E`), et
     `2e3` est refusé comme `2e 3` (« nombre écrit après un facteur »). La syntaxe custom la
     garde : `parseCustom('1e5')` = 100 000. En sens inverse, `toLatex` d'un `number` dont la
     chaîne est en notation scientifique JS (`String(1e-7)` = `'1e-7'`, `'1e+21'`) écrit
     `10^{-7}`, `1.5 \times 10^{-7}` (réécriture avant rendu dans `latex-generator.ts`, les
     parenthèses se décident sur la forme écrite : `\left( 10^{-7} \right)^2`, plus deux cas
     posés par la passe — facteur de droite d'un produit implicite, `\pi \left( 10^{-7} \right)`,
     et dénominateur d'une division en ligne, `\pi / \left( 1.5 \times 10^{-7} \right)`) ;
     `toCustom` garde `1e-7`. `{{eval:…}}` (`evaluateAstWithModifiers`) n'écrit pas non plus la
     notation JS : voir [ubumark.md](../ubumark.md#paramétrage-modèles-de-question).
     Toujours tester une règle ou une analyse **sur une entrée parsée**.
7. **Plafonds du parseur** (`parser/security.ts`) : 10 000 caractères **avant** l'analyse ;
   profondeur d'AST 100 et 10 000 nœuds **après**. Une imbrication de quelques milliers de
   niveaux (parenthèses, `-` répétés, `\sqrt`, `\sin`, valeurs absolues) fait déborder la pile
   du parseur récursif avant le contrôle d'AST : aux huit entrées des quatre parseurs,
   `guardStackDepth` convertit ce `RangeError` (« call stack ») en
   `SecurityError('…', 'AST_TOO_DEEP')`. Compter les délimiteurs avant l'analyse ne couvrait
   que `( [ {` et refusait à tort les unions d'intervalles à la française (`[0;1[`).
8. **`compile()` est la seule génération de code** (`eval/compile.ts`) : jamais `eval`
   ni `new Function`.
9. **Ne pas ré-exporter `technical-renderer.ts` depuis
   `common/index.ts`** : un ordre de chargement casse des dizaines de tests de continuité.
   L'importer par son chemin (commentaire en tête de `common/index.ts`).
10. **Le mode décimal calcule en fractions exactes, pas en flottants.** `evaluateToRational`
    (`eval/evaluate.ts`, derrière `evaluate` en mode décimal, `evaluateNodeToApproximatedNumber` et
    `evaluateNodeToRational`) rend un `Rational` en BigInt : `0.1 + 0.2` vaut exactement 3/10. π, e,
    les fonctions transcendantes et les puissances non entières y entrent **par leur flottant**
    (`floatToRational`, environ 16 chiffres significatifs : π = 3141592653589793/10¹⁵) ; le
    résultat n'est exact que si aucun d'eux n'est entré. Les termes peuvent être géants pour une
    valeur ordinaire ((1001/1000)¹⁰⁰⁰ : 3001 chiffres en haut et en bas, pour 2,7169) : **jamais
    `Number(n) / Number(d)`** (NaN dès que les termes dépassent 10³⁰⁸), toujours `rationalToNumber`
    (`normal/rational.ts`), qui calcule alors le quotient en entiers (mesuré le 2026-10-11 : la
    suite qui tend vers e, les intérêts composés et π²⁰ rendaient NaN ou Infinity).
    Une puissance entière est exacte jusqu'à l'exposant 1000 (`MAX_EXACT_INTEGER_EXPONENT`,
    `eval/evaluate.ts`) ; au-delà, par le flottant, et une valeur qui en sort (0 pour une base
    non nulle, ±Infinity) est refusée (« Valeur hors d'échelle… ») plutôt que rendue comme 0.
    ⚠️ Ne pas relever ce plafond : à 10 000, e et π (fractions de 16 chiffres) donnaient des
    fractions de centaines de milliers de bits, puis des pgcd de plusieurs secondes
    (`.variations e^{-2x^2}` : 5,7 s ; mesuré le 2026-10-12, pgcd d'Euclide). Le pgcd (`gcd`,
    `normal/rational.ts`) est celui de **Lehmer** au-delà de 64 bits (Knuth, algorithme L) : 1,7 s
    → 0,4 s pour deux entiers de 40 000 chiffres, toujours quadratique. `normalize`, `tidy` et
    `rational()` en calculent sur les grandes fractions. Le calcul en fractions d'`evaluate`
    (`evaluateToRational`) additionne et multiplie par `addReduced`, `mulReduced`… (Henrici, Knuth
    4.5.1 : le pgcd porte sur les termes, pas sur le résultat) — ⚠️ **seulement sur des fractions
    déjà réduites** : le dépôt construit des rationnels à la main sans les réduire, et
    `addRational` & co. gardent leur réduction complète. Une somme de cinq fractions de 9 000
    chiffres : 4,1 s → 71 ms. `powRational` calcule `nᵏ / dᵏ`
    par la puissance native de BigInt : une fraction irréductible élevée à une puissance le reste
    ((101/100)¹⁰⁰⁰⁰⁰ : 194 s avant, 2 ms). Les pôles de tan, sec, csc, cot sont refusés (le
    flottant de π/2 donnait tan = 1,6331 × 10¹⁶).
    **Budget de taille** (2026-10-12) : pendant `evaluateNodeToRational` seulement (la lecture de
    l'arrondi), une puissance au-delà de l'exposant 1000 reste exacte si le plus petit terme du
    résultat fait au plus 30 000 bits et le plus grand 500 000 (`1.5^{2000}`, `2^{100000}` ; e et π
    n'en profitent pas, leurs fractions font 16 chiffres) ; une factorielle ou un coefficient
    binomial dépasse alors la borne 2⁵³ dans le même budget (`1000!`). Le calcul décimal général
    (`evaluate`, `evaluateNodeToApproximatedNumber`) garde ses bornes. La taille d'un résultat
    exact se **prévoit** sans le calculer : `cli/exact-size.ts` (`estimatedExactDigits`, une borne
    qui ignore les simplifications ; la console n'en tire que son plafond de calcul,
    `isTooLongToCompute`, et mesure la longueur réelle par `exactCharacters`). Au-delà du
    plafond, un produit ou quotient de puissances se calcule sur ses facteurs premiers compensés
    (`productValue`) : le moteur, lui, calcule chaque puissance avant de compenser
    (`(1+1/100000)^{100000}×(1+1/100000)^{-100000}` : 305 s). Une comparaison passe par le même
    plafond membre par membre (`cli/bounded-comparison.ts`) : produit de puissances par ses
    facteurs, sinon encadrements rigoureux (`enclosure` de `eval/enclosure/` : binaires à 256 bits
    arrondis vers l'extérieur, `+ − × ÷` et puissances entières), refus s'ils se recouvrent. ⚠️ Jamais
    la valeur approchée du bouton ≈ pour trancher : elle a donné des sens faux. Une chaîne `a < b < c` est
    vraie si chaque maillon l'est (`evaluateToBoolean`), et passe par le plafond maillon par
    maillon. La console réécrit les opérateurs logiques et d'égalité (`&&`, `and`, `!=`, `==`…) dans la notation du parseur (`cli/core/pipeline.ts`, `withLogicOperators`) — au plus près : mots et « non » seulement s'il y a une comparaison ou un opérateur logique, `||` hors d'une valeur absolue, un « non » sans parenthèses enveloppant toute la comparaison qui le suit — et lit en entier une
    entrée à plusieurs `=` ou dont un membre est une comparaison ou une expression logique
    (`executeEquality`, `cli/web/web-repl-engine.ts`). Les messages d'erreur de la console sont traduits à sa sortie (`cli/web/french-errors.ts`, `withFrenchErrors` dans `execute`) : le message seul, remplacé dans la sortie (`knownFrench` : la table seule, sans formule générique, pour l'aide qu'une carte de l'atelier ajoute à son refus) — les parseurs gardent leurs messages anglais (leurs tests les vérifient).
    Chaque lecture de la console reçoit son état (`parseOptions` de `web-repl-engine.ts`) : les
    fonctions du contexte de calcul (`k(x) = …` rangée par l'appelant) s'ajoutent aux noms par défaut
    du parseur (f, g, h, u, v, w, F, G, H), en texte comme en LaTeX (`genericFunctionsOf`,
    `cli/core/pipeline.ts`).
    Un nom déclaré peut porter un indice entier (`f_1`, `g_12`, noms de l'atelier) : les deux
    parseurs pratt lisent `f_1(3)`, `f_{1}\left(3\right)`, `f_1'(2)`, `f_1^{-1}(x)` comme un appel
    de la fonction `f_1` (`indexedGenericFunctionName`) ; non déclaré, ou sans appel (`f_1`,
    `f_1^2`), il reste la variable indicée. `toLatex` écrit `f_{12}` (sans accolades, KaTeX
    afficherait f₁2). Les parseurs rd ne connaissent pas les fonctions génériques.
11. **Une valeur approchée « ou rien » passe par `computeNumericValue`** (`eval/numeric-value.ts`,
    lot 6b du chantier simplify-carte, 2026-10-25) : fini, ou `null` si le nœud contient une
    variable, si l'évaluation lève ou si la valeur n'est pas finie. `computeNumericValueOrInfinity`
    laisse passer ±∞ (bornes d'inéquations, images de la réciproque) et rend `null` pour NaN. Ne
    plus écrire de `try { evaluateNodeToApproximatedNumber(…) } catch` + `isFinite` local. Restent
    sur l'appel brut, à dessein : les sites qui laissent passer NaN ou ±∞, ceux où l'exception
    remonte, `outOfDomainNear` (lit le message), `differentiability` (±∞/NaN = branches),
    `transcendental` (repli 0), et les `try` qui protègent aussi `substitute`, `normalize`…

Les durées citées au point 10 (5,7 s, 1,7 s → 0,4 s, 4,1 s → 71 ms, 194 s → 2 ms, 305 s) sont des
mesures d'octobre 2026, non refaites (non vérifié le 2026-12-08).

_Vérifié le 2026-12-08._

## Les étapes : un enregistreur, deux rendus

- Le moteur générique de réécriture jusqu'au point fixe (`rewriteToFixpoint`,
  `common/rewriting-engine.ts`) a été retiré le 2026-12-13 (chantier fusion-moteurs, PR 6) :
  son seul appelant était l'ancien `simplify()`. Le moteur pédagogique a sa propre boucle
  (`pedagogical-simplify/pipeline.ts`).
- **Un enregistreur, deux rendus.** Un calcul enregistre ses pas une fois
  (`<Domaine>StepRecorder` qui étend `StepRecorderBase`) ; `GenericTechnicalRenderer`
  les montre au développeur, un rendu pédagogique les montre à l'élève selon
  `SchoolLevel` (`'primaire' | 'college' | 'lycee' | 'superieur'`). Référence :
  `pedagogical-solve/linear-renderer.ts` (titres par niveau, repli sur `lycee` puis sur la
  description du pas).

_Vérifié le 2026-12-08 (puces « `rewrite` » et « Un enregistreur, deux rendus »)._

- **Les maths de la prose entre `$…$`** (V25, 2026-10-12). `GeneratedStepsCorrection.svelte`
  rend le titre et l'explication d'une étape par `InlineMarkdown` (ubumark) : une formule entre
  `$…$` s'affiche en maths, le reste en texte. L'intégration, la dérivation et le premier degré
  (équations et inéquations) y écrivent donc leurs formules : « On pose $u = 2 x$ et
  $dv = \exponentialE^{3 x}$ », « On divise les deux membres par $\dfrac{2}{3}$ », un titre du
  supérieur qui n'est qu'une formule en entier (`$\int u\,dv = uv - \int v\,du$`),
  `$S = \{ 6 \}$`. Hors des `$`, ni `\`, `^`, `_`, `{`, `}`, ni `*` (italique d'ubumark) ni
  `~` (syntaxe maison), jamais `$$` (bloc) ; les descriptions par défaut restent du texte simple.
  Garde-fou sur les 11 pipelines que `generateCorrection` appelle (listes et cas de démo, à
  chaque niveau) : `__tests__/prose-maths-delimitees.test.ts` — il refuse aussi un texte qui
  commencerait par un marqueur de bloc ubumark (`+`, `-`, `1.`, `#`, `>` : les titres « + » de
  l'arithmétique s'écrivent `$+$`). Second degré : ensembles de solutions par
  `domainDescriptionLatex` (`pedagogical-solve/_helpers.ts`), forme standard en `$…$` (plus de
  backticks) ; domaine : gabarits de `domain/step-descriptions.ts` en `$…$` ; simplification : les
  propriétés de l'exponentielle et des radicaux de `normal/` réécrites dans
  `pedagogical-simplify/descriptions-fr.ts`. Les **limites** aussi depuis le 2026-10-14
  (`inlineMath`, `approachMath`, `formMath` de `pedagogical-limits/helpers.ts`) : « La limite vaut
  $-\infty$ », « Forme indéterminée $\frac{\infty}{\infty}$ », « Simplification par $x^2$ » ;
  pour elles le garde-fou refuse en plus toute maths en clair hors des `$…$` (Unicode `+∞`, `x²`,
  `0⁺`, `−`, `×`, ni `lim`, `=`, `0/0`). Sous ∫, une constante négative s'écrit entre parenthèses
  (`\int \left( -3 \right) f(x)\,dx = -3 \int f(x)\,dx`).
  Côté atelier, `decimalCommaProse` écrit `{,}` dans les `$…$` et `historyToUbumark` garde ces
  formules (`$…$`, pas `\$`).

_Vérifié le 2026-12-08 (puce « Les maths de la prose entre `$…$` »)._

- **Étapes d'ensemble de définition** (`pedagogical-domain/`, 2026-10-13). Chaque étape de
  contrainte montre l'ensemble de **sa** contrainte (`intermediateDomain` posé par
  `domain/compute.ts`) : `\frac{\ln x}{x-2}` → « $x - 2 \neq 0$ » : ℝ ∖ {2} ;
  `\frac{1}{\sqrt{x-1}}` → « $\sqrt{x-1} \neq 0$ » : ℝ ∖ {1} (la racine a son étape [1 ; +∞[) ;
  le domaine se lit à l'étape d'intersection (ajoutée par `dispatch.ts` au-delà d'une contrainte
  si le moteur ne l'a pas émise). **Les étapes doivent prouver le domaine** : `dispatch.ts` refuse
  (`PedagogicalDomainNotImplemented`, donc pas d'étapes côté `correction-generator`) quand
  l'intersection des ensembles affichés diffère, par valeur, du domaine du moteur (contrainte
  appliquée sans être écrite : `\sqrt{x}+x^{-1/2}`), quand une contrainte n'est pas résolue
  (`result.unresolved` : `\sqrt{\sin x}`, `\frac{1}{x^5+x+1}`) et quand une valeur n'est connue
  qu'en décimal (plus de 6 décimales : `\frac{1}{x^3-2}`). Ensembles écrits par `domainToLatex`
  (`renderer.ts`, depuis la structure du domaine et non plus depuis `formatInterval`) :
  `\left\{0\right\}`, `\sqrt{2}`, `\frac{1}{2}` (pas 0.5), `]a ; b[ ∪ ]b ; c[` écrit `]a ; c[ ∖ {b}`,
  `\frac{\pi}{4}+\frac{k\pi}{2},\ k\in\mathbb{Z}`, `1+2k`. Racine d'indice pair autre que 2 →
  `even_root_constraint` ; argument constant (`\sqrt{2}`) → pas d'étape. Dénominateur sans zéro
  réel, somme de puissances paires de polynômes et d'une constante > 0 (`x^2+1`) → étape
  « division » justifiée (« somme d'un carré et d'un nombre strictement positif ») ; autre forme
  (`x^2+x+1`, `e^x`, `(\frac1x)^2+1`) → pas de justification.
  Tests : `pedagogical-domain/__tests__/redaction-etapes.test.ts`. Côté atelier, `.domaine`
  répond `D = …` écrit par ce même `domainToLatex`, et branche ces étapes derrière sa propre garde
  (`src/lib/atelier/domain-steps.ts`, voir [atelier.md](../atelier.md)) ; l'oracle du domaine
  (`domain/__tests__/oracle/oracle.test.ts`) lit cette réponse texte, `D = ℝ \ {1/2}`.

_Vérifié le 2026-12-08 (puce « Étapes d'ensemble de définition »)._

- **Calcul numérique : une opération par étape au collège** (`pedagogical-arithmetic/`,
  décisions de David du 2026-10-14). Plus aucun sous-calcul avalé sous « On calcule »
  (`evaluate-final`) quand une règle existe : `(-3)^2 = (-3) \times (-3) = 9`
  (`expand-small-power` accepte une base négative, et passe avant les multiplications : priorité 105) ; `5 - (-3) = 5 + 3` (`subtract-negative`) ; `-(-3) = 3` (`opposite-of-opposite`) ;
  `1 \pm \frac34 = \frac44 \pm \frac34` (`integer-to-fraction`, puis `subtract-same-denominator` pour la différence) ; `\frac12 \times 2 = \frac22`
  (`multiply-fraction-by-integer`, aussi au lycée). Une fraction littérale (`\frac34`) n'est pas
  un calcul : le regroupement « multiplications d'abord » ne la compte ni ne la colore
  (`isGroupableMulDivTerm`). `\sqrt{9}` se titre « $9 = 3^2$, donc $\sqrt{9} = 3$ » (plus
  « on extrait le facteur carré parfait »). Le pipeline retire d'entrée les parenthèses autour
  d'un nombre (les règles ne voient pas au travers) et écrit le produit `\times` (plus
  d'astérisque `3*(-2)`) ; le renderer écrit **les deux lignes** de l'étape par le même
  parcours, qui parenthèse un facteur ou un diviseur négatif (`12 : (-3)`) des deux côtés (`(-3) \times (-3)`) et remplace
  la juxtaposition devant un nombre (`2 \times 1`, pas `2 1`). Un **dénominateur nul** lève
  `PedagogicalArithmeticDivisionByZero` (message en français) au lieu d'un arrêt silencieux ;
  `generateCorrection` l'attrape comme toute erreur et laisse la question sans étapes. Le lycée
  garde son niveau de détail (règles nouvelles au collège seulement, sauf le produit
  fraction × entier). Tests : `pedagogical-arithmetic/__tests__/college-une-operation-par-etape.test.ts`.

_Vérifié le 2026-12-08 (puce « Calcul numérique : une opération par étape au collège »)._

- La résolution d'équation pédagogique ne rejoue **pas** le solveur algorithmique : elle
  suit ce que l'élève fait sur papier (`pedagogical-solve/`). Paliers : 1 (équation du
  1er degré), 2a (inéquation du 1er degré), 2b (inéquation du 2nd degré), 3 (inéquation
  rationnelle) ; granularité par les tables `STRATEGIES`, `STRATEGIES_QUADRATIC`,
  `STRATEGIES_RATIONAL`. `generateEquationSteps` relève le niveau insuffisant
  (`primaire` → `college` pour le 1er degré, jusqu'à `lycee` pour le 2nd).
  **Les étapes d'une équation s'écrivent comme sa réponse** (lot 5f-4 de `simplify-carte`, Q46,
  2026-10-25) : `stepsAsShown` (`pedagogical-solve/shown-steps.ts`), appelée avant le rendu par
  `.résoudre` et par `generateCorrection` (`linear-equation`, `quadratic-equation`,
  `quadratic-inequality`, `rational-inequality`). Quand
  l'équation tape un décimal, chaque nœud des étapes (membres, opérandes, coefficients, branches)
  passe par `inDecimalRegister` (`pedagogical-limits/decimal-register.ts`) : `x = 0,3`,
  `0,5x = 1`, « On divise les deux membres par 0,5 », `a = 0,5`, `2 × 0,5`, et la racine d'un
  nombre (`√0,16`, réglage `roots`) ; une fraction sans écriture décimale finie reste
  (`x = 10/3`) ; l'écriture tapée reste, jusque dans les branches d'une valeur absolue
  (`\dfrac{x}{2} − 0,5 = 1` ; réglage `keep` : les nœuds de l'équation tapée). Les
  valeurs lues (`read-solution`, `read-solutions`, `simplify-solutions`, `solve-each-factor`)
  passent par `exactValueToShow` : `S = {−√2/2 ; √2/2}`, `x₁ = (1 − √5)/2` ; les solutions
  brutes de la formule restent non calculées. **Inéquations comprises** (Q50, 2026-10-25) : mêmes
  règles pour les étapes (`x² − 0,5 < 0`, `x < 0,3`), et les racines des tableaux de signes
  (`quadratic-sign-table`, `rational-domain-restriction`, `rational-locate-roots`,
  `rational-sign-table`) passent par `exactValueToShow`, comme la forme résolue du 1er degré,
  qui ne conclut pas (`2x < √2` → `x < √2/2` ; V32, 2026-11-01 : `3x = −π` → `x = −π/3`, et non
  `-\dfrac{1}{3}\pi`, dans l'étape qui l'obtient comme dans « Solution », dont le rendu lit
  `before`). L'ensemble solution, chaîne écrite par
  le pipeline (`describeDomain`, `_helpers.ts`), écrit ses bornes par `exactValueToShow`, en
  décimal si l'inéquation tape un décimal : `]−√2/2 ; √2/2[`, `](1 − √5)/2 ; (1 + √5)/2[`,
  `]1/2 ; +∞[` en vraie fraction (avant : `1 / 2` en texte), `[−0,5 ; 0,5]`. Tests :
  `atelier/__tests__/resoudre-etapes-5f4.test.ts`, `resoudre-inequations-q50.test.ts`,
  `questions/generator/__tests__/correction-solveur-5f4.test.ts`.
  **L'inconnue divisée se défait en multipliant** (Q51, 2026-10-25) : un coefficient écrit en
  fraction d'entiers se défait par son inverse (`x/4 = 0,5` → « On multiplie les deux membres
  par 4 », `\frac{2}{3}x = 1` → par 3/2, `-\frac{x}{4} < 1` → par −4, sens retourné) ;
  un coefficient décimal ou entier, en divisant (`0,5x = 1` → « On divise par 0,5 »). `canonicalForm`
  récrit `0,25x` en `\frac{1}{4}x` : l'écriture se lit sur les termes en x tapés
  (`inverseFactor`, `_helpers.ts`), aucun ne portant de décimal. Au lycée, l'étape compacte
  (« On termine en simplifiant le coefficient ») ne change pas. Le rendu de « On multiplie »
  ne met entre parenthèses qu'un membre somme ou négatif (`2 × 3`, `-2 × (−\frac{x}{2})`).
  **Un membre non développé se défait avant les étapes** (Q52, 2026-10-25 ;
  `pedagogical-solve/linear-unwrap.ts`, appelé par `linear.ts` et `linear-inequality.ts`) :
  x des deux côtés ou plusieurs termes en x → « On développe » (`3(x−1) = 2x + 1`) ;
  parenthèses après un + → « On supprime les parenthèses » (`3 + (x−1) = 5`) ; terme constant
  ôté d'abord (`2(x+1) + 3 = 7` → `2(x+1) = 4`) ; puis `k(…)` divisé par k (ou multiplié par
  l'inverse d'une fraction : `\frac{1}{2}(x+1)` → × 2), `−(…)` multiplié par −1, `(…)/d`
  multiplié par d, sens retourné pour un facteur négatif (`-2(x+1) ≤ 4` → `x + 1 ≥ −2`) ; on
  recommence jusqu'à ce que les termes en x soient `a·x` (`2(3(x−1)+1) = 8`). Le membre obtenu
  reprend les nœuds tapés, sans `canonicalForm` (qui le développerait). Une forme qu'on ne sait
  pas défaire lève `UndevelopedLinearForm` (aucune étape plutôt que des étapes fausses). Opérations `expand` et
  `remove-parentheses` (`types.ts`). Tests : `atelier/__tests__/resoudre-q51-q52.test.ts`,
  `pedagogical-solve/__tests__/membres-non-developpes.test.ts`.
  **Une inéquation du 2nd degré garde son opérateur à chaque ligne** (2026-10-13) : la forme
  standard s'écrit `2x^2 - 2 < 0`, pas `= 0` (`buildStandardizeStep` reprend l'opérateur de
  départ), et les blocs alignés du rendu passent par `RELATION_MAP` (`\leqslant`, `\geqslant`,
  comme `toLatex`) au lieu de l'opérateur brut `>=`. Tests :
  `pedagogical-solve/__tests__/inequation-second-degre-relation.test.ts`. L'explication de
  « On isole le carré » nomme alors le diviseur `a` (champ `divisor` de l'opération) et dit si le
  sens est préservé ou retourné, comme le 1er degré ; une équation garde « x² = −c / a ». `≠` n'a
  pas de sens à retourner : diviser ou multiplier par un nombre non nul le garde (« $-3$ n'est pas
  nul, donc la relation $\neq$ est préservée », 1er et 2nd degré). Les textes de la forme standard
  et de « b = 0 » / « c = 0 » écrivent la vraie relation (`$f(x) - g(x) \geqslant 0$`), plus de `⊻`. Le 1er
  degré écrit aussi ses blocs alignés par `RELATION_MAP` (`\leqslant`/`\geqslant`, plus de
  `\leq`/`\geq`) : `inequation-premier-degre-symboles.test.ts`. Typst les lit (`lt.eq.slant`).
  **Un terme déplacé s'écrit sans signe moins** (V50, 2026-10-13) : déplacer `-2x` se dit « On
  soustrait $2x$ », `\textcolor{blue}{- 2x}`, plus « On ajoute −2x » / `+ -2x`. Le signe se lit
  sur le facteur de tête (`-2x`, `-\dfrac{1}{2}x`, `-5`) par `negativeTermMagnitude` et
  `chooseAddOrSubtract` (`pedagogical-solve/_helpers.ts`), au collège (équation et inéquation)
  comme dans le transfert du lycée ; un coefficient somme (irrationnel) se lit sur sa valeur
  (`constantSign`) : `5x+1=(1+\sqrt{2})x+7` → « On soustrait $(1+\sqrt2)x$ ». `movedTerm` écrit
  le terme déplacé factorisé et rangé par `tidy` (`\left(4 - \pi\right)x`, `\left(\sqrt{2} - 1\right)x`),
  et l'omet s'il est nul (`5x-0=x+1` : plus d'« On ajoute 0 »). Tests : `terme-negatif-deplace.test.ts`.

_Vérifié le 2026-12-08 (puce « La résolution d'équation pédagogique », jusqu'à « Un terme déplacé s'écrit sans signe moins » compris)._

- **Dérivées et primitives finissent par « On simplifie ».** Les règles laissent le
  résultat brut (la méthode, qu'on garde visible) ; une dernière étape l'écrit au propre.
  Primitives : `tidyTerms` (`tidy/terms.ts`, l'ordre de la règle gardé : `tidy({ order: 'kept' })`).
  Dérivées : `withTidyStep` (`pedagogical-differentiation/tidy-step.ts`, l'étape ajoutée prend un
  `id` qu'aucune étape ni sous-étape ne porte, `nextStepId`, E10), ajouté par l'appelant
  (corrections, `.dériver`, bouton), écrit la **forme finale** `finalDerivative` (`final-form.ts`,
  simplify-carte lot 5a). La carte f′ (`derivativeAstOf`) la calcule UNE fois sur f déjà
  substituée (`finalDerivativeOf` : étapes pédagogiques, repli sur `differentiate`), même rendu
  que le bouton. Les sommes que la dérivée brute porte sans parenthèse écrite sont d'abord
  ouvertes (`1 − (eˣ + xeˣ)` → `1 − eˣ − xeˣ`, `withImpliedSumsOpened`) : `tidy` les garde depuis
  Q40 (lot 5f-1), la forme finale réduit. Un logarithme n'est pas ouvert au prix du domaine
  (`rewriteWithinDomain`, `pedagogical-simplify/within-domain.ts`, V399) : `(x ln(x²))′ = ln(x²) + 2`,
  pas `2 ln(x) + 2`, sauf si f contient déjà `ln(x)` ; la forme factorisée de `.variations` suit la même règle. Quotient → division par la puissance commune permise par le domaine de f,
  cherchée sur le numérateur BRUT (`(2x − x²)/x⁴ → (2 − x)/x³`, `(1 − x)eˣ/(eˣ)² → (1 − x)/eˣ`,
  `(x²/(x−1)²)′ = −2x/(x−1)³`), puis numérateur `cleanest`, dénominateur gardé, et le quotient entier
  par `cleanest` s'il raccourcit (`((x²−1)/(x+1))′ = 1`, `−2/(4x²) → −1/(2x²)`), signe de la barre selon
  `tidy` (« Le signe d'une fraction », [tidy-spec.md](tidy-spec.md) : `−7/(x−3)²`,
  `−(2x² + 18)/(x² − 9)²`, David 2026-10-23) ; exponentielle commune (`eᵘ` ou `\exp(u)`) → elle seule en
  facteur, le reste développé réduit (`xeˣ → (x + 1)eˣ`, jamais `x(2 − x)e^{−x}`), vue aussi sous la
  barre d'un nombre, une somme divisée par un nombre distribuée d'abord (`((1/3)x²eˣ)′` et
  `(x²eˣ/3)′ = (x²/3 + 2x/3)eˣ`, David 2026-11-03 ; sans exponentielle commune la barre reste) ;
  sinon `cleanest` (`((2x+1)²)′ = 8x + 4`). Un − devant le quotient entre au numérateur avant
  tout (`(−x²/(x+2))′ = −(x² + 4x)/(x+2)²`, numérateur jusque-là non réduit, revue du lot 5b). Un simple réordonnement de `tidyTerms` garde l'ordre de la
  règle (`sin x + x cos x`). L'argument d'une fonction définie se pose en **une passe**
  (`ARGUMENT_ONCE`, `differentiate.ts` : avec f(x) = x², `.diff f(2x)` rendait 4096x, dix passes
  remplaçant aussi le x de l'argument), et une fonction à plusieurs variables se dérive depuis sa
  formule (`.diff f(x,y) ; y` rendait 0 ; 2026-11-30). `.diff` du registre (`diff.command.ts`, l'Atelier et
  `pnpm math`) écrit la même forme finale, sur la dérivée du moteur (registre-reference, PR 1,
  2026-11-03) ; la dernière étape de l'Atelier y aboutit (`deriver-registre.test.ts`, oracle des
  dérivées) ; avant elle, la dérivée brute
  replie ses sous-arbres numériques par `tidy` (`foldNumericSubtrees`), donc un décimal tapé reste
  décimal (`(0,5x² − 1,5x)′ = x − 1,5`, simplify-carte Q19). **Étude des variations**
  (`variations/display.ts`, `displayedDerivatives`, simplify-carte lot 5b, D2) : deux écritures de
  f′, la forme finale ci-dessus (étape « Dérivée ») puis la forme où se lit le signe (étape « On
  factorise pour étudier le signe » et ligne de réponse) — politique `factored` lycée sur le
  numérateur d'un quotient (dénominateur gardé), sur l'expression entière sinon :
  `x(x + 2)/(x + 1)²`, `x(2 − x)e^{−x}`, `(x − √2)(x + √2)`, `−2(x² + 9)/(x² − 9)²`. Rien ne se
  factorise (`x² + 1`), reste une somme, nombre seul devant une somme qui n'est pas un polynôme de
  degré ≥ 2 (`2(e^{2x} − 2eˣ)`, `4(x − 2)`), exponentielle ou exposant changé (`e^{x²−1}` reste),
  fraction là où un décimal était tapé (S1 : `x(3x − 4,8)` ; `\dfrac{3x}{10}` redevient `0,3x`,
  `withDecimalCoefficients`, qui ne descend ni dans un exposant ni dans un argument et laisse
  `π/4`), facteur mêlant racine et fraction (`x − √2/2` :
  `(1 − 2x²)e^{−x²}` reste, David 2026-10-24 ; `x − 2√3` passe), ou budget dépassé (1 s) → la forme finale. `reducedDerivative`
  (CLI) rend la forme factorisée ; le signe se calcule toujours sur `result.derivative`.
  Polynôme à décimaux de coefficient de tête décimal (`decimalLeadFactored`, R6/Q44 a et
  Q44-bis) : ce coefficient sort devant, le polynôme divisé est factorisé par la politique
  (`1,5x² − 3x → 1,5x(x − 2)`, `0,3x² − 0,3 → 0,3(x − 1)(x + 1)`, `0,2x³ − 0,6x → 0,2x(x − √3)(x + √3)`,
  `0,3x² + 0,1x → 0,1x(3x + 1)`) ; refusé par les mêmes règles, la politique seule ensuite. Vaut
  aussi pour la forme demandée (D4).
  Exponentielle commune à fractions distribuées (`(x²/3 + 2x/3)eˣ`, forme finale du 2026-11-03) :
  la barre commune ressort d'abord (`overCommonDenominator`), puis le numérateur se factorise comme
  celui d'un quotient — `x(x + 2)eˣ/3`, `−x(x + 2)eˣ/3`, jamais `x(x/3 + 2/3)eˣ` (revue de #2329).
  Seulement si le numérateur se factorise vraiment (un facteur non numérique de plus) : sinon la
  forme finale reste (`(1/2 − x/2)e^{−x}`, `(x/2 − 1/4)e^{2x}`) ; dénominateur commun plafonné à 100
  (`MAX_COMMON_DENOMINATOR` : `(x⁴/7 + x³/11 + x/13)eˣ` ne passe pas sur 1001), David 2026-11-03.
  **Forme demandée par l'énoncé** (`requested-form.ts`, `requestedForm`, simplify-carte lot 5e, D4) :
  `finalForm` d'une correction automatique ajoute « On factorise » / « On développe » après la
  forme par défaut (`withRequestedFormStep` de `tidy-step.ts` pour f′ ; option `finalForm` de
  `generatePedagogicalIntegrationSteps`, étape `factor-result` / `expand-result` avant `+ C`, ignorée
  avec des bornes). Factorisée : `factoredForm` de `variations/display.ts`, la règle du tableau plus
  un nombre devant une somme (`8x − 8 → 8(x − 1)`, Q39) ; pour une primitive, un facteur qui porte
  une fraction est refusé (`x³/3 + x` reste, Q34). Développée : terme à terme, d'un quotient le
  numérateur seul (dénominateur gardé, `−7/(x − 3)²` reste), dénominateur numérique distribué
  (`(x + 1)³/3 → x³/3 + x² + x + 1/3`), jamais de même dénominateur (`2x − 4 + 1/x` reste), − d'un terme distribué
  (`−(x + 1)e^{−x} → −xe^{−x} − e^{−x}`), décimal tapé gardé (S1 : `3x²/2` redevient `1,5x²`, sinon
  la forme par défaut reste), simple réordonnement ignoré. Primitives :
  `pushSimplifyStep` (`pedagogical-integration/pipeline.ts`) émet l'étape
  `simplify-result` avant le `+ C` (ou avant le théorème fondamental), **sauf** quand la
  primitive est un seul terme « coefficient en chiffres × une seule fonction » sous un `-`
  éventuel (`singleCoefficientTerm` : `\dfrac{1}{2}e^{2x}`, `-\dfrac{1}{3}\cos(3x+1)`),
  gardé tel quel si le coefficient est réduit (un `\dfrac{2}{4}e^x` devient
  `\dfrac{1}{2}e^x` par l'étape) ; un coefficient pas encore calculé
  (`\dfrac{1}{4}\dfrac{x^2}{2}`) passe par `tidy`. **Dans une somme** (V27, 2026-11-01), chaque
  terme « coefficient rationnel × fonction » (un appel, `\ln`, `\sin`… ou `e^{u}`) que `tidy`
  écrit en fraction (`\dfrac{e^{2x}}{2}`) reprend l'écriture d'un terme seul, coefficient devant
  (`coefficientFirstForm`) : `\dfrac{1}{2}e^{2x} + \ln|x|`, `\sin x - \dfrac{1}{4}\cos(2x)` ;
  une puissance de x ou de u garde la sienne (`\dfrac{x^3}{3}`, `\dfrac{(2x+1)^4}{8}`), comme
  un terme seul. **Exponentielle commune** (lot 4 de
  l'ADR 0024, `developAndFactor`) : l'étape développe (intention `expanded`), puis met en
  facteur, par `factored`, la `e^{u}` que portent au moins deux termes (exposants comparés par
  `areEquivalent`, écrits partout comme dans la primitive brute) : ∫x²eˣ → `(x^2-2x+2)e^x`,
  ∫xe^{-x} → `-(x+1)e^{-x}`, ∫xe^{2x} → `\left(\dfrac{x}{2}-\dfrac{1}{4}\right)e^{2x}` (accepté
  pour l'instant), ∫eˣ sin x → `\dfrac{1}{2}\left(\sin x-\cos x\right)e^x` (V17, forme du registre,
  `trigFactorForm`), ∫x²e^{2x}+x →
  `(…)e^{2x}+\dfrac{x^2}{2}`. Le rendu montre brute = développée = factorisée, la ligne
  développée omise (et le texte réduit à « On met eᵘ en facteur ») si elle égale la brute.
  Des termes qui portaient la même `e^{u}` s'annulent au développement : la forme développée
  (∫(x+1)eˣ → `(x+1)e^x - e^x = xe^x`, simplify-carte R4/Q43). **Décimal tapé dans
  l'intégrande** (`withUniformCoefficients`, `integration/coefficient-register.ts`, R5/Q42 b) : la
  primitive s'écrit dans un seul registre — tous ses coefficients en décimal si chacun a une
  écriture finie (`0,3x² + 1,2x`, `0,3e^{2x}`, `0,5\ln|x|`), sinon tous en fraction (`x³/3 + x/2`) ;
  sont lus les coefficients devant les termes (`-\dfrac{3}{10}x^2` compris) et ceux d'UNE somme
  facteur (∫0,5xeˣ → `(0,5x − 0,5)e^x`) ; un nombre non entier ailleurs (exposant, argument)
  laisse la primitive telle quelle. La VALEUR d'une intégrale bornée suit le même registre quand
  elle est calculée exactement (Q49, `withValueInRegister` : ∫₀¹ 0,5x → `0,25`, ∫₀¹ 0,5x² →
  `1/6`) ; une valeur irrationnelle n'a pas d'écriture décimale finie : `exactValueToShow` l'écrit
  (∫₀^π 0,5x → `π²/4`, ∫₀¹ 0,5eˣ → `(e − 1)/2`, jamais `0,25π²`, Q22). Même règle pour
  `.intégrer` de l'atelier, primitive et valeur ; une valeur à paramètre y est réduite par `tidy`
  puis suit la primitive (`.intégrer 0,5a x de 0 à 1` → `0,25a`, R1). Le pipeline pédagogique,
  lui, ne calcule pas une valeur à paramètre : elle reste `F(b) − F(a)`
  (`0.25 a \times 1^2 - 0.25 a \times 0^2`, mesuré le 2026-12-08).
  Sans exponentielle partagée, une parenthèse de `- ∫ v du` est développée puis rangée par `tidy`
  (∫x² sin x) ; sinon `tidy` seul (∫x cos x, ∫ln x, la parenthèse de u dans ∫(2x+1) sin x). Seul
  `PedagogicalSimplifyNotImplemented` fait revenir à `tidy` ; les autres erreurs remontent. L'IPP accepte `e^{ax+b}`
  (`isAffineOf`, `_helpers.ts`), plus seulement `e^x`. L'étape d'IPP écrit `uv - \int v\,du`,
  l'intégrale restante en toutes lettres, avant sa valeur (pas de « = » faux). Le facteur 1/u′ des formes composées est un rationnel exact
  (`findProportionalityRatio`), et l'exponentielle s'écrit `e^{u}`
  (`superscript(euler(), u)`), jamais `\exp(u)` (décisions de David du 2026-10-11).

_Vérifié le 2026-12-08 (puce « Dérivées et primitives finissent par « On simplifie » »)._

- **Composées : le coefficient s'explique** (décisions de David du 2026-10-13). Quand
  l'intégrande n'est pas exactement u′·g(u), `integrateComposite` émet d'abord
  `reveal-derivative` (« On fait apparaître $u'$ ») : `e^{2x} = \dfrac12 \times 2e^{2x}`, ∫ = ½∫2e^{2x}
  (signe : `e^{-x} = -(-e^{-x})`), puis la forme
  composée sur `revealed` = u′g(u), qui rend k·G(u) (bindings `k`, `scaled`). **Quand u′ = 1**
  (`\frac3x`, `3(x+1)^2`, `\frac{-2}{x}`), il n'y a pas de u′ à faire apparaître : la même règle
  s'intitule « On sort la constante $3$ » (« On sort le signe $-$ » pour k = −1), aux deux niveaux,
  explication `\int \dfrac3x\,dx = 3\int \dfrac1x\,dx`, sans la ligne `k × …` du calcul
  (`onlyConstantOut`, `descriptions-fr.ts` ; décision de David du 2026-10-13). La réécriture est un
  calcul : elle reste en version résumée. **Le signe − devant l'intégrande** (`-e^x`,
  `-\frac{1}{x+1}`, `-(x+1)^3`, étape `extract-constant` avec c = −1) se rédige comme
  `\frac{-1}{x}` : « On sort le signe $-$ », explication
  `\int \left( -f(x) \right)\,dx = -\int f(x)\,dx`, sans $(-1)$ ni $-1 \times$, aux deux niveaux ;
  les autres constantes gardent « On sort la constante $k$ ». Une seule définition de k = −1 pour
  les deux étapes (`isMinusOneCoefficient(bindings, 'k' | 'c')`, lu sur la valeur : `(-1)x^2` compris ; décision
  de David du 2026-10-13). Avec u′ ≠ 1 et k = −1 (`e^{-x}`), la réécriture finit « puis on sort le
  signe $-$ » (k = −½ reste « la constante »).
  Les étapes s'enchaînent (`after` de la réécriture =
  `before` de la forme). Dans une IPP, v = ∫dv avec réécriture vient en sous-étapes de
  `choose-u-dv`. u′ s'écrit propre (`cleanDerivative` : constante exacte, sinon `tidyTerms`).

_Vérifié le 2026-12-08 (puce « Composées : le coefficient s'explique »)._

- **IPP : notation selon le niveau** (décision de David du 2026-10-13). Au **lycée**, notation de
  terminale (`descriptions-fr.ts`) : « On pose $u(x) = …$ et $v'(x) = …$, donc $u'(x) = …$ et
  $v(x) = …$ », formule $\int u(x)v'(x)\,dx = u(x)v(x) - \int u'(x)v(x)\,dx$ ; dans une intégrale
  définie, l'annonce `identify-parts` énonce d'abord la version avec bornes
  ($\int_a^b … = \left[u(x)v(x)\right]_a^b - …$, bindings `lower`/`upper` tirés de
  `ctx.definite`), puis la version primitive, celle des lignes de calcul (le pipeline cherche une
  primitive avant le théorème fondamental). Les intégrales imbriquées d'une IPP (v, ∫u′v) se
  calculent sans bornes (`primitiveInsideParts`). Au **supérieur**, inchangé : u, dv, du
  (`SUPERIEUR_EXPLANATIONS`). L'IPP cyclique suit la même notation.

_Vérifié le 2026-12-08 (puce « IPP : notation selon le niveau »)._

- **ln|u| ou ln u.** Les étapes écrivent `\ln\left| u \right|` (`latex.ts`, `collapseLnAbs` ;
  la réponse du moteur garde `\ln\left( \left| u \right| \right)`), et `\ln u` sans valeur absolue
  quand u > 0 est **certain** (`positivity.ts`, `isCertainlyPositive` par `analyzeSign` : domaine
  ℝ, zéros résolus) — pour tout réel (`x^2+1`), ou sur [a ; b] d'une intégrale définie bornée par
  des nombres et sans valeur interdite (`ctx.interval` ; `\frac1x` de 1 à e). Couvert : forme
  u′/u et 1/x ; les éléments simples gardent |…|. L'évaluation aux bornes dit
  « $F(b) - F(a)$ » (juste quand a > b), ou les bornes elles-mêmes si l'une s'appelle a ou b.

_Vérifié le 2026-12-08 (puce « ln|u| ou ln u »)._

- **Intégrale définie : aucune valeur à travers une valeur interdite.** Version pédagogique
  (V28, 2026-10-12) : avant tout calcul, **primitive comprise**, `forbiddenValueOnInterval`
  (`integration/forbidden-value.ts`) lit le domaine exact de f (`computeDomain` : points exclus,
  extrémités des intervalles, premier point d'une exclusion périodique, écrit `\dfrac{3\pi}{2}`)
  et rend la première valeur interdite de [a ; b], **bornes comprises**. Si elle existe, les
  étapes s'arrêtent à `integrand-undefined-on-interval` (« La fonction n'est pas définie en
  x = 3/2, qui appartient à [1 ; 2] : l'intégrale n'est pas définie sur cet intervalle. », mots en
  `\text{}` ; une valeur que le domaine ne rend qu'en décimal, racine de x³ − 2, s'écrit à 3
  chiffres significatifs, « x ≈ 1.26 », « x ≈ 0.000412 » (jamais « ≈ 0 »), par `forbiddenPointLatex`, le binding `point` gardant la valeur
  complète), sans `value` ni `antiderivative` (type `PedagogicalDefiniteIntegrationResult`) ;
  `result.undefinedAt` porte la valeur. Le refus s'affiche donc même pour une primitive que le
  pipeline ne sait pas écrire (∫₀¹ 4/(3x − 2)²). Bornes littérales : pas de contrôle, valeur
  symbolique comme avant. **Domaine non résolu** (`unresolved`, par exemple un dénominateur
  `x^5+x+1`) avec des bornes numériques : `PedagogicalIntegrationNotImplemented`, aucun nombre
  publié, et `correction-generator` se replie sur le mode A. `e^x - 2`
  n'en est pas un : ln 2 est exclu exactement, et ∫₀¹ eˣ/(eˣ − 2) reçoit le refus
  `integrand-undefined-on-interval` en ln 2 ∈ [0 ; 1]. Sous ∫, une somme ou un opposé s'écrit entre
  parenthèses dans toutes les étapes (`integralLatex`, `renderer.ts`). Moteur
  (`integrateDefinite`) : contrôle **numérique** de la continuité de F sur [a ; b]
  (`integration/singularity.ts`, revue de #947) — saut par bissection, divergence logarithmique
  par zoom vers le minimum puis le maximum de F (V53 : viser l'écart à la moyenne des extrémités
  laissait filer ln|x³ − 2| sur [1 ; 2]) — et second filet sur f, `denominatorPole` : un
  dénominateur qui change de signe dans [a ; b] (racine localisée par bissection, ∛2 ou ln 3
  jamais calculés exactement) est un pôle quand |f| y croît d'un ordre
  ≳ 0,85 (`singularityKind` : |f| multiplié par plus de 50 entre les distances h et h/100 ; un
  pôle simple donne 100, l'ordre 1/2 donne 10). Prolongeable, 1/∛x, 1/√(2 − x) en 2,
  x/√(1 − x²) en 1 : acceptés ; un côté où f n'est pas définie (1/x^0,4 pour x < 0) ne compte
  pas si l'autre est mesuré. Troisième filet (V271, 2026-12-26), `undefinedStretch`
  (`integration/forbidden-value.ts`) : f qui n'existe pas sur toute une partie de [a ; b]
  (1/x^0,4 sur [−1 ; 1]) est refusée, d'après son domaine exact ; x^{2/5} et ⁵√(x²), définis
  sur ℝ, gardent leur valeur. Étapes à paramètre (∫₀² ax dx) : la valeur est réduite (`2a`,
  `literalValue` de `pedagogical-integration/pipeline.ts`), et l'étape « Valeur » n'a pas lieu
  quand elle recopierait F(b) − F(a). Repli numérique : une singularité de f d'ordre < 0,85
  (1/√|x³ − 2|) garde sa valeur approchée ; refus = `status: 'unsupported'`,
  `value: null`, `error` en français (∫₀¹ eˣ/(eˣ − 2) compris). Il accepte une intégrale impropre
  convergente (∫₀¹ 1/√x = 2) que la version pédagogique refuserait (borne interdite) si elle
  savait calculer la primitive.
  Les messages de refus nomment le point dans la variable de l'intégrale (`t ≈ 0` pour
  `\int \frac1t\,dt`, plus `x ≈ 0`) et écrivent les bornes lisibles (`boundText` : `1/2`, plus
  la division en ligne `1:/2` de `toCustom`), mesurés le 2026-10-14.

_Vérifié le 2026-12-08 (puce « Intégrale définie : aucune valeur à travers une valeur interdite »)._

- **Intégrales à paramètre** (V61, 2026-10-14) : la règle arctan (`isArctanPattern`,
  `integrators/basic.ts`) déballe les parenthèses du dénominateur — `1/(x^2+a^2)` tapé en
  notation maison arrive en `delimiter` et n'était pas reconnu (« Unable to factor
  denominator ») ; depuis V64 (2026-11-01), le numérateur est tout facteur sans la variable
  (`3/(x^2+a^2)` → 3arctan(x/a)/a, `a/(x^2+a^2)` → arctan(x/a)) et a² se lit aussi en
  puissance paire ou avec un carré parfait devant (`a^4` → a = a², `4a^2` → a = 2a). Restent
  refusés, honnêtement : un terme constant de signe inconnu (`1/(x^2+b)`, `1/(x^2+2x+a^2)`) et
  `1/(x^2+a^2+1)` (a = √(a² + 1) serait juste, mais la ligne la rationalise en une écriture
  illisible).
  La valeur symbolique de `integrateDefinite` réduit `1^u` en 1 (`withoutPowersOfOne` :
  `x^a` de 1 à 2 → (2^{a+1} − 1)/(a + 1)). Les refus des intégrateurs sont écrits en français
  à la source (partial-fractions, trig-substitution, basic), comme le reste du module :
  `integrateDefinite` les recopie dans `error`, que l'atelier montre à l'élève ;
  `integrate.command.ts` dit « Je ne sais pas calculer cette intégrale » et nomme la technique
  tentée en français (`TECHNIQUE_LABELS`).

_Vérifié le 2026-12-08 (puce « Intégrales à paramètre »)._

- ⚠️ Les étapes de `normalize` sont du calcul interne, pas une leçon : `cleanest` et `reduced`
  ne les montrent plus (2026-10-23), `expanded` n'y passe plus (2026-10-25, `expand.ts`).

_Vérifié le 2026-12-08 (dernière puce, et la section « Les étapes : un enregistreur, deux rendus » en entier)._

## Comment étendre

**Un nouveau nœud.** Modèle à suivre : le commit `2c6398faf` (nœud `percentage`).
Ajouter la variante à `types.ts`, son constructeur à `factory.ts` (et à `MathAST`), son
prédicat à `guards.ts`, puis compiler : les `switch` exhaustifs (`const _exhaustive:
never`) désignent les oublis. Fichiers touchés par `percentage` : `transforms.ts`,
`visitor.ts`, `latex-generator.ts`, `custom-generator.ts`, `pretty-print.ts`,
`normal/hash.ts`, `normal/normalize.ts`, `eval/evaluate.ts`, `eval/compile.ts`,
`numtype/infer.ts`, `common/cost.ts`, les tokeniseurs et parseurs Pratt, et quelques
analyses (`dimensional/`, `integration/`, `limits/`). Écrire les tests de lecture,
d'écriture et d'aller-retour.

**Une nouvelle règle.** L'écrire avec `createRule`/`P.rule` dans le fichier de
`pattern/rule-sets/` de sa famille, avec un `name` unique ; l'ajouter au jeu exporté.
Décider quelle intention de `pedagogical-simplify` la verra (`selectRulesForIntent`), et
donner sa catégorie
(`categorizeRule`, `RULE_CATEGORY_MAP`) et sa phrase française
(`pedagogical-simplify/descriptions-fr.ts`). La tester sur une entrée
**parsée** (invariant 6), avec un coefficient ≠ 1.

**Un nouveau motif d'analyse.** Utiliser `P.sum`/`P.prod` + `tryMatch` plutôt qu'un
parcours écrit à la main ; vérifier après coup que les imports `P`/`tryMatch` sont bien
là. Référence : [pattern-matching.md](pattern-matching.md).

**Une nouvelle équivalence de comparaison** : dans `equivalenceForm`, pas dans
`normalize` (ADR 0006), avec son cas dans [convention-equivalence.md](convention-equivalence.md).

**Un nouveau palier pédagogique.** TDD collaboratif : proposer les comportements en
français, attendre la validation, tests rouges, puis code ; une entrée de table
`STRATEGIES*` par niveau.

_Vérifié le 2026-12-08._

## Tests

- À côté du code : `src/lib/mathAST/<dossier>/__tests__/` ; transverses dans
  `src/lib/mathAST/__tests__/`.
- Lancer un fichier ou un dossier : `pnpm test:server src/lib/mathAST/<chemin>` — jamais
  toute la suite pour comprendre un bug.
- **Panels pinnés** (un écart rougit, le document se met à jour dans le même commit) :
  `__tests__/panel-simplifications.test.ts` ↔ [panel-simplifications.md](panel-simplifications.md).
- Garde-fous : `__tests__/no-negative-number-node.test.ts` (invariant 1),
  `__tests__/cosmetic-transforms.test.ts` (transformations de `checkForm` et `checkForm`
  lui-même), `tidy/__tests__/`
  (contrat de `tidy`).
- Cas de démonstration de `pedagogical-simplify` par catégorie :
  `pedagogical-simplify/demo-cases/`.
- Méthode générale (TDD, intégration) : [docs/pratiques/tests.md](../../pratiques/tests.md).

_Vérifié le 2026-12-08._

### Les appelants migrés (lot 3a)

Le noyau fournit les nombres, l'appelant garde son écriture et ses étapes :

- **`limits/algebraic.ts` `tryFactorization`** (stratégie 4, après L'Hôpital) : N et D lus par
  `toPolynomial`, (q·x − p)^k sorti par `divideOutCommonRoot`, k la plus petite des deux
  multiplicités ; le point d'approche est un **rationnel exact** (`extractExactRational`), donc
  négatif compris (`opposite`, invariant 1) ou fractionnaire. Tout polynôme de degré ≤ 8 qui a la
  racine, plus seulement `x² − a²`. Description en texte, sans LaTeX : « Factorisation par
  (2x − 1) » (K21, V23).
- **`pedagogical-limits`** : la stratégie factorisation sort une racine par passe par
  `divideOutCommonRoot` (K21, V23) : facteur entier comme un élève (`(2x - 1)(x + 1)`, pas
  `(x - 1/2)(2x + 2)`), constante écrite DEVANT la parenthèse (`3(2x - 1)`), fraction restante
  réduite (`x + 1`, plus `\dfrac{2x+2}{2}`). La rationalisation garde `divideByCommonRoot`
  (`helpers.ts`). Quotients exacts écrits en soustractions (`x - 3`, plus `x + (-3)`), plus de
  `/1`, de `(x - 2)·1` ni de `1·(√x + 2)`. La substitution directe, les limites à un côté et les
  gendarmes acceptent aussi un point négatif ou fractionnaire. La **substitution directe rend la
  valeur exacte** de `limits/exact-evaluation.ts` (`tryEvaluateLimitExact`, réduite par
  `canonicalForm`) quand elle retombe sur la valeur flottante : `\dfrac{3}{2}`, `3\sqrt{2}`, plus
  `1.5` (K21, V21) ; titres en LaTeX entre `$…$` (« La limite vaut $\dfrac{3}{2}$ », « $3 \sqrt{2}$ »).
  Un numérateur ou un dénominateur qui EST déjà le facteur (`x - 1` en 1) n'a pas de sous-étape
  (plus de « x − 1 = x − 1 ») ; une fraction simplifiée en constante (`\dfrac{x+1}{x+1}` → 1)
  conclut sur l'expression de départ, sans « \lim 1 = 1 » (2026-10-14). **« Simplification du
  facteur commun » montre le calcul** (lot 5f-3, Q45, 2026-10-25) : champ `chain` de l'étape,
  une ligne `= \lim …` par écriture intermédiaire (`factorisationChain`) — le quotient développé
  quand l'écriture tapée ne l'est pas, puis factorisé : `((x+1)² − 1)/x = (x² + 2x)/x =
x(x + 2)/x = x + 2`, `(x² − 1)/(x − 1) = (x − 1)(x + 1)/(x − 1) = x + 1` ; un quotient tapé
  déjà factorisé n'a pas de ligne répétée. **Décimaux tapés gardés** (même lot) :
  `stepsInRegister` (`decimal-register.ts`) récrit les étapes finies quand l'expression tape un
  décimal — un nombre ou un coefficient à écriture décimale finie en décimal (`x²(0,5 + 1/x²)`,
  « La limite vaut 0,5 », `0,5(x − 1)(x + 1)`), sinon en fraction (`1/3` reste) ; ni exposant,
  ni argument de fonction (la racine d'un nombre, seulement avec le réglage `roots` du solveur,
  lot 5f-4), ni constante ni racine (`π/4`, `√2/2` restent), et l'expression tapée reste telle
  quelle. La valeur rendue (`value`) ne change pas. Tests :
  `src/lib/atelier/__tests__/limite-etapes-5f3.test.ts`.
  **Limites de référence** (`tryKnownLimit`) : `e^u` est lu comme `\exp(u)` pour la table
  `KNOWN_LIMITS`, et la parenthèse autour de la base d'une puissance ôtée
  (`toKnownLimitShape`) — `\dfrac{e^x}{x}`, `x e^{-x}`, `\dfrac{x^3}{e^x}` en +∞ (croissances
  comparées), `\left(1+\dfrac{1}{x}\right)^x` ; l'étape garde l'écriture de l'élève, la valeur
  `\exp(1)` s'écrit e (`withEulerPowers`) ; titre : la famille (« Croissance comparée », « Limite
  fondamentale », « Limite de référence »), la formule est dans le bloc. **Composée e^u**
  (`tryExponentialComposition`) : limite de l'exposant (par le pipeline, même côté), puis de
  l'exponentielle — `e^{1/x}` en 0⁺ : +∞, en 0⁻ : 0. **Pôle** (`tryOneSided`) : chaque côté a
  sa limite (±∞ lue au signe, sinon calculée par le pipeline sur ce côté) ; en un pôle d'un
  quotient, l'explication donne le signe du dénominateur (« Le numérateur tend vers $1$ et
  $x - 2 \to 0^+$ ») ; sans côté demandé, comparaison puis **conclusion** : la valeur commune, ou
  `conclude-does-not-exist` (`\dfrac{1}{x}` en 0), à tous les niveaux. **Côté implicite**
  (`tryImplicitSide`) : sans côté demandé, une expression définie d'un seul côté du point
  (`\ln x` en 0) est étudiée de ce côté, une étape le dit (« L'expression n'est définie qu'à
  droite de $0$ »).
  **En ±∞** (`tryInfinityAnalysis`, K21, V26, 2026-10-12) : la **factorisation du terme
  prépondérant**, seule méthode au programme (BO 2019, Tle spé, capacités attendues ; la règle
  « quotient des termes de plus haut degré » et l'étape `identify-dominant-term` ont disparu). Au
  lycée, en mode détaillé : forme indéterminée (`∞/∞` pour un quotient de degrés ≥ 1, `∞ − ∞`
  quand des termes ÉCRITS de la somme, développés ou non, tendent vers +∞ et −∞ :
  `(x+1)^2 - x^2`) → `expand` (« On développe », si
  l'expression n'est pas une somme de monômes de degrés distincts : `\dfrac{(x+1)^2}{2x^2}`) →
  `factor-dominant-term` (chaque somme factorisée par xⁿ, jamais par c·xⁿ :
  `x\left(3 + \dfrac{1}{x}\right)`, termes négatifs en soustractions) →
  `simplify-common-factor` (« Simplification par x² », liaison `dominant`) → `limits-of-terms`
  (bloc `\lim \dfrac{1}{x} = 0`, `\text{donc } \lim (3 + \dfrac{1}{x}) = 3`, champ
  `termLimits` de l'étape) → `apply-quotient` ou `apply-product` (explication : « Le facteur x³
  tend vers −∞ et l'autre facteur tend vers −2 : par produit, (−∞) × (−2) = +∞ », « 2 divisé
  par une quantité qui tend vers +∞ » ; le facteur restant nommé en mots, « le quotient restant », « la parenthèse » ; formules en LaTeX entre `$…$`, rendues par `InlineMarkdown`) → conclusion. Mode
  résumé : développement, factorisation, simplification, conclusion. Deux monômes
  (`\dfrac{2x^2}{3x^2}`) : pas de factorisation, « On simplifie par x² ». **Sans forme
  indéterminée** (`\dfrac{1}{x+1}`, `x^2+1`, `(x+1)^2`, `-x^4+x` en −∞), pas de factorisation :
  une étape `apply-sum` / `apply-product` / `apply-quotient` (limites des opérandes, « donc »
  celle du tout), puis la conclusion. Supérieur : la même factorisation sans les limites des termes ni
  le produit / quotient. Un monôme seul (`\pi x`, `-3x^2`) ou une constante : une seule étape ;
  deux monômes de même degré (`\dfrac{-3x}{2x}`) : la simplification donne la valeur. Les
  coefficients se lisent par `toPolynomial` (sur ℚ) et, à défaut, dans la forme normale pour une
  constante irrationnelle (π, √2) ; la VALEUR ne dépend pas de la rédaction : quotient exact des
  coefficients dominants (`\dfrac{3}{2}`, plus `1.5` ; un quotient irrationnel réduit par
  `normalize`, réécrit par `tryEvaluateLimitExact` puis `writeLimitValue`, comme le moteur :
  `\dfrac{\pi}{2}`, `2\sqrt{2}`, `-\dfrac{\sqrt{2}}{2}`), 0, ou ±∞ selon signe et parité.
  Une constante (`5`, `\pi`) : « La fonction est constante : sa limite vaut 5. » Le signe d'un
  coefficient à plusieurs termes (π − 4, √2 − 1) se lit par évaluation numérique, retenu si
  |valeur| > 1e-9 ; sinon refus, jamais un décimal — et seulement quand il décide du résultat
  (n > m) : `\dfrac{x}{(\pi-4)x^2} = 0`. La borne
  d'un `\lim` parsé (`positive(∞)`) est
  traduite en nœud `infinity` par `normalizeApproach` de `limits/evaluate.ts`, comme dans le
  moteur. **Écriture des étapes** (`renderer.ts`, 2026-10-12) : tant que le membre de droite
  dépend de la variable, il reste une limite — `\lim_{x\to 2} \dfrac{3x^2-12}{x-2} = \lim_{x\to 2}
(3x + 6)`, jamais `= 3x + 6` ; une valeur (nombre, ±∞) s'écrit seule. Les sous-étapes de
  fragment (`factor-numerator`, `factor-denominator`) n'ont `\lim` d'aucun côté. Une étape
  d'annonce, dont le membre de droite égale le gauche (identification, forme indéterminée,
  encadrement, comparaison des côtés), s'écrit `\lim_{x\to a} f(x)` seul, sans « = ».
- **Valeur rendue par `limits/`** (`writeLimitValue`, `limits/exact-evaluation.ts`, 2026-10-12) :
  la valeur de `evaluateLimit` et le quotient dominant pédagogique passent par la valeur exacte à
  afficher (`exactValueToShow`, `eval/exact-value.ts`, mise au propre par `tidy`) — signe
  devant la fraction (`-\dfrac{\sqrt{2}}{2}`, plus `\dfrac{-\sqrt{2}}{2}` de `denormalize`),
  radical au numérateur (`\dfrac{\sqrt{3}}{2}`, plus `\dfrac{1}{2}\sqrt{3}`), ordre canonique
  (somme sans variable : le rationnel en tête, `1 + \sqrt{2}`, depuis le 2026-10-12). `exp(1)` s'écrit
  e et `exp(k)` s'écrit e^k (constante `euler`, 2026-10-14 : `(1+\frac{1}{x})^x` en +∞ rendait
  `\exp(1)`). Une valeur qui contient un décimal reste telle quelle (`0.5`, jamais
  `\dfrac{1}{2}`) : décimal de l'énoncé (`writeLikeInput`) ou des flottants du suivi de signe.
  **Un flottant n'est jamais
  `exact`** (2026-10-14) : à la sortie de `evaluateLimit`, `withApproximateStatus` passe en
  `approximate` toute valeur où `containsFloatArtifact` voit un nombre non entier absent de
  l'énoncé (et, si l'énoncé a des décimaux, d'au moins dix chiffres significatifs). La
  **stratégie 2.45** (`tryContinuousOfExactLimit`, avant la composition)
  calcule f(u), f continue (√, ⁿ√, exp, a^u, u^p — u^{p/q} écrit en radical, `(2 - \frac{1}{x})^{\frac{1}{2}}` en +∞ = `\sqrt{2}`), sur la limite EXACTE de u, sans le
  flottant du suivi de signe —
  `\sqrt{\frac{x^2+1}{4x^2}}` en −∞ = `\dfrac{1}{2}`, `e^{\frac{3x+1}{x}}` en −∞ = e³,
  `(\frac{2x+1}{x})^3` en −∞ = 8. `resultToFiniteNode` rend la forme dénormalisée exacte au lieu
  d'un arrondi à dix chiffres. Les calculs intermédiaires
  gardent la forme de `resultToNode` ; `analyzeDiscontinuity` (`limits/one-sided.ts`) compare la
  valeur au point et la limite numériquement (repli : `tidy` des deux côtés, ou leur différence
  mise au propre nulle, `tidy` gardant l'ordre écrit entre deux sommes : `(a-1)(a+1)` et
  `(a+1)(a-1)`, lot 4c-bis, 2026-10-23) — `|x| + 0.5` en 0
  a pour limite `0.5` et pour valeur `\dfrac{1}{2}`, continue. La **stratégie 2.46**
  (`tryPowerOfUnboundedLimit`, V66, 2026-10-26) prend le relais quand la limite de u est
  infinie : uⁿ, n entier, par composition — limite de u par le moteur entier (formes
  indéterminées levées : `(x^2-x)^3` en +∞), puis `powerSign` (`limits/sign-tracking.ts`) :
  u → ±∞ donne ±∞ (n > 0, signe selon la parité) ou 0 (n < 0). u → 0 avec n < 0 n'y est PAS
  traité : `classifyWithSign` suppose un signe constant près du point et rendait −∞ pour
  `(\frac{\sin x}{x})^{-1}` en +∞ (revue de #1839) ; les pôles `(x-3)^{-n}` passent par
  d'autres stratégies (la composition ne connaît que xⁿ, variable nue). **En −∞** (V67, V69, 2026-10-26) : `powExtended` (`normal/normalize-extended.ts`)
  calcule (−∞)ⁿ, n entier non nul, signe selon la parité — sans lui l'évaluation exacte levait
  dès `x^2`, et `\frac{(x-3)^2}{x^2}` en −∞ n'était pas vu ∞/∞ (non supportée ; 1 en +∞). Un
  exposant non entier y reste refusé : `undefinedTowardInfinity` sonde aussi la base de u^a, a
  constant non entier hors du cas p/q de dénominateur impair (`nonIntegerPowerBase`, convention
  de `computePowerDomain`) — `(x-3)^{\frac{3}{2}}` en −∞ n'existe pas, hors du domaine, comme
  `\sqrt{x-3}`. Conséquence : x² + x en −∞ est désormais la forme exacte +∞ − ∞, que
  `classifyWithSign` dit « inconnue » ; `isPositiveNear` demande alors la limite au moteur entier
  (+∞ ou réel > 0 démontrés) — `\ln(x^2)-\ln(x^2-x)` en +∞, sans valeur avant, vaut 0. La
  **stratégie 2.85** (`tryReciprocalByConjugate`, après 2.8, en ±∞ seulement) réécrit
  l'inverse d'une somme à conjuguer par `reciprocalByConjugate` (`limits/sum-reduction.ts`) :
  N/(√A − B) = N(√A + B)/(A − B²), (√A − B)^{−n} = ((√A + B)/(A − B²))ⁿ —
  `\frac{1}{\sqrt{x+1}-\sqrt{x}}` en +∞ = +∞, forme 1/0 dont le signe n'était pas suivi.
  `findConjugate` (`limits/algebraic.ts`) connaît √A − √B (conjugué √A + √B, produit A − B).
  **Exponentielles** (V68, 2026-10-27) : la **stratégie 2.47** (`tryExponentialOfUnboundedLimit`,
  après 2.46) traite a^u (a > 0 constant, a ≠ 1, e compris) et `\exp u` quand u → ±∞ selon le
  moteur entier : +∞ ou 0 selon le signe et a > 1 ou a < 1 — `e^{x^2-x}` en +∞ (+∞),
  `e^{x-x^2}` (0) sortaient « non supportée », la composition classant u en arithmétique exacte,
  qui ne lève pas +∞ − ∞. Le produit (2.56) sous la forme 0 × ∞ sans facteur quotient réécrit
  un facteur a^u de limite nulle en dénominateur, f·a^u = f/a^{−u} (`productOverExponential`) :
  `(x-3)^2e^{-x}` = `\frac{(x-3)^2}{e^{x}}` en +∞, conclu par L'Hôpital (seule la limite connue
  xⁿe^{−x} concluait). Enfin `detectIndeterminateForm` (`limits/indeterminate.ts`) tranche une
  somme exacte +∞ − ∞ en ±∞ par le terme dominant (`limitByGeneralizedDegree`, cas infini
  seulement) : le repli numérique classait `x^2-6x+9` « fini » (10²⁰), et
  `\frac{x^2-6x+9}{e^x}` n'était pas vu ∞/∞. `x^3e^{-x^2+x}` et `x^2e^{-\sqrt{x}}` en +∞
  valent 0 par la **stratégie 7.7** (croissance comparée R·e^u, u → −∞ comme une puissance
  de x, `limitByExponentialDecay`).
  **Limites de lycée en dernier recours** (V212, 2026-12-24) : `tryLateRules`
  (stratégie 7.8), après toutes les autres, garde la valeur de tout ce qui aboutissait avant. En un
  point fini sans côté, chaque côté passe par le moteur entier, puis les deux sont comparés. Coût
  borné : profondeur 3, 16 entrées par limite demandée, et une mémoire des limites déjà calculées
  pendant la demande (`limitMemo`) ; L'Hôpital s'arrête au-delà de 1 000 nœuds.
  Dans l'ordre : `\arctan u` → ±π/2 et `|u|` → +∞ quand u → ±∞ ; quotient de deux limites, le
  dénominateur de limite non nulle (`\frac{1}{1+e^{-x}}` en +∞ = 1), ou somme divisée terme à terme
  (`\frac{x-\ln x}{x}` = 1) ; puis les réécritures de `limits/exponential-rewrites.ts` : A·eᵛ + R
  avec v → 0 et A·v de limite finie, par (eᵛ − 1)/v → 1 (`xe^{1/x}-x` en ±∞ = 1) ; ln u + R =
  ln(u·e^R) (`\ln(1+e^x)-x` en +∞ = 0) ; quotient à exponentielle simplifié ; t = 1/x en 0, côté
  par côté (`xe^{1/x}` en 0⁺ = +∞, en 0 : pas de limite). `x^2e^{1/x}-x^2-x` (second ordre) et
  `x(e^{1/x}-1)` (forme factorisée) restent `unsupported`. Tests :
  `limits/__tests__/v212-v274-lycee.test.ts`.
  Les étapes « limite à gauche /
  à droite » d'une limite bilatérale s'écrivent en `a^-` / `a^+` (côté étudié, pas celui de la
  limite).
- **Fonctions en escalier** (`limits/piecewise.ts`, `evaluatePiecewiseLimit`, V60,
  2026-10-14) : `floor`, `ceil`, `round`, `sign`/`sgn` dépendant de la variable sont tranchées
  par `evaluateLimit` AVANT toute stratégie (la substitution directe ne voit pas les sauts :
  `floor(x)` en 1 rendait 1). Chaque appel g(u) devient la constante qu'il vaut au voisinage, du
  côté demandé : L = lim u (moteur) ; L hors d'un saut → g(L) (exact sur un rationnel, flottant
  sur un irrationnel loin du saut, refus à moins de 10⁻⁹) ; L sur un saut (entier, demi-entier
  pour `round`, 0 pour `sign`) → le côté lu sur la limite de 1/(u − L) (±∞), **confirmé** sur
  u − L en a ± 10⁻³, 10⁻⁴, 10⁻⁶ (en ±∞ : ±10³, 10⁴, 10⁶), non nul et du signe annoncé — le moteur
  rend +∞ même quand u − L ≡ 0 de ce côté (`sign(x+|x|)` en 0⁻), d'où un refus ; π tapé `π`
  (variable du parseur) vaut la constante dans ces évaluations ; u → ±∞ → `sign`
  vaut ±1, `floor`/`ceil`/`round` tendent vers cet infini **seulement si l'appel est toute
  l'expression**. Le reste se calcule par le moteur. Sans côté, en un point fini : les deux
  côtés, différents → `does-not-exist` / `sides-differ` (`floor(x)` en 1 : 0 et 1 ;
  `floor(sin x)` en 0 : −1 et 0), égaux → leur valeur (`floor(x^2)` en 0 = 0). **Refus**
  (`unsupported`) : appels imbriqués, argument sans limite ou côté illisible, `floor(x)/x` ou
  `x − floor(x)` en ±∞, `mod`/`gcd` appliqués à la variable (fonctions des entiers). Les étapes
  du résultat sont vidées (elles parleraient du reste). Tests : `limits/__tests__/step-functions.test.ts`.
- **Domaine d'un côté, raison du « pas de limite », oscillation** (`limits/evaluate.ts`,
  2026-10-14). Deux champs optionnels de `LimitResult` (`limits/types.ts`) :
  `definedSide: 'left' | 'right'` — limite bilatérale en un point fini où f n'est définie que
  d'un côté au voisinage (`\ln x`, `\sqrt{x}` en 0 → `'right'`, `\sqrt{-x}` → `'left'`) : la
  valeur est celle de ce côté (convention lycée, x → 0⁺), `direction` reste `'both'` ; absent si
  un côté est demandé, en ±∞, ou si l'étude du domaine n'a pas montré de côté unique
  (`\sqrt{\cos x}` en π/2 n'est pas vu). `noLimitReason`
  (`NoLimitReason`) sur un `does-not-exist` : `'outside-domain'` (f non définie au voisinage du
  côté demandé : `\sqrt{x}` en −1, `\ln x` en −∞), `'sides-differ'` (gauche ≠ droite : `1/x` en
  0, `x^{-1/3}` en 0), `'oscillation'`. L'analyse côté par côté (stratégie 6) se déclenche aussi
  en un **point exclu** du domaine (`isOnDomainBoundary`, `limits/one-sided.ts` : `2 + 1/x` en 0),
  et ne conclut « pas de limite » que si les DEUX côtés ont une limite exacte ou infinie
  différente — un côté non conclu laisse la main aux stratégies suivantes. **Oscillation** (`oscillatesWithoutLimit`, stratégie
  6.5, après l'analyse côté par côté ; les stratégies 7 à 7.7 la suivent) : `a\sin(u) + b`, `a\cos(u) + b` (a ≠ 0 et b constants ; somme à un
  seul terme variable, facteur ou diviseur constant, opposé) avec u → ±∞ du côté demandé — en
  bilatéral en un point fini, des deux côtés (`\sin\frac{1}{x}` en 0). Les limites trouvées
  avant restent (`\frac{\sin x}{x}` en +∞ = 0, `x\sin\frac{1}{x}` en 0 = 0) ; `x\sin x`,
  `\sin x + \cos x` restent `unsupported`. **Amplitude exponentielle** (stratégie 2.4,
  `oscillatingFactorWithoutLimit`, V274, 2026-12-24) : `A\sin u` ou `\frac{A}{\sin u}` (ou cos), A
  contenant une exponentielle → ±∞ ou une limite non nulle (au dénominateur : toute limite, les
  zéros de sin u sont des pôles qui s'accumulent) → `does-not-exist` / `'oscillation'`
  (`\frac{1}{e^{-1/x}\sin\frac{1}{x}}` en 0, rendu +∞ avant). Sans exponentielle, le refus de V71
  demeure (`\frac{1}{x\sin\frac{1}{x}}` en 0). Dans `limits/sign-tracking.ts`, un sinus dont le
  facteur sort des flottants est échantillonné plus loin du point, et son zéro reste sans signe ;
  un zéro dû aux seuls flottants (`e^{-1/x}(x-1)` en 0⁺) prend son signe au plus près du point où
  l'expression est lisible.
  Un facteur qui oscille ne déclenche pas l'analyse
  côté par côté du produit (`tryProductOfLimits`). Tests :
  `limits/__tests__/domaine-oscillation-exactitude.test.ts`.
- **`integration/integrators/quadratic-denominator.ts` `factorQuadratic`** : trinôme lu par
  `toPolynomial` (toute écriture : `x(x-5)+6`, `(2x-1)(2x+1)` passent), racines par
  `quadraticRootParts`. Le littéral `x² − a²` garde sa lecture par `extractQuadraticCoefficients`.
  **`factoredDenominator`** écrit le dénominateur à facteurs entiers (décision de David du
  2026-10-12), plus d'exception : `k(q₁x − p₁)(q₂x − p₂)`, rᵢ = pᵢ/qᵢ, `k = a/(q₁q₂)`, par
  `integerLinearFactorNode` (`factor/common-root.ts`) — `4x² − 1` devient `(2x - 1)(2x + 1)`,
  `2x² − 2` reste `2(x - 1)(x + 1)`. La décomposition (`partial-fractions.ts`, `factorDenominator`
  cas 7 `integerLinearPower`) lit `px + q` et `(px + q)^n` à coefficients rationnels par
  `toPolynomial` : les coefficients restent calculés sur la base 1/(x − r)ʲ, la primitive écrit le
  facteur entier, A/(x − p/q) donnant A ln|qx − p| (et A·q^(j−1)/(1 − j)·(qx − p)^(1−j) pour
  j ≥ 2). Primitive de 1/(4x² − 1) : `\dfrac{1}{4}\ln|2x - 1| - \dfrac{1}{4}\ln|2x + 1|`, plus
  `\ln|x - \dfrac{1}{2}|`. Coefficient dominant 1 : rendu inchangé.
- **`pedagogical-integration/_helpers.ts` `tryDetectPartialFractions`** : racines et
  coefficients A, B exacts (`Rational`) au lieu de flottants « rationnels » ; la décomposition
  s'écrit `\frac{3}{2(x - 1)} + \frac{1}{2(x + 1)}` (plus `\frac{1.5}{x - 1}`), le signe dehors.
  L'explication de `decompose-rational` écrit le dénominateur factorisé par
  `factorizationToNode` : `4x^2 - 1 = (2x - 1)(2x + 1)`, une égalité vraie (K21, V22 : elle
  annonçait `(x − r₁)(x − r₂)` sans le coefficient dominant). Depuis le 2026-10-12, la
  décomposition elle-même porte sur ces facteurs entiers (`integratePartialFractions`,
  `pipeline.ts`) : `\frac{1}{2(2x - 1)} - \frac{1}{2(2x + 1)}` (A′ = A·q), primitive
  `\dfrac{1}{4}\ln|2x - 1| - \dfrac{1}{4}\ln|2x + 1|` (coefficient devant, comme le moteur) ; les facteurs annoncés (`factor1`,
  `factor2`) sont ceux du dénominateur factorisé. Un facteur `px + q`, p ≠ 1, ajoute la liaison
  `p`, qui fait écrire les formules en `$\int \dfrac{A}{px+q}\,dx = \dfrac{A}{p}\ln|px+q|$`. Un coefficient nul
  (P et Q ont un facteur commun, `(3x + 1)/(6x² − x − 1)`) laisse un seul terme
  (`\frac{1}{2x - 1}`) au lieu du refus d'avant.

Tests : `limits/__tests__/factorisation-noyau.test.ts`,
`pedagogical-limits/__tests__/factorisation-noyau.test.ts`,
`integration/__tests__/denominateur-trinome-noyau.test.ts` (F′ = f par `areEquivalent`),
`pedagogical-integration/__tests__/elements-simples-exacts.test.ts`, facteurs entiers :
`{integration,pedagogical-integration}/__tests__/elements-simples-entiers.test.ts` ; K21 :
`pedagogical-limits/__tests__/{valeur-exacte,point-fractionnaire,terme-preponderant}.test.ts`,
`pedagogical-integration/__tests__/explications-exactes.test.ts`.

_Vérifié le 2026-12-08._

### Le ménage (lot 3b)

Supprimés, faute d'appelant hors de leurs tests (grep sur `src/`, `scripts/`, `tests/`, chaînes
comprises) : `transform/` entier (`factorAlgebraic`, `factorize`, `factorizeH`…) ; les formules
somme → produit `trigFactorizationRules`, `hypFactorizationRules` et les agrégats
`allTrigRules`, `allHyperbolicRules`, lus par `transform/` seul ; dans `analysis/structures.ts`,
`isQuadraticForm`, `isFactoredForm`, `hasCommonFactor`, `detectStructure` ; avec eux
`analysis/polynomial-analysis.ts` (`analyzePolynomial`, `getPolynomialCoefficients`…, dont
`isQuadraticForm` était le seul lecteur) ; `analyzePolynomial` de `sign/helpers/interval-sign.ts` ;
`isRootAt` de `pedagogical-limits/helpers.ts`.

Doublons qui restent, chacun pour un autre besoin :

- **Carré parfait** : `isPerfectSquareTrinomial` (`analysis/structures.ts`) lit des termes
  **symboliques** (`sin²x + 2 sin x cos x + cos²x`, plusieurs lettres) pour l'intention
  `factored` de `pedagogical-simplify` (règle `perfect-square-trinomial`, hors du domaine des
  coefficients) ;
  `polynomialIdentity` (stratégies) des coefficients entiers d'un polynôme d'une lettre ;
  `tryFactorPerfectSquareTrinomial` (`normal/normalize.ts`) une `NormalForm`, sur le chemin du
  décideur (ADR 0006).
- **PGCD de monômes** : le contenu de `common-factor.ts` lit l'écriture sans développer deux
  sommes, avec des facteurs non polynomiaux (`eˣ`, `(x+1)`) et une politique « PGCD entier
  seulement » ; `gcdMonomials` (`normal/monomial.ts`) travaille sur la forme normale (chemin du
  décideur, et `solve`).
- **Division de polynômes** : `deflate` / `divideOutRoot` (noyau, ℚ, par x − r) ;
  `divideUnivariate` (coefficients algébriques, utilisée aussi par `partial-fractions.ts` et le
  grapheur) et `exactDividePolynomials` (multivariée), toutes deux dans `normal/`.
- **Extracteurs de coefficients** : `toPolynomial` / `toRationalFunction` (noyau, exacts) ;
  `toUnivariateView` (`normal/`) ; (`asPolynomial` et `polyToNode`, lecteur en flottants de
  `pedagogical-limits/helpers.ts`, supprimés après V26 : le terme dominant en ±∞ passe au noyau) ;
  `extract{Quadratic,Cubic,Quartic}Coefficients` (`solve/`, coefficients `MathNode`).
- **Δ** : un seul calcul exact sur ℚ, `discriminant` (`factor/quadratic.ts`). Les autres
  calculent en `MathNode` pour l'afficher (`pedagogical-solve/quadratic.ts`, `solve/`) ou en
  flottants sur des coefficients décimaux (`domain/preimage.ts`, `common/quartic-roots.ts`,
  solveurs de degré 3-4 de `solve/`).

_Vérifié le 2026-12-08._

## Points ouverts connus (remesurés le 2026-12-08)

Chaque point a été rejoué le 2026-12-08 sur la conduite de l'Atelier (`runInput`, comme
`pnpm math`) ou sur le moteur directement ; un point corrigé depuis son relevé le dit, avec ce qui
l'a corrigé.

- Fusion des deux moteurs : `reduced` et `cleanest` ne passent plus par `normalize` (2026-10-23),
  `expanded` non plus (2026-10-25, chantier normalize-usages). Les copies locales de
  `denormalize(normalize())` passent par `canonicalForm` (lot b), et les appels écrits en
  ligne qui restaient aussi (chantier canonical-form, 2026-10-27), sans rien changer à l'écran.
  Une règle ESLint (`no-restricted-syntax`, `eslint.config.js`) refuse tout nouvel appel en
  ligne ; deux exceptions marquées : la définition de `canonicalForm` et le lambda
  `canonicalExponent` de `normalize.ts` (import circulaire).
  **Fusion finie** (chantier `fusion-moteurs`, clos le 2026-12-13, journal
  `docs/archive/wip/fusion-moteurs-progress.md`). Repli de `.simplifier` tranché le 2026-12-13 (ADR 0007) : sans étape de `pedagogical-simplify`, l'expression reste écrite, sauf un calcul de
  nombres (`without-steps.ts`). Les étapes que seul le repli
  savait faire ont été écrites d'abord (#3949, #3961). Les calculs internes ne passent plus par
  `simplify()` (2026-12-13) : une valeur montrée (valeur d'une lettre dans un refus, appel `f(a)`
  remplacé, exposant à paramètre, coefficient de Taylor) par `reduced` (`pedagogical-simplify/reduced.ts` :
  `réduire`, coupé avant l'étape qui change le domaine — `ln(−2a)` ne devient pas `ln a + ln(−2)` —
  puis mis au propre ; chaque morceau sans lettre est remplacé par sa valeur exacte à afficher quand
  elle est plus courte — `exp(0)` → `1`, `a^{2+1}` → `a³` — et le moteur repasse) ; Taylor par
  `reducedUnderCondition` (`a/a` → `1`, comme `simplify()` avant : la dérivée n'est vérifiée qu'au
  centre pour une valeur d'essai, puis le coefficient en chiffres ; `√(ax)` en 1 est moins réduit
  qu'avant, juste) ; une décision (dénominateur nul, écart exact
  de `piecewise-solve.ts`, degré et paramètres de `parameter-refusal.ts`) par `canonicalForm`.
  Le repli de `.simplifier` non plus (2026-12-13, voir
  [§ Deux moteurs](#deux-moteurs-de-simplification-et-leur-fusion-adr-0007)) ; le module
  `simplify/` est supprimé (PR 5, #4032, 2026-12-13), sa fonction de coût gardée dans `common/cost.ts`. Entrée du moteur
  pédagogique renommée `rewrite(node, { toward })` le 2026-12-13 (le moteur de règles bas niveau,
  qui portait ce nom, est devenu `rewriteToFixpoint`, retiré en PR 6, #4036, faute d'appelant).
- Restes du chantier fusion-moteurs (2026-12-13, aucun cas réel d'élève, rien au registre) :
  `cosh² − sinh² → 1` n'est plus montré nulle part (identités hyperboliques chargées seulement
  avec `enableHyperbolic`, que rien ne demande en production ; à activer là où un modèle du
  post-bac en aura besoin) ; le `timeoutMs` de `rewrite` est un `setTimeout`, il ne coupe pas un
  calcul synchrone (seule la boucle du moteur pédagogique le lit entre deux itérations) ; mesuré le
  2026-12-14 sur 31 entrées lourdes, budget 500 ms : pire cas `(x+y)^{200}` développé en 1,1 s,
  `(x+y+z)^{30}` en 0,8 s, tout le reste sous 0,5 s — la vraie borne est `MAX_TERMS` (2 000 termes,
  `pedagogical-simplify/expand.ts`), rien à corriger sans cas réel ;
  `.simplifier ∛(−(−8))` → `∛8` ; `√(x²y²)` et
  `⁴√(x⁴)` non simplifiés, même avec `avec x > 0` ; `sqrt-denominator` ne traite pas
  `x/(2√x)` ; `ln-product` coupe un facteur négatif ; les étapes d'une ligne de session ne sont
  pas branchées (journal § 3.8).
- ~~Racine nommée devant le décideur~~ : corrigé le 2026-12-14. `cbrt(u)` et `root(u, n)`, que
  rendent `denormalize` (donc `canonicalForm`) et le solveur, prennent la forme `ⁿ√u` des
  parseurs à l'entrée d'`equivalenceForm` ; avant, `cbrt(x²) ≢ x^{\frac23}` et
  `areEquivalent(∛x·∛x, canonicalForm(∛x·∛x))` rendait faux. Aucune réponse d'élève ne passait
  par ce nœud (`normal/__tests__/racine-nommee-cbrt.test.ts`).
- Restes de simplify-carte jamais versés ici (relevés le 2026-10-27 dans
  `docs/archive/wip/simplify-carte-progress.md`) :
  - **bascule des modèles existants** vers la correction automatique (correction écrite →
    `generatedSteps`) : « plus tard » (David, § 67-68, Q38) ;
  - ~~**`pnpm math` à brancher sur l'atelier**~~ : corrigé — depuis l'étape D du chantier
    `registre-reference` (2026-12-05), toute ligne de `pnpm math` passe par la conduite de
    l'Atelier (`runInput`, `math-terminal/session.ts`, [pnpm-math.md](../pnpm-math.md)) ;
  - **conventions d'échec des évaluateurs** (lot 6, § 100) : des évaluateurs laissent passer NaN,
    d'autres lèvent une exception qui remonte ; le lot « 6c » (une convention, un test rouge par
    site) n'a pas été fait ; le signe d'un pôle suit le dénominateur (D34, David, 2026-11-24) :
    `evaluateNumeric` lit le signe du numérateur au point même, mais `classifyWithSign` relit les
    deux côtés (`limits/__tests__/signe-du-denominateur.test.ts`, 2026-12-24) ;
  - **`tidy` dans `evaluate`** (§ 13, option B) : A choisie (une fonction « valeur exacte à
    afficher », `exactValueToShow`), « B reste possible plus tard » ; `eval/evaluate.ts`
    n'appelle toujours pas `tidy` ;
  - **Q29** (§ 62) : `eˣ·eˣ → e^{2x}` fait ; un `(eˣ)²` tapé devait rester tel quel. Mesuré :
    `tidy` le garde, mais `.simplifier (e^x)^2` rend `e^{2x}` (étape « (aᵐ)ⁿ = aᵐⁿ ») — reste à
    trancher.
- Laissés par le chantier normalize-usages (2026-10-26), écritures de `expanded`, aucune
  valeur fausse : `(x+1)/π → x/π + 1/π` et `(x+1)/√2 → ½√2x + √2/2`, deux écritures (le
  coefficient ne passe devant que pour un dénominateur entier) ; `√8(x+1) → 2√2x + 2√2` ;
  ordre d'une somme d'exponentielles (`.développer eˣ(e^{2x} + 1 + e^{3x})` → `e^{3x} + eˣ +
e^{4x}`) ; `x(1/x − 1) → −x + x/x` (voulu, David, 2026-12-25, V78 : `x/x` ne devient
  pas 1 sans condition ; dans l'atelier, le bouton « Simplifier pour x ≠ 0 » donne `−x + 1`). `√x√x` → rien à développer (produit
  sans parenthèse), mais `√x³√x → (√x)⁴` (une puissance de racine déjà écrite) et
  `∛x∛x → (∛x)²` se regroupent encore ; `(√x)⁴`, `(√x)⁶` ont leur bouton `x²`, `x³` « pour x ⩾ 0 »,
  comme `(√x)²` (règle `even-power-sqrt`, V79, David, 2026-12-25), réduite en dernier pour que la
  ligne garde le reste du calcul (`withSqrtPowersReduced`, `finish.ts`).
- Laissés par le § 4.2 de tidy-conditions (2026-10-26, `domainChanges` par ensembles), aucune
  valeur fausse : à plusieurs lettres, une réécriture qui rétrécit le domaine n'a ni bouton
  ni simplification quand une condition d'après porte sur deux lettres sans être affine, ou
  partage une lettre (`ln((x+y)z)` a son bouton « pour x+y > 0 et z > 0 » depuis le 2026-11-29,
  L62 ; depuis le § 5, L5, `ln(xy) → ln x + ln y` a son bouton « pour x > 0 et y > 0 ») ; à plusieurs
  lettres encore, `√x √y → √(xy)` (élargit) n'a pas de note ; `.simplifier ln(6x) − ln(2x)`
  s'arrêtait sur `ln 6 + ln x − (ln 2 + ln x)` (corrigé le 2026-11-29, V84 : la ligne garde
  l'écriture, le bouton « pour x > 0 » rend `ln 3` en étapes, `finish.ts`) — corrigé en PR D : `ln(xy) − ln(xy)`, `ln(2x) − ln(2x)`, `ln(x(x+1)) − ln(x(x+1))`
  ont leur bouton `0` (parenthèses implicites écrites après la phase A, et dans `engineAlternative`
  la réponse de `tidy` seul quand elle est plus courte) ; une condition dont les points
  exclus n'ont pas d'écriture exacte reste entière (`x³ − x − 1 ≠ 0`, mais la note propose
  « dans ℝ \ {1,3247179572447458} », un décimal ; les irrationnels exacts
  s'écrivent depuis le § 5, `x ≠ √2`, et la racine de `a x³ + b` depuis V276, `x ≠ ∛2`,
  `cubeRootOf` dans `tidy/conditions.ts`) ; le bouton d'un calcul qui passe par
  une étape plus étroite que sa condition n'a pas d'étapes (`e^{ln(x²)}` → `x²`, pour x ≠ 0, a
  depuis le 2026-11-29 l'étape `e^{ln a} = a`, L63 ; `ln(xy) − ln(xy)` celle de `tidy` seul, V80). Corrigé ensuite : `e^{k ln a + c}` (k et a > 0 rationnels)
  se réduit en `aᵏ e^{c}` dans `normalize` (`e^{2 ln 3}` → `9`, `e^{1 + ln 2}` → `2e`, § 5,
  L6 ; `e^{2 ln x}` garde son écriture) ; `e^{ln a}` pour un nombre `a ≤ 0`
  (`e^{ln(−3)}` donnait −3, `e^{ln(−1/2)}` était équivalent à −1/2) n'est plus réduit, ni par
  `normalize` ni par le moteur pédagogique (`isNonPositiveConstant`). Depuis V275
  (2026-12-26), `.simplifier` refuse un calcul sans valeur, avec la phrase du calcul tapé seul :
  `ln(−1/2)`, `√(−4)`, `tan(π/2)` (`domainRefusalIn`), `2/0`, `x + 1/(3−3)`
  (`zeroDivisionRefusalIn`, `cli/core/value-refusal.ts`) ; `arcsin(2)` et `(1,5)!` restent écrits,
  avec la note de l'Atelier.
- Laissés à la clôture de tidy-conditions (2026-10-26, journal archivé
  `docs/archive/wip/tidy-conditions-progress.md`), aucune valeur fausse :
  - conditions : `sec`, `csc`, `arccosh` n'ont pas de condition écrivable (la
    simplification n'a pas lieu ; `cot u` s'écrit `sin u ≠ 0` depuis L64, 2026-12-01) ; `avoidsPeriodicPoints` limité à `cos u` / `sin u` seuls
    (`computeDomain(1/(sin x cos x))` rendait kπ au lieu de kπ/2 : corrigé, V85, 2026-11-24 —
    deux familles périodiques se réunissent en une quand c'est possible (`intersectExact`,
    `domain/periodic-families.ts`, appelé par `nonZeroSet` et par `intersect` / `union`,
    L119, 2026-11-28), `1/(sin x cos x)` et `1/sin x + 1/cos x` → kπ/2 ; depuis le 2026-11-29 (ADR 0047), `1/(sin x cos(2x))`
    s'écrit en plusieurs bases et `1/((x − 1) cos x)` avec un point isolé, cf. « Pôle isolé à
    côté d'une famille périodique ») ;
    libellés bruts (`ln(x²y) − ln(x²y)` → « pour x^2y > 0 », `ln(2xy) − ln(2xy)` → « pour
    2xy > 0 ») et conditions redondantes (« xy > 0 et x > 0 et y > 0 », non reproduit le
    2026-12-08 ; `ln(x/y) − ln(x/y)` → « x/y > 0 et y ≠ 0 ») ; condition écrite sur le facteur
    (`ln(ln(x) y)` → « pour ln(x) > 0 et y > 0 », sans `avec` proposé) ; `ln(xy) − ln y` sans
    bouton (corrigé le 2026-11-29, L65 : « pour x > 0 et y > 0 » → `ln x`) ; ~~les étapes du
    bouton ne sont pas contrôlées sur l'ensemble annoncé quand le domaine rétrécit~~ : corrigé le
    2026-12-25 (L66, `stepsHold`, `pedagogical-simplify/under-condition.ts`) ;
  - différences de ln (corrigées le 2026-11-29, V80, V81, V82) : `.factoriser ln(xy) − ln(xy)`
    (bouton « pour xy > 0 » → `0`, une étape) ; `.simplifier ln x + ln y − ln(xy)` (bouton
    « pour x > 0 et y > 0 » → `0`) ; `.simplifier ln(2x) − ln(2x)` (la ligne garde l'écriture) ;
  - ~~`tidy` : deux termes gardés sous une barre ne se regroupent pas~~ : corrigé le 2026-12-26
    (L67) pour des numérateurs entiers, `1/(1/x) + 1/(1/x)` → `2/(1/x)`, bouton « pour x ≠ 0 »
    toujours `2x` ;
  - `normalize` : `e^{k ln a}` plafonné à |k| ≤ 1000 (`MAX_EXACT_LOG_COEFFICIENT`), mais
    `exp(10000000 ln 2)` n'a pas de plafond (`canonicalForm` écrit l'entier entier, antérieur) ;
    `e^{ln 1 + x}`, `e^{2 ln e}`, `e^{2 ln √2}` gardent leur écriture dans `canonicalForm`
    (`.simplifier` les réduit, en étapes : `eˣ`, `e²`, `2`). ~~`2^{1/3}` et `∛2` ont des formes
    normales différentes~~ : corrigé, même forme normale (hachage `1*R3:2`, mesuré le
    2026-12-08) ;
  - Q14 : entre constantes, le rationnel d'abord, donc `√2 − √3 − 1` s'écrit `√2 − 1 − √3`,
    étape « On range les nombres » (V87, 2026-12-25).
- Laissés par le chantier valeurs-remarquables (2026-10-27) :
  - ~~`.domaine 1/(x − cos(π/3))` gardait `cos(π/3)`~~ : corrigé le 2026-12-24 (D31), `ℝ \ {1/2}`,
    l'étape de valeur d'abord, dans l'Atelier (`domain-steps.ts`) et dans les corrections ;
  - ~~les corrections de résolution n'avaient pas l'étape de valeur~~ : corrigé le 2026-12-24
    (D32), les cinq résolutions et l'ensemble de définition passent par `withRemarkableValues`
    (`correction-generator.ts`) ;
  - ~~`.simplifier cos(0.5π)x` → `0` sans étape~~ : corrigé, étapes « On écrit l'angle en
    fraction de π : 0,5π = π/2 » puis la valeur remarquable ; ~~`cos(\frac{-\pi}{3})` refusé
    comme écriture mélangée~~ : corrigé, → `1/2` (étapes : période, puis `cos(5π/3) = 1/2`) ;
  - revue de la PR (aucune valeur fausse), tout corrigé depuis (mesuré le 2026-12-08) :
    `sin(−(π/6))` → `−1/2` (étapes « sin est impaire », puis la valeur) ;
    `sin(π/3) + cos(π/6) + tan(7π/3)` nomme sa période (« tan est π-périodique ») dans une étape
    à elle (`withValuesTogether`) ; `cos(30° + 30°)` → `1/2` (« au propre », puis
    `cos(60°) = 1/2`) ;
  - ~~`.résoudre cos(π/5)x = 1` titre « On divise par $\cos(\frac{1}{5}π)$ »~~ : corrigé, le
    titre écrit `cos(π/5)`.
- Laissés par le chantier simplify-carte (2026-10-25), **à trancher par David**, aucun ne donne
  une valeur fausse :
  - `.intégrer` à bornes : une borne décimale dans une exponentielle mêlait les registres
    (`\dfrac{1}{2}e^{0,5} − \dfrac{1}{2}`) ; le LaTeX rend désormais `\dfrac{e^{1/2} − 1}{2}`,
    la sortie texte mêle encore (`{1/2}e^0,5-1/2`) ; paramètre au dénominateur laissé en
    fraction (`0,5e^{ax}` de 0 à 1 → `(e^a − 1)/(2a)`, avec « (a ≠ 0) ») ; `0,5x²` de 0 à a →
    `\dfrac{1}{6}a³` ;
  - `.simplifier` : ~~`x(−eˣ)e` non regroupé~~ : corrigé le 2026-12-25 (V83, `−x e^{x+1}`,
    `after-tidy-rules.ts`) ; `\frac{e^{2x}x}{eˣx}` : `cleanest` rend
    `\frac{x eˣ}{x}` ; l'Atelier garde la ligne et propose `eˣ` « pour x ≠ 0 » (V276 : un
    nombre non nul ne demande aucune condition, `essential` dans `tidy/conditions.ts`) ;
  - ~~`factored` sur `(a+b)(a−b)/((a−b)(a+b))` rend `(a+b)·1/(a+b)`~~ : l'intention rend `1`,
    et `.factoriser` répond « n'est pas une somme » avec le bouton `1` « pour a−b ≠ 0 et
    a+b ≠ 0 » ; facteurs opposés non reconnus (`(x²−1)/(1−x)` → `(x−1)(x+1)/(1−x)`) ;
    ~~`MAX_FRACTIONS = 8` coupe en silence~~ : autant de tours que de fractions, 20 au plus
    (L72, 2026-12-25, `pedagogical-simplify/rewrite-limit.ts`) ;
  - ~~`tidy` : `reduceFractionOfSums` ignore `domain`~~ : corrigé, avec un domaine acquis
    (`domain: [1/(x−1)]`) `(2x−2)/(x−1)` → `2` ; sans, il reste `2(x−1)/(x−1)` (S3, voulu) ;
  - ~~`toCustom` écrit `(1/2)^xe^x`, illisible en syntaxe maison~~ : corrigé le 2026-12-26 (V97), une
    espace sépare un exposant d'UNE lettre de la lettre qui suit (`(1/2)^x e^x`, `a^b c`) ; `x^2y` et
    `2^xsin(x)`, qui se relisaient, ne changent pas (`gluesExponentToLetter`).
- Solveur du second degré à paramètre (relevé le 2026-10-26, revue de #1797, visible aussi au
  degré 3 par `x(ax² + bx + c) = 0`) : `x² − ab = 0` rendait `±√a·√b` si `4ab ≥ 0` (faux pour
  a, b < 0) — corrigé (V92, 2026-11-24) : un discriminant monôme (coefficient positif, constantes
  π, e comprises) à au moins deux lettres de puissance impaire, ou à une avec des carrés, garde
  ses lettres impaires sous une seule racine (`±√(ab)` si `ab ⩾ 0`, `x² − 4ab` → `±2√(ab)`,
  `x² − πab` → `±√π√(ab)`, `x² − abc` → `±√(abc)`, `x⁴ − ab` déjà `±⁴√(ab)`) ; les carrés et le
  coefficient sortent, et la condition est celle de la racine écrite (`x² − a²b` → `±|a|√b` si
  `b ⩾ 0`, `x² − a²bc` → si `bc ⩾ 0`) ; une lettre sortie en entier de la racine annule Δ quand elle est
  nulle : la racine double de ce cas s'ajoute avec sa condition (V124 : `0 si a = 0`), et chaque
  racine porte alors la sienne (`{ |a|√(bc) si bc ⩾ 0 ; −|a|√(bc) si bc ⩾ 0 ; 0 si a = 0 }`). Une
  valeur déjà solution sans condition l'emporte sur sa jumelle conditionnelle (`x³ − a²bx = 0`,
  `x⁴ − a²bx² = 0` : 0 une seule fois, sans condition). Deux conditions différentes restent deux
  cas (`(x² − a²b)(x² − c²d) = 0` : `0 si a = 0` et `0 si c = 0`). Une lettre aussi présente dans le
  coefficient de x² n'ajoute rien (`a²x² − bc = 0` : pour a = 0 ce n'est plus un second degré) ;
  l'Atelier refuse d'ailleurs une équation dont le coefficient dominant dépend d'une lettre
  (`a²x² − bc = 0`, `ax² − 1 = 0`, `x(ax² + bx + c) = 0` : « Le résultat dépend de a : donne-lui
  une valeur (a = 2) pour l'étudier. », `cli/core/parameter-refusal.ts`).
  Filet : un discriminant non lu dont la forme canonique écrirait deux racines de lettres garde
  `√Δ` entière (non vérifié le 2026-12-08) ; ~~`ax² − 1 = 0` → condition `a ≥ 0` au lieu de
  `a > 0`~~ : refusé par l'Atelier (ci-dessus) ; conditions non réduites (`x² + a + b = 0` →
  « si −4a − 4b ⩾ 0 » ; `x² + α = 0` dit désormais « si α ⩽ 0 »), racines peu lisibles
  (`√(−4α)/2`) ; ~~`x³ + a²x = 0` → 0, puis deux racines nulles si a = 0~~ : corrigé, → `{0}` ;
  étapes détaillées en double, coefficient « a » homonyme du paramètre (non vérifié le
  2026-12-08 : l'Atelier ne montre pas d'étapes pour ces équations).
- Solveur pédagogique, écritures perfectibles (simplify-carte § 87, § 89), **à trancher par
  David** : x à droite (`4 < 2(x−1)` → `2 < x − 1`, puis − x, − 2, ÷ (−1) ; échanger les
  membres ?) ; `\frac{2}{3}x = 0,5` → « On multiplie par 1,5 » ; `0,5x = \frac{x}{3} + 1` → « On
  divise par 1/6 » ; correction de question d'une inéquation sans `stepsAsShown`
  (`-0,25(x−2) ≥ 1` → « On divise par −1/4 », l'Atelier dit −0,25) ; le pipeline rationnel
  multiplie la fraction tapée pour n'avoir que des entiers (`(x − 0,5)/(x + 1) > 0` annonce
  `P(x) = 2x − 1`) ; `(x − 1)/(x² − 1) ≥ 0` raisonne sur la fraction simplifiée (le 1 interdit
  disparaît des étapes, réponse juste) ; `x² < −1` sans étapes.
- `pedagogical-evaluate/` réduit à des types (importés par `pedagogical-arithmetic/`).
- Cycle dans `runPatternLoop` (`pedagogical-simplify/pipeline.ts`) : sur `x(1+1)` et
  `x(1-1)`, `sum-cubes-numeric` (et `diff-squares-numeric`) tirait jusqu'à la limite de
  20 itérations sans point fixe. **Corrigé le 2026-10-11** : les règles d'identité de
  `factored` ne touchent plus un nombre seul (`factoriserIdentityRules`, mesuré le 2026-12-08 :
  `x(1-1)` → `0` en une étape « On réduit chaque facteur »). Les règles d'origine
  (`algebraicFactoringRules`) ne servent plus qu'à travers elles : les autres intentions ne
  les chargent pas. À sa limite
  (`DEFAULT_MAX_ITERATIONS = 20`), la boucle s'arrête et le dit en console, avec les dernières
  règles et sans l'expression (L15, 2026-12-25).
- Cubique à trois racines réelles irrationnelles (`handleCubicThreeReal`, `x^3-3x+1=0`) et
  quartique résolue en flottants (`numericToSymbolic`, `quartic.ts`, `x^4-x-3=0`) : les
  racines sont des flottants arrondis à 10 décimales, marqués `exact: false` depuis L27
  (2026-11-01) ; `canonicalForm` en fait une fraction décimale (`-36706743/19531250`).
  **Écriture corrigée le 2026-12-03 (V190, PR C10a de `registre-reference`)** : `.solve` lit
  `exact: false` et répond `S ≈ {−1,8794 ; 0,3473 ; 1,5321}` (4 décimales, un seul « ≈ » ;
  `hasApproximateSolution`, `cli/commands/solve-latex.ts`), une inéquation `S ≈ ]…[` d'après les
  zéros inexacts du tableau de signes (`approximateInequalitySet`). La forme trigonométrique
  exacte n'est toujours pas écrite. Les **bicarrées** (`x^4-2x^2=0`) et `x²(ax²+bx+c)` ne passent
  plus par les flottants : u exactes par `quadraticSolver`, puis ±√u (`exactQuadraticRoots`,
  `squareRootsOf`, `quartic.ts`) → `S = {−√2 ; 0 ; √2}`.
- `.solve` rend ses solutions **rangées** (`quantities`, C10a-N4 : `solution1`…, `x₁`, valeur
  à pleine précision, `text`, `exact`, `fraction` si rationnelle ; `solutionQuantities`), pour la
  calculatrice. Pas pour une inéquation. Avec `dans [a ; b]` aussi depuis K9a du chantier
  calculatrice (2026-12-06, `intervalSolutionQuantities`, `rankedQuantities`) : ensemble fini, en
  radians, sans lettre libre. Une valeur interdite seulement approchée d'une inéquation s'écrit
  aussi `S ≈ …` à 4 décimales (V197, `isComputedFloat`).
- **PR C10b-1 de `registre-reference` (2026-12-04)** — `.solve` d'une équation à une inconnue à
  ensemble FINI (avec ou sans `dans`) rend aussi ses **points** (`points`, `AnswerPoint` /
  `AnswerCoordinate` de `cli/web/types.ts`, `solutionPoints` de `cli/commands/solve-points.ts`) :
  `point1`…, triés par abscisse ; chaque coordonnée a `value`, `exact`, `text` (comme
  `quantities.text`), `latex` (exacte, sinon l'approchée à 4 décimales) et `node` quand elle est
  exacte. Ordonnée : le membre de droite s'il ne contient pas l'inconnue (`f(x) = 3` → 3), sinon le
  membre de gauche en la solution (`f(x) = g(x)` → f(x)). Pas de points en degrés, pour une
  inéquation, une famille sans intervalle, une solution sous condition. `writeTyped` les écrit à la
  française. **Méthode approchée** de `.solve … dans I`, I UN intervalle borné : le balayage
  (`findNumericRoots` d'`analysis/roots.ts`, exporté) complète TOUJOURS l'exact
  (`completedZeros`, `solve.command.ts`) — sin, cos ou tan d'un argument non affine
  (`sin(x²)`, `cos(1/x)`) est un échec de l'exact depuis V198 (2026-12-06) : il ne rendait que
  la période k = 0 de u = α + 2kπ, présentée comme complète ; le balayage donne alors toutes les
  solutions, approchées. Bornes ouvertes ou fermées respectées ; un candidat qui
  n'annule pas l'expression à l'échelle de ses voisines est un saut (`floor(x) = 0.5`,
  `annulsFunction` de `critical-points.ts`) ; un zéro du balayage à moins d'un demi-pas d'un
  zéro exact est celui-là. Si le balayage ajoute un zéro, ou si l'exact a échoué, l'ensemble
  s'écrit `S ≈ {…}`, les solutions exactes gardant `exact`/`node` dans leurs points (produit nul
  résolu facteur par facteur, `exactFactorZeros`) ; rien trouvé après un échec de l'exact : refus
  `EQUATION_UNSOLVED` « Je n’ai trouvé aucune solution dans cet intervalle. » (le balayage ne
  garantit pas l'absence). Famille périodique tronquée, réunion, borne infinie, degrés : la
  réponse ou le refus d'avant ; lettre libre : le refus du paramètre, comme sans `dans`. Limites
  connues : une racine double hors des 200 échantillons (`e^x − x − 1` dans [−1 ; 1,3] : « aucune
  solution » ; dans [−1 ; 1], 0 tombe sur un échantillon et se voit), une solution sur tout un
  palier (`floor(x) = 0`) ne sont pas vues. **Sans intervalle**, l'équation non
  résolue dit d'en donner un (`unsolvedWithoutIntervalMessage`, code `EQUATION_UNSOLVED` gardé).
  La vue Graphe pose ces lignes pour ses zéros et intersections ([grapheur.md](../grapheur.md)).
- **PR C10b-2 de `registre-reference` (2026-12-04)** — les **extremums de `.variations`**.
  Ils sont rangés en `points` (`extremaPoints` de `cli/commands/variations-points.ts`, champ
  `extremum` : `local_minimum`…), avec ou sans `dans`, absents s'il n'y en a aucun. Sur UN
  intervalle borné (points exclus permis), l'étude exacte est contrôlée par un **balayage de f**
  (`extremaOnInterval` de `variations/extrema-on-interval.ts`) : 2 000 échantillons, paliers
  sous le bruit de calcul ignorés, changement de sens affiné par la section dorée, gardé seulement
  si f est continue au point (ni pôle, ni saut de `floor`). Il lit f, pas f', donc il voit le
  minimum anguleux de √|x − 2|. Un extremum du balayage sans extremum de même sens de l'étude dans
  son encadrement fait passer la réponse en **extremums approchés** (`approached: true`,
  `answer` en LaTeX, « Extremums approchés : … »). Chaque extremum vient alors du balayage, et
  garde l'écriture exacte de l'étude (ou d'un point critique exact) quand il y en a une au même
  endroit ; tous sont locaux (l'étude de sin(x²) sur ]−10 ; 10[ rangeait des maximums en
  minimums). Dérivée non calculable ou f'(x) = 0 non résolue, avec un intervalle borné : les
  extremums du balayage (« Je ne sais pas étudier le signe de la dérivée ; … », « Je ne sais pas
  résoudre f'(x) = 0 ; … »), et un refus `VARIATIONS_UNSUPPORTED` s'il n'en trouve aucun. Sans
  intervalle : un refus qui en demande un pour la dérivée non calculable
  (`studyWithoutIntervalMessage`) ; pour f'(x) = 0 non résolue, la réponse d'avant (dérivée,
  limites : `(x+1)^x`) plus une phrase qui en demande un (`intervalHintMessage`). **Garde de coût** :
  au-delà de 40 extremums trouvés par le balayage, l'étude exacte n'est pas lancée
  (`crowdedExtrema`, « Trop d’extremums pour une étude exacte ; … ») : elle coûte ~16 ms par
  extremum, et la vue Graphe pose la question à chaque fenêtre. `extremaBetween` est la même
  méthode pour le DSL de géométrie (`extrema(f)`). Le bruit de calcul est relatif aux deux valeurs
  comparées (une exponentielle ou un pôle ailleurs n'aveugle pas le balayage) ; une pointe raide
  (|x|^0,2) passe le contrôle de continuité, son saut diminuant avec le pas. Une **borne fermée**
  est un extremum local quand f y est continue et la première valeur différente plus grande ou
  plus petite (`sqrt(abs(x-1)) dans [0 ; 5]` : maximums f(0) et f(5)) ; l'étude la juge elle-même
  quand elle fait foi. Une abscisse à un bruit de 0 est ramenée à 0 si f(0) est au moins aussi
  extrême, une ordonnée sous 10⁻¹⁰ vaut 0 (jamais `f(-7,45 × 10⁻⁹)`). **Repliement** : le balayage
  est refait avec un pas divisé par 1,618 puis 2,414 (facteurs irrationnels) ; s'il ne trouve
  jamais deux fois de suite autant d'extremums, refus « Trop d’extremums pour les lister dans cet
  intervalle » (`status: 'dense'`, sin(100x) sur ]0 ; 1000[), et aucun point. Limite : un
  extremum plus étroit qu'un pas (1/2 000 de l'intervalle) peut échapper au balayage.
- **Valeur absolue (V194, 2026-12-25)** — `variations/absolute-value.ts` : quand la dérivée échoue
  et que f contient |u|, `computeVariations` coupe le domaine là où chaque u s'annule et aux
  valeurs interdites, écrit |u| = ±u sur chaque morceau (`formulaUnderSigns`), étudie chaque
  morceau comme une fonction ordinaire, puis recolle. Images et bornes se lisent sur la formule du
  morceau (sans |u|, donc exactes) ; une valeur interdite oubliée par `computeDomain` (0 pour
  `1/(|x² − 1| − 1)`) est retirée du domaine. À la coupure, les pentes des deux morceaux, puis
  `derivativeAt`, disent si f est dérivable (`x|x|` : f'(0) = 0) ou non (`|x − 2|` : point critique `derivative_undefined`, double
  barre dans la ligne de f' du tableau, valeur 0 dans celle de f). `derivative` est alors un nœud
  `piecewise` (« −1 si x < 2 ; 1 si x > 2 »), `derivativePieces` garde f' morceau par morceau ; une
  même formule partout s'écrit une fois (ln|x| : 1/x). Un palier est cité à ses deux bouts
  (`|x − 1| + |x + 1|` : minimum global f(−1) = f(1) = 2), sans tableau. Refus d'avant quand une
  étape ne se sait pas : u = 0 ou f' = 0 non résolue, infinité de coupures (|sin x| sur ℝ), plus
  de 12 coupures, pente infinie à la coupure (√|x|), ⌊u⌋.
- **Extremum global sur une borne fermée (V200, 2026-12-25)** — `classifyGlobalExtrema` cite toute
  borne fermée où la valeur globale est atteinte, même si un extremum intérieur l'atteint aussi
  (`x³ − 3x` sur [−2 ; 3] : f(−2) = f(1) = −2) ; extremums rangés de gauche à droite. Deux
  images proches se comparent par leur différence exacte (`sameImage` : 1600/e⁴⁰ n'est pas 0).
- **u^v, x dans u et dans v (V201, 2026-12-25)** — `isVariablePower` (`common/variable-base-and-exponent.ts`) :
  définie pour u > 0 seulement, donc strictement positive ; `solve` conclut « pas de solution » pour
  `u^v = 0`, et f' de `x^x` se résout. L'image s'écrit `e^{−1/e}` (`(1/e)^u → e^{−u}` dans
  `exactValueToShow`), suivie de « ≈ 0,6922 » : `needsApproximation`, seulement pour une puissance
  de e dont l'exposant contient e.
- **Ordonnée réduite (PR C10b-2)** — `normalize.ts` découpe `b^{p/q}` (b rationnel > 0, q ≥ 3,
  |p| > q) en `b^k · ᵠ√(b^r)` (`splitRationalBaseRoot`, le cas `√5³ = 5√5` étendu), rationalise
  `ⁿ√(u/v) = ⁿ√(u·vⁿ⁻¹)/v` (`rationalizeNthRootOfFraction`, comme `√(1/5) = √5/5`), et réduit
  sin, cos et tan de ±arcsin, ±arccos ou ±arctan d'un rationnel (`reduceTrigOfInverseTrig` :
  `sin(arccos(−1/5)) = 2√6/5`, rien si |t| > 1). `exactValueToShow` compte une puissance non
  réduite comme non calculée, et `cbrt` comme un radical. Réponses changées : `∛2⁴` → `2∛2`,
  `∜(1/5)` → `∜125/5`, l'extremum de `1 + x − x⁵` → `4∜125/25 + 1`. Non réduits : base négative
  ou non numérique (`(x+1)^{5/3}`), `1/∛2`, réciproque d'un irrationnel, sec / csc / cot.
- Domaine (`domain/compute.ts`, relevé le 2026-10-15) : ~~`shiftedLinearRoot` construit un nœud
  `{ type: 'opposite', … }` à la main~~ : corrigé, il passe par `opposite` de `factory.ts`
  (invariant 2). L'inversion exacte de `ln u ⊳ c` / `e^u ⊳ c` ne couvre pas tout u non affine :
  `\sqrt{\ln(x^2+1)-1}` et `\sqrt{e^{x^2}-2}` sont refusés (« Je ne sais pas encore déterminer ce
  domaine. ») ; ~~`\ln(x^2)-1` et `log` avec c ≠ 0~~ se résolvent désormais
  (`\sqrt{\ln(x^2)-1}` → `]−∞ ; −√e] ∪ [√e ; +∞[`, `\sqrt{\log(x)-1}` → `[10 ; +∞[`,
  `\sqrt{\log_2(x)-1}` → `[2 ; +∞[`).
- Limites, évaluation flottante (relevé le 2026-10-25, simplify-carte lot 6a) : `evaluateNumeric`
  (`common/numeric.ts`), seul évaluateur flottant de `limits/` et de `evaluateAtPoint` des limites
  pédagogiques (réglage `'undefined'`), **n'évalue ni π ni e** (`null`). Depuis L76
  (2026-11-28), `lim_{x→+∞} (x+1)/(πx) = 1/π` ne tient plus à ce `null` : L'Hôpital
  (`tryDirectEvaluationExact` de `limits/lhopital.ts`) rend le quotient exact de deux limites
  finies sans valeur rationnelle ; preuve avec un évaluateur qui lit π et e :
  `limits/__tests__/l76-exact-sans-evaluateur.test.ts`. Ajouter π et e à l'évaluateur reste à
  NE PAS faire seul : l'oracle des limites voit alors quatre valeurs fausses (`ln(eˣ + 1) − x`
  en +∞ rendu −∞, au lieu de 0 ; non vérifié le 2026-12-08 — aujourd'hui `.limite` la refuse).
- Limites, laissés par le chantier limites-ecarts (2026-10-27, journal archivé
  `docs/archive/wip/limites-ecarts-progress.md`) :
  - **valeur fausse, antérieure** : `\frac{1}{e^{-1/x}\sin\frac{1}{x}}` en 0⁺ rend +∞ — sur la
    fenêtre dense de `oscillatesUnboundedNear` (`limits/sign-tracking.ts`), e^{−1/x} vaut 0 en
    flottant, aucun changement de signe n'est vu ;
  - refus (pas faux) : u^{−p/q} non entier (`(1-\cos x)^{-1/2}` en 0, +∞ attendu) ; produit
    f·u^{−n} pas toujours réécrit en quotient (`(1-x)^{-1}\ln x` en 1, `x^2(\cos x-1)^{-1}` en 0,
    alors que `\frac{\ln x}{1-x}` conclut ; `x^{-1}\sin x` en 0 → 1 depuis). Corrigés depuis
    (mesuré le 2026-12-08) : `x^3e^{-x^2+x}` et `x^2e^{-\sqrt{x}}` en +∞ → 0, `x^{\frac{4}{2}}`
    en −∞ → +∞ ;
  - ~~approché : `\frac{x^2}{x\sin\frac1x}` en 0⁺ « ≈ 0 »~~ : refusé désormais (« Je ne sais pas
    calculer cette limite. ») ;
  - paramètre de signe inconnu (`e^{kx}` en +∞ rendait +∞) : refusé depuis le chantier
    `limites-parametres` (choix A, #1869) ; la discussion selon le signe de k (choix C) est pour
    plus tard (futur chantier, David, 2026-10-27 ; journal archivé
    `docs/archive/wip/limites-parametres-progress.md`). Depuis V103 (2026-11-24,
    `limits/parametric.ts`, appelé seulement par la réponse de `.limite`,
    `cli/core/limit-answer.ts`) : une limite finie à
    paramètre dit sa condition, celle de l'existence de la valeur (`\frac{1}{x^2+k}` en 0 →
    « 1/k, pour k ≠ 0 », `\ln(x+k)` en 0⁺ → « ln k, pour k > 0 », `\tan(x+k)` en 0 → « pour
    k ≠ π/2 + nπ, n ∈ ℤ ») ; sans condition quand la valeur existe pour tout k ou quand
    l'expression tapée n'existe pas aux valeurs exclues (`x/k` en 1) ; refus quand la condition
    ne s'écrit pas (plusieurs lettres : `\frac{1}{x+a+b}` en 0) ou quand le moteur, k remplacé
    par des valeurs d'essai (k = 0 compris), trouve une autre valeur, un autre infini ou « pas de
    limite » — infinis compris. En un point fini, chaque terme pris au point compte aussi
    (`\frac{x}{x^2+k}` en 0 → « 0, pour k ≠ 0 », `\frac{1}{x}-\frac{1}{x^2+k}` en 0⁺ → « +∞, pour
    k ≠ 0 »). Les refus qui valent la même chose pour
    tout k sont rattrapés terme à terme, au-dessus du moteur (`x^2+kx`, `x+kx^2`, `x\ln x+kx`
    en 0⁺ → 0, `\frac{k^2+1}{x}` en 0⁺ → +∞) ; ~~`\frac{x}{kx+x^2}` en 0⁺ reste refusé~~ :
    → « 1/k, pour k ≠ 0 » (mesuré le 2026-12-08). Le « zéro de côté inconnu » dans
    `normalizeExtended` n'est pas fait (piste toujours ouverte ; non vérifié le 2026-12-08) ;
- Conditions de √ et ln à paramètre (Atelier), laissés par le chantier ecarts-conditions
  (2026-11-01, #2118, journal archivé `docs/archive/wip/ecarts-conditions-progress.md`), aucune
  condition fausse :
  - doublons d'écritures différentes entre la saisie et la réponse (`.intégrer \sqrt{a-1.5} x
de 0 à 1` → « a − 3/2 ⩾ 0, a ⩾ 1,5 », de même `\sqrt{a+(-2)}`, `\ln(a^3)`, `1/\sqrt{a^2}`) ;
    « a > -0 » et « a^{1:/2} » (`toCustom`) (non reproduits le 2026-12-08) ; « 2a − 2 ≠ 0 »
    non réduit, à côté de « 4a − 4 ≠ 0 » (antérieur) ;
  - contradictions affichées telles quelles (`\ln(a-3)\ln(3-a)` → « a < 3, a > 3 ») ;
  - `1/\ln(a)` garde « ln(a) ≠ 0 » brut (Q4 de David, laissé) : « a > 0, a ≠ 1 » possible ;
  - `.intégrer e^{\sqrt{a} x} de 0 à 1` : la sortie texte reste non réduite
    (`{-sqrt(a)e^{sqrt(a)*0}+sqrt(a)e^{sqrt(a)*1}}/a`, réduction `tidy` → `fusion-moteurs`) ;
    le LaTeX affiché est réduit (`\frac{\sqrt{a}e^{\sqrt{a}} − \sqrt{a}}{a}`) ; condition juste
    (a > 0).

_Vérifié le 2026-12-08._

## Décisions

| Décision                                                   | Où                                                                               |
| ---------------------------------------------------------- | -------------------------------------------------------------------------------- |
| Correction côté client                                     | [ADR 0001](../../adr/0001-correction-cote-client.md)                             |
| Réduire pour comparer (`equivalenceForm`), pas pour écrire | [ADR 0006](../../adr/0006-reduire-pour-comparer-pas-pour-ecrire.md)              |
| Un moteur, quatre intentions                               | [ADR 0007](../../adr/0007-un-moteur-quatre-intentions.md)                        |
| Les hypothèses de l'énoncé restreignent la comparaison     | [ADR 0012](../../adr/0012-hypotheses-de-l-enonce-restreignent-la-comparaison.md) |
| Un moteur commun de factorisation (amende 0007)            | [ADR 0024](../../adr/0024-moteur-commun-de-factorisation.md)                     |
| La forme affichée se choisit par le but                    | [ADR 0032](../../adr/0032-la-forme-affichee-se-choisit-par-le-but.md)            |

Décisions de module, toujours en vigueur (ex-`decisions.md` de juin, revérifiées) :

- **AST maison en TypeScript**, union discriminée, nœuds binaires aplatis à la demande,
  plutôt que mathjs (mutable, sans forme normale) ou un portage de Poincaré (C++).
- **Forme normale séparée** (`NormalForm` : polynômes de termes à coefficients
  algébriques) pour le calcul exact et l'égalité par hachage.
- **Pas de nœud `Undefined`** : `simplify(1/0)` rend `1/0`, `normalize(1/0)` lève
  `normalize: division by zero` ; `0^0` se simplifie en `1`. Le domaine relève de
  `domain/`.
- **Immuabilité par convention** (`readonly`, pas de `Object.freeze`, pour le coût).
- **Négatifs = `opposite(positif)`**, garde dans `number()` (invariant 1).

_Vérifié le 2026-12-08._

## Documents liés

- [tidy-spec.md](tidy-spec.md) — contrat de `tidy` (§A), `simplify` avec `tidy` (§B),
  attendus case par case de `cleanest` (§C).
- [panel-simplifications.md](panel-simplifications.md) — ce que rendent `simplify` et les
  quatre intentions, pinné par un test.
- [convention-equivalence.md](convention-equivalence.md) — ce que `areEquivalent` veut dire.
- [pattern-matching.md](pattern-matching.md) — le module `pattern`.
- [reciproque.md](reciproque.md) — la réciproque calculée (`reciprocal/`).
- [structure-expression.md](structure-expression.md) — la structure d'une expression vue par
  l'élève (`structure/`).
- [notation-unites.md](../../pratiques/notation-unites.md) — écrire une grandeur.
- [grandeurs.md](../grandeurs.md) — lire, calculer, écrire une grandeur : le contrat unique.

_Vérifié le 2026-12-08._

## Glossaire technique

- **AST / `MathNode`** — l'arbre d'une expression ; union de 31 variantes (`types.ts`).
- **constructeur (factory)** — fonction de `factory.ts` qui fabrique un nœud ; seule voie
  sûre (gardes).
- **`delimiter`** — nœud de parenthèses ; frontière d'aplatissement et de motif.
- **aplatir** — passer d'un arbre binaire à une liste de termes signés (`FlatSum`,
  `SignedTerm`) ou de facteurs (`FlatProduct`, `StyledFactor`).
- **`tidy` / mise au propre** — réécriture sans développer ni factoriser.
- **`NormalForm` / forme normale** — représentation canonique développée de `normalize`.
- **décideur** — `areEquivalent`, qui dit si une réponse a la bonne valeur.
- **contrainte de forme** — exigence d'écriture vérifiée par `checkForm` (`strict`/`warn`/`off`).
- **motif (`Pattern`)** — description d'une forme ; **joker** — partie du motif qui capture
  (`P._`) ; **règle** — motif + remplacement.
- **intention** — `reduced`, `expanded`, `factored`, `cleanest` (`RewriteToward`).
- **palier** — étape du solveur pédagogique d'inéquations, par type : 1 (`solveInequality`, le
  solveur), 2a (premier degré), 2b (second degré), 3 (rationnelle).
- **`SchoolLevel`** — `'primaire' | 'college' | 'lycee' | 'superieur'`.
- **enregistreur (recorder)** — collecte les pas d'un calcul pour les rendre en étapes.
- **coût** — mesure de la complexité d'une écriture (`computeCost`), juge de `simplify`.

_Vérifié le 2026-12-08._
