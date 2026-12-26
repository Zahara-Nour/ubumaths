---
rubrique: outils
couvre:
  - 'src/lib/mathAST/pattern/**'
  - src/lib/mathAST/parser/custom/pattern-parser.ts
verifie: 2026-12-08
---

## En clair

Un **outil interne** du moteur, sans écran : il permet d'écrire une forme d'expression (« un
nombre fois x, plus un nombre ») et de la chercher dans une expression. Il sert à écrire les règles
de calcul (`x + 0` → `x`) et à vérifier qu'une réponse a la forme demandée. La page est le mode
d'emploi pour qui écrit du code dans le moteur. Vue d'ensemble : [mathAST](README.md).

# Reconnaître la forme d'une expression

> Source : `src/lib/mathAST/pattern/` (tests : `pattern/__tests__/`, `pattern/rule-sets/__tests__/`).
> Parseurs de chaînes : `src/lib/mathAST/parser/custom/pattern-parser.ts`, `constraint-parser.ts`,
> `rule-parser.ts`. Vue d'ensemble du moteur : [README.md](README.md).
> Fusion de `pattern/README.md` (janvier) et de l'ancien `pattern-matching.md` (juin).
> Revérifiée en entier le 2026-12-08 (`verifie:`).

## À quoi ça sert

Décrire **une forme** d'expression et la chercher dans un `MathNode` : vérifier une forme
(« la réponse est-elle `ax + b` ? »), extraire des sous-expressions (le coefficient de
`sin`), écrire des **règles de réécriture** (`x + 0 → x`). C'est le vocabulaire de
`pedagogical-simplify` (cf. [README §Pipeline](README.md#le-pipeline)) ; `simplify()`, qui en lisait
aussi une partie, est retiré depuis le 2026-12-13 (chantier fusion-moteurs).

**Règle de la maison** : quand on cherche une forme dans un arbre, on écrit un motif
(`P.sum`, `tryMatch`), on ne réécrit pas un parcours à la main. Une session a déjà réécrit
180 lignes de `flattenSumShallow` manuel là où `P.sum()` + `tryMatch()` suffisaient (non vérifié le 2026-12-08).

Un **motif** (`Pattern`, `pattern/types.ts`) n'est pas un `MathNode` : il décrit ce qu'on
cherche (jokers, contraintes). Les deux types sont séparés pour qu'on ne puisse pas passer
l'un pour l'autre.

_Vérifié le 2026-12-08._

## Fichiers

| Fichier          | Rôle                                                                |
| ---------------- | ------------------------------------------------------------------- |
| `types.ts`       | motifs, contraintes, liaisons (`MatchBindings`), `Rule`, `RuleStep` |
| `builder.ts`     | l'espace de noms `P` (et les mêmes fonctions exportées une à une)   |
| `match.ts`       | `match`, `tryMatch`, `matches` ; ré-exporte `nodesEqual`            |
| `constraints.ts` | `checkConstraint`, `containsVariable`, `isFreeOfVariables`          |
| `rule.ts`        | `createRule`, `instantiate`, `applyRule*`                           |
| `verify.ts`      | `verifyForm`, `matchesForm`, `extractBindings` (entrée : chaînes)   |
| `rule-sets/`     | jeux de règles prêts à l'emploi (voir plus bas)                     |
| `index.ts`       | point d'entrée `#lib/mathAST/pattern/index.ts`                      |

```
motif + MathNode ──match()──► { success, bindings }
Rule { pattern, replacement } ──instantiate(bindings)──► nouveau MathNode
```

_Vérifié le 2026-12-08._

## Construire un motif : `P`

`import { P } from '#lib/mathAST/pattern/index.ts'`. Chaque constructeur existe aussi en export
individuel (`wildcard`, `seqWildcard`, `optSeqWildcard`, `num`, `varPat`, `lit`, `add`…).

### Jokers et littéraux

| Constructeur                                | Capture                                                                                  |
| ------------------------------------------- | ---------------------------------------------------------------------------------------- |
| `P._('x')` (export `wildcard`)              | n'importe quel sous-arbre, lié au nom `x`                                                |
| `P._('n', contrainte)`                      | idem, si la contrainte est vraie                                                         |
| `P.__('rest')` (export `seqWildcard`)       | séquence de 1 terme/facteur ou plus (dans une somme/produit)                             |
| `P.___('extras')` (export `optSeqWildcard`) | séquence de 0 ou plus                                                                    |
| `P.num(3)`                                  | le nombre exact ; **`P.num(-1)` vise `opposite(number('1'))`** (passe par `numericNode`) |
| `P.var('x')`                                | la variable `x` exactement                                                               |
| `P.lit(node)`                               | ce nœud exactement (égalité structurelle)                                                |

Un même nom employé deux fois impose **la même valeur** : `P.mul(P._('x'), P._('x'))`
accepte `a·a`, refuse `a·b`.

### Motifs de structure

| Constructeur                 | Filtre                                             | Ordre des opérandes     |
| ---------------------------- | -------------------------------------------------- | ----------------------- |
| `P.add(g, d)`                | `addition` binaire                                 | essaie les deux ordres  |
| `P.mul(g, d)`                | `multiplication` binaire                           | essaie les deux ordres  |
| `P.sub(g, d)`                | `subtraction`, et `a + (−b)`, `−b + a` lus `a − b` | fixe                    |
| `P.div(n, d)`                | `division`                                         | fixe                    |
| `P.pow(base, exp)`           | `superscript`                                      | fixe                    |
| `P.neg(x)` / `P.pos(x)`      | `opposite` / `positive`                            | —                       |
| `P.paren(x)`                 | `delimiter` (contenu filtré)                       | —                       |
| `P.subscript(base, ind)`     | `subscript`                                        | fixe                    |
| `P.rel(type, g, d)`          | `relation`                                         | fixe                    |
| `P.func(nom, args, opts?)`   | `function` (`sin`, `sin²`…)                        | arguments dans l'ordre  |
| `P.sum(...)` / `P.prod(...)` | somme / produit **aplatis**                        | toutes les affectations |

- `P.add`/`P.mul` filtrent **un nœud binaire** : sur `a+b+c` (arbre `(a+b)+c`),
  `P.add(P._('x'), P._('y'))` lie `x = a+b`, `y = c`. Pour raisonner terme à terme,
  utiliser `P.sum`/`P.prod`. Exception : si un opérande de `P.add` ou `P.sub` est une séquence
  (`a + __rest`), le motif est traité comme `P.sum` ; de même `P.mul` comme `P.prod`.
- **Les parenthèses sont une frontière.** `P.sum` aplatit avec `flattenSumShallow`, qui
  s'arrête aux `delimiter` : sur `a+(b+c)`, les termes sont `a` et `(b+c)`. Et `P.add`
  ne filtre pas `(a+b)` (c'est un `delimiter`) : il faut `P.paren(P.add(…))`.
- `P.sum`/`P.prod` admettent **une seule** séquence. Liaison d'une séquence :
  `{ kind: 'sum-sequence', terms: SignedTerm[] }` dans une somme,
  `{ kind: 'product-sequence', factors }` dans un produit.

### Contraintes (second argument de `P._`)

| Famille        | Constructeurs                                                                                                                                                                                                                                      |
| -------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| nature         | `P.isNumber()`, `P.isVariable()`, `P.isType('addition', 'variable')`                                                                                                                                                                               |
| valeur         | `P.isPositive()`, `P.isNegative()`, `P.isNonzero()`, `P.isNonone()`, `P.isInteger()`, `P.isEven()`, `P.isOdd()`, `P.isMultipleOf(n)`                                                                                                               |
| comparaison    | `P.gt(n)`, `P.lt(n)`, `P.gte(n)`, `P.lte(n)`, `P.eq(n)`, `P.ne(n)`                                                                                                                                                                                 |
| type numérique | `P.isIntegerType()`, `P.isRationalType()`, `P.isAlgebraicType()`, `P.isRealType()`, `P.isTranscendentalType()`, `P.isComplexType()`, `P.isNumType(type, strict?)` — inférence `numtype/`, inclusive par défaut (un entier est rationnel)           |
| structure      | `P.isFreeOf('x', 'y')`                                                                                                                                                                                                                             |
| ensembles      | `P.inR()`, `P.inRplus()`, `P.inRplusStar()`, `P.inRstar()`, `P.inRminus()`, `P.inRminusStar()`, `P.inN()`, `P.inNstar()`, `P.inZ()`, `P.inZstar()`, `P.inPositiveReals()`, `P.inNonNegativeReals()`, `P.inUnitInterval()`, `P.inInterval(domaine)` |
| logique        | `P.and(…)`, `P.or(…)`, `P.not(c)`, `P.custom(fn, label?)`                                                                                                                                                                                          |

Un `TypeContext` optionnel (dernier argument de `match`/`tryMatch`/`applyRule*`) rend les
contraintes sensibles aux hypothèses (« x > 0 ») : c'est ainsi que tirent `abs-positive`,
`abs-negative` (cf. `assumptions.ts`, ADR 0012).

_Vérifié le 2026-12-08._

## Filtrer

| Fonction                              | Rend                                             |
| ------------------------------------- | ------------------------------------------------ |
| `match(motif, nœud, liaisons?, ctx?)` | `{ success, bindings }`                          |
| `tryMatch(motif, nœud, ctx?)`         | `MatchBindings` ou `undefined` — l'usage courant |
| `matches(motif, nœud, ctx?)`          | `boolean`                                        |
| `nodesEqual(a, b)`                    | égalité structurelle (`normal/hash.ts`)          |

⚠️ L'ordre est **motif d'abord, nœud ensuite** (l'ancien glossaire disait l'inverse).

```typescript
import { P, tryMatch } from '#lib/mathAST/pattern/index.ts';

const b = tryMatch(P.prod(P._('coeff', P.isFreeOf('x')), P.func('sin', [P._('arg')])), node);
if (b) {
	const coeff = b.get('coeff');
}
```

### Algorithme (`match.ts`)

1. **Aiguillage** sur `pattern.type` (joker, littéral, binaire, fonction, somme/produit…),
   avec contrôle d'exhaustivité `never`.
2. **Joker** : contrainte d'abord, puis cohérence avec une liaison déjà posée.
3. **Littéral** : égalité structurelle.
4. **Binaire commutatif** : ordre écrit, puis ordre inversé.
5. **Somme/produit** : aplatissement, puis choix de k termes parmi n pour les k jokers
   simples, dans tous les ordres ; le reste va à la séquence. Coût au pire
   C(n,k)·k!, sans mémoïsation ; les générateurs s'arrêtent au premier succès.

_Vérifié le 2026-12-08._

## Règles

```typescript
import { P, createRule } from '#lib/mathAST/pattern/index.ts';

createRule(P.add(P._('x'), P.num(0)), P._('x'), { name: 'add-zero-right' });
// remplacement calculé :
createRule(P.sub(P.num(0), P._('x')), (b) => opposite(b.get('x') as MathNode), {
	name: 'zero-sub'
});
// raccourci, avec condition :
P.rule(P.div(P._('x'), P._('x')), P.num(1), {
	name: 'div-self',
	condition: (b) => {
		const x = b.get('x');
		return x?.type !== 'number' || x.value !== '0';
	}
});
```

`RuleOptions` : `name`, `condition(bindings)`, `priority` (plus haut = essayé d'abord),
`group`. `instantiate(motif, liaisons)` reconstruit l'arbre (une séquence passe par
`unflattenSum`/`unflattenProduct`).

| Application                                               | Comportement                                                                      |
| --------------------------------------------------------- | --------------------------------------------------------------------------------- |
| `applyRule(règle, nœud, ctx?)`                            | racine seulement ; `MathNode \| null`                                             |
| `applyRuleDeep(règle, nœud, ctx?)`                        | une règle, parcours ascendant (`mapNode`)                                         |
| `applyRules(règles, nœud, maxIterations = 100, ctx?)`     | jusqu'au point fixe, règles triées par priorité ; sinon `RuleIterationLimitError` |
| `RuleIterationLimitError`                                 | erreur exportée : `maxIterations`, `lastRules`                                    |
| `applyRulesDeepOnce(règles, nœud, ctx?)`                  | une passe ascendante, première règle qui tire par nœud                            |
| `applyRulesDeepOnceTracked(…)`                            | idem, avec les étapes                                                             |
| `applyRulesDeepOnceLimited(règles, nœud, n, ctx?)`        | la même passe, arrêtée après n réécritures (l'image entre deux règles)            |
| `applyRulesDeepOnceWhere(règles, nœud, allow, ctx?)`      | la même passe, seules les réécritures dont `allow(nom)` veut (V89)                |
| `applyRulesWithSteps(règles, nœud, maxIterations?, ctx?)` | point fixe + `{ result, changed, steps: RuleStep[] }`                             |

`RuleStep = { ruleName, before, after }` : c'est la matière des étapes pédagogiques.

### Syntaxe chaîne : `parsePattern`, `P.parse`, `parseRule`

```typescript
parsePattern('x + 0'); // P.add(P._('x'), P.num(0))
parsePattern('n:number * $x'); // P.mul(P._('n', P.isNumber()), P.var('x'))
parsePattern('a + __rest'); // somme avec séquence
parsePattern('k:inN*'); // P._('k', …entier > 0)
parseRule('x / x -> 1 ; x:nonzero');
```

- Toute lettre est un joker ; `$x` = la variable `x` littérale ; `__r` séquence 1+, `___r`
  séquence 0+ (pas de `_x`).
- Opérateurs `+ - * / ^`, moins unaire, parenthèses, fonctions `sin(x)`, `sqrt(x)`…
- Contraintes après `:` — atomes `number`, `variable`, `integer`, `even`, `odd`,
  `positive`, `negative`, `nonzero`, `nonone` ; types `integerType`, `rationalType`,
  `algebraicType`, `realType`, `transcendentalType`, `complexType` ; ensembles `inR`,
  `inR+`, `inR+*`, `inR*`, `inR-`, `inR-*`, `inN`, `inN*`, `inZ`, `inZ*` ; fonctions
  `type(addition|variable)`, `freeOf(x,y)`, `gt(0)` `lt` `gte` `lte` `eq` `ne`,
  `multipleOf(10)` ; intervalle à la française `in]0,+inf[`, `in[0,10[`.
- Logique, du plus au moins prioritaire : `!`, `&`, `|` — `n:integer & positive`.
- `parseRule` : `motif -> remplacement [; x:contrainte, …]`.

_Vérifié le 2026-12-08._

## Vérification de forme (`verify.ts`)

Entrée LaTeX, motif en chaîne :

```typescript
verifyForm('2x+3', 'a * $x + b'); // { matches: true, bindings: { a: '2', b: '3' }, rawBindings: Map }
matchesForm(réponse, motif); // boolean
extractBindings(réponse, motif); // Record<string, string> | null
```

_Vérifié le 2026-12-08._

## Jeux de règles (`rule-sets/`)

Exportés par `#lib/mathAST/pattern/index.ts` : `arithmeticRules`, `powerRules`, `absRules`,
`allPatternRules`, `simplifyRules`. Les autres s'importent de `pattern/rule-sets`.
`simplifyRules` (= `absSimplifyRules`) sert à l'usage direct (`applyRules`, avec un
`TypeContext` pour les règles sous hypothèses : `pattern/__tests__/abs-sign.test.ts`) ; le moteur
pédagogique ne le lit **pas**, il prend `absSimplifyRules` dans `intent-rules.ts`.

| Jeu                                              | Fichier                    | Règles (noms réels)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| ------------------------------------------------ | -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `arithmeticRules`                                | `arithmetic.ts`            | `add-zero-left/right`, `sub-zero`, `zero-sub`, `sub-self`, `mul-one-*`, `mul-zero-*`, `div-one`, `zero-div`, `div-self`, `double-neg`, `positive-identity`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| `powerRules`                                     | `powers.ts`                | `pow-one`, `pow-zero`, `one-pow`, `zero-pow`, `neg-one-pow-even/odd`, `neg-base-pow-even/odd`, `sqrt-square`, `square-sqrt` (`even-power-sqrt`, `(√a)⁴ = a²`, V79, est exportée à part, hors de `powerRules` : `.simplifier` seul la joue, `finish.ts`), `half-power-of-square` (`(a²)^{1/2}` → \|a\|, base de signe inconnu ; `(x⁴)^{1/4}`, `(x²)^{3/2}` restent), `pow-of-pow` (sauf m pair et n non entier sur une base de signe inconnu : `(x²)^{1/2}` vaut \|x\|, `evenPowerLosesSign`), `same-base-mul`, `same-base-mul-bare` et `same-base-div` (base `e` ou rationnel positive : `eˣ·e → e^{x+1}`, `e^{2x}/eˣ → eˣ`, Q48), `same-base-mul-spread` et `same-base-div-spread` (les mêmes entre facteurs non voisins : `x·eˣ·e`, `3e^{2x}/eˣ`), `pow-of-quotient`, `pow-neg-one` |
| `absRules`, `absSimplifyRules`, `absReduceRules` | `abs.ts`                   | `abs-negation`, `abs-idempotent`, `abs-product`, `abs-quotient`, `abs-even-pow`, `abs-pow-even`, `abs-positive`, `abs-negative`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `logExpRules`, `expFunctionRules`                | `log-exp.ts`               | `ln-exp`, `exp-ln`, `exp-n-ln` (`e^{n ln x} = xⁿ`, n entier lu dans un produit : `2·(2ln x)`, `−ln x`), `exp-ln` et `exp-n-ln` refusés pour un nombre ≤ 0 sous le ln, `ln-one`, `ln-e`, `ln-pow`, `ln-product`, `ln-quotient` ; `ln-exp-inverse`, `exp-ln-inverse`, `exp-n-ln-inverse` (`exp(n ln x) = xⁿ`, mêmes refus que `exp-n-ln`), `exp-product` (la fonction écrite `exp(…)`)                                                                                                                                                                                                                                                                                                                                                                                                  |
| `sqrtRules`                                      | `sqrt.ts`                  | `sqrt-zero`, `sqrt-one`, `sqrt`, `sqrt-product`, `sqrt-quotient`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| `trigRules`, `trigRemarkableStepRules`           | `trig.ts`                  | `sin-remarkable`, `cos-remarkable`, `tan-remarkable` ; en deux temps, pour les étapes : `*-decimal-angle` (`cos(0,5π)` → `cos(π/2)`, seulement vers une valeur de la table, L69), `*-remarkable-period` puis `*-remarkable-value` (`TRIG_VALUE_RULE_NAMES`), degrés lus (`cos(60°)`)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `functionParityRules`                            | `function-parity.ts`       | `<fonction>-even` / `<fonction>-odd` (`f(-x)`)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| `commonFactorRules`, `commonContentFactorRules`  | `common-factor.ts`         | `common-factor-products`, `common-factor-bare-term` ; contenu (numérique, monôme, non polynomial comme `eˣ` ou `(x+1)`, sommes maximales seulement ; exposants lus jusqu'à 1000, coefficient de 100 chiffres au plus) : `common-factor-content-add`, `common-factor-content-sub`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| `algebraicFactoringRules`                        | `algebraic-identities.ts`  | `diff-squares-*`, `perfect-square-trinomial`, `sum-cubes-*`, `diff-cubes-*`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| identités trigonométriques                       | `trig-identities.ts`       | `trigPythagoreanRules`, `trigDoubleAngleRules`, `trigDoubleAngleExpansionRules`, `trigAdditionRules`, `trigLinearizationRules`, `trigPowerReductionRules`, `trigHigherPowerRules`, `trigNegativeAngleRules`, `trigPeriodicRules`, `trigCofunctionRules`, `trigSupplementaryRules`, `trigHalfAngleRules`, `trigQuotientRules`, `trigShiftPiOver2Rules`, `trigSimplifyRules`, `cotTimesSinRule` (L64)                                                                                                                                                                                                                                                                                                                                                                                   |
| identités hyperboliques                          | `hyperbolic-identities.ts` | mêmes familles préfixées `hyp…`, `hypSimplifyRules`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |

`allPatternRules` = arithmétique + puissances + abs + log/exp + racines + trig + parité.

Les formules somme → produit (`sin a + sin b`, `cosh a − cosh b`…, `trigFactorizationRules`,
`hypFactorizationRules`) et les agrégats `allTrigRules` / `allHyperbolicRules` ont été supprimés
avec `transform/`, leur seul lecteur (ADR 0024, lot 3b). Seuls `trigSimplifyRules` et
`hypSimplifyRules` (et, par eux, les familles pythagoriciennes et quotients), et depuis le
2026-10-23 `trigNegativeAngleRules` et `trigPeriodicRules` (`reduced` et `cleanest`), et depuis le
2026-10-27 `trigRemarkableStepRules` (les trois dans `TRIG_REDUCTION_RULES`, `intent-rules.ts`), et depuis
le 2026-12-01 `cotTimesSinRule` (`cot(a)·sin(a) → cos(a)`, `reduced` et `cleanest` seulement, L64), ont un
appelant ; les autres familles trigonométriques et hyperboliques n'en ont plus aucun hors de
leur fichier (seul un test lit `trigPythagoreanRules`).

**Qui utilise quoi** (`simplify()`, qui chargeait `absSimplifyRules`, `trigSimplifyRules` et
`hypSimplifyRules`, est retiré depuis le 2026-12-13, chantier fusion-moteurs ; ADR 0007) :

- `pedagogical-simplify` (`intent-rules.ts`, `selectRulesForIntent`) : un mélange par
  intention — `factored` = `commonFactorRules` + `factoriserIdentityRules` (les règles de
  `algebraicFactoringRules`, les quatre numériques relues par coefficients et rangées dans
  l'ordre du noyau : `pedagogical-simplify/pedagogical-rules/polynomial-identities.ts`, ADR 0024)
  - identités, puis `commonContentFactorRules` (appliquées par le pipeline aux sommes
    maximales), puis les stratégies de `factor-strategies.ts` ;
    `expanded` = aucune règle : `expand` (`expand.ts`) répond avant toute boucle ;
    `reduced` = `cleanest` = identités (dont `expFunctionRules`) + parité et période trig +
    `absReduceRules` + `powerRules` + `sqrtRules`, puis `tidy` raconté ; `cleanest` y ajoute les
    fractions de polynômes et le développement s'il est plus court
    (`pedagogical-simplify/reduce-steps.ts`), jamais de factorisation. Les identités (trig,
    log/exp, abs, hyperboliques) sont coupées selon le niveau scolaire.

_Vérifié le 2026-12-08._

## Pièges connus

- **Une règle ne voit que la représentation que le parseur produit.** `ln-exp`, `exp-ln`
  et `ln-e` filtrent la puissance `P.lit(euler())^u` : depuis le 2026-10-10, la lettre `e`
  est lue `euler`, et `applyRules(logExpRules, parseLatex('\ln(e^{x})'))` rend `x`. Mais
  `\exp(x)` est un nœud **fonction** `exp`, que ces motifs ne voient pas :
  `\ln(\exp(x))` reste tel quel (mesuré le 2026-12-08 ; le solveur transcendant (`solve/solvers/transcendental.ts`) filtre les
  deux formes pour cette raison). `expFunctionRules` (2026-10-23) couvre cette écriture pour le
  moteur pédagogique. Même famille d'angle mort : `-3y` se lit `opposite(3)·y` (cf. [README §Invariants](README.md#invariants-structurels-non-évidents)),
  l'indice d'une racine est dans `function.base` — `P.func('sqrt', …)` filtre aussi `∛`,
  d'où `sqrt-square`, `square-sqrt`, `sqrt-product` et `sqrt-quotient` qui n'acceptent qu'une racine
  carrée simple, `isPlainSqrt` (`∛(x²)` donnait `|x|` ; une racine élevée à une puissance est
  refusée aussi : `√x²·√y` devenait `√(xy)`, L70) —,
  `\sin^2 x` est une `function` avec `power`. **Tester une règle sur une entrée parsée, pas sur un arbre fabriqué.**
- Coût combinatoire de `P.sum`/`P.prod` sur de longues sommes (pas de mémoïsation).
- `applyRules` à 100 itérations sans point fixe lève `RuleIterationLimitError`
  (`maxIterations`, `lastRules` : les six dernières règles appliquées, citées dans le
  message — un cycle `a-vers-b → b-vers-a` se lit). Une dernière passe vérifie d'abord
  qu'aucune règle ne change plus l'arbre : un point fixe atteint pile au budget ne lève
  pas. Mesuré sur la suite serveur (2026-10-10) : aucune entrée réelle n'atteint la
  limite (non vérifié le 2026-12-08). Seul appelant en production, la mise en facteur de `solve` rattrape l'erreur et
  passe aux autres stratégies. Les boucles jumelles (`runPatternLoop`,
  `applyRulesWithSteps`) s'arrêtent encore en silence.

_Vérifié le 2026-12-08._
