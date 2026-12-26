---
rubrique: outils
couvre:
  - 'src/lib/mathAST/tidy/**'
verifie: 2026-12-08
---

## En clair

Les règles de la **mise au propre** : ce que Chiphre fait à une expression qu'il affiche, sans en
changer la forme. Il regroupe (`2x + 3x − x` → `4x`), calcule les nombres (`0,5 + 0,25` →
`0,75`, un décimal reste décimal), enlève un `+0` ou un `1×` ; il ne **développe** ni ne
**factorise** jamais : `(x+1)²` reste `(x+1)²`. Une grandeur s'écrit dans l'unité tapée, ou dans
une unité scolaire adaptée (`12 000 m` → `12 km`). Cette mise au propre sert à **écrire**, jamais
à **juger** une réponse d'élève. Décisions de David du 2026-09-20 et du 2026-10-22 dans les détails techniques. Vue
d'ensemble : [mathAST](README.md).

# Mettre une expression au propre sans développer

`tidy(node, options?)` (`src/lib/mathAST/tidy/`) met une expression au propre :
AST en entrée, AST en sortie. `normalize` reste le seul juge de
l'**équivalence** ; `tidy` décide de l'**écriture**. Elle sert partout où l'on
affiche une expression calculée (§G.2) — mais **pas** à la validation des
réponses (§G.3).

> Né de la phase 0 du 2026-09-20 (relevé :
> [simplify-reecriture-releve.md](../../archive/wip/simplify-reecriture-releve.md)).
> Réécrit d'après le code le 2026-10-20 : tout ce qui suit est codé, les
> exemples sont mesurés. Les lettres de section (§A–§F) sont citées dans le
> code : ne pas les renuméroter.
> Revérifiée en entier le 2026-12-08 (`verifie:`).

## 0. Les décisions fondatrices (David, 2026-09-20)

1. **Deux formes canoniques.** `normalize` garde son rôle : elle développe et
   **décide l'équivalence**. Une nouvelle fonction, **`tidy`**, met une
   expression au propre **sans jamais développer** ; c'est elle qu'utilisait
   `simplify` (retiré le 2026-12-13, chantier fusion-moteurs) et qu'utilise le moteur
   pédagogique. Le principe vient de la forme canonique du Compute Engine (mesurée
   dans le relevé), pas son code : leurs `Terms` ratent `x+x` et `x²+x²` (non vérifié le
   2026-12-08 : mesure du relevé, hors du dépôt).
2. **Les grandeurs sont équivalentes à conversion près** : `12000 m ≡ 12 km`,
   `20 °C ≡ 293,15 K`. C'est `normalize` qui convertit en unités de base.
3. **`simplify` écrit une grandeur numérique dans l'unité adaptée à son ordre
   de grandeur**, en décimal, comme le mode `best` de l'ancien `evaluateWithUnits`
   (`12000 m → 12 km`, `3600 s → 1 h`) — révisé : unités scolaires (§D.3), puis, par
   défaut depuis le 2026-11-02, une unité tapée (`unitChoice: 'written'`, §G.1).
4. **Ce qui entre dans `tidy` : quatre tests** (David, 2026-10-22, chantier simplify-carte, S1-S4 ;
   [ADR 0032](../../adr/0032-la-forme-affichee-se-choisit-par-le-but.md)). Une réécriture n'entre
   dans `tidy` que si elle passe les quatre :
   1. **elle enlève sans transformer** — ni développement, ni factorisation, ni changement de
      registre (un décimal reste décimal, §A.3 ; unités et notation scientifique gardées) ;
   2. **elle est préférée quel que soit le but** — aucun contexte ne voudrait l'autre forme
      (`1 − sin²x → cos²x` échoue : dépend du but) ;
   3. **elle garde le domaine** — sinon seulement sous hypothèse déclarée (`typeCtx`, `domain`,
      ADR 0012) : `x/x` reste (§A) ;
   4. **elle ne cache aucune leçon** — `tidy` est appliqué en silence à chaque étape affichée :
      les identités qu'on enseigne (`ln(eˣ) → x`, `sin²+cos² = 1`, `√(x²) = |x|`, valeurs
      remarquables) vont dans `réduire`, avec une étape nommée.

   Reste à `tidy` : l'arithmétique et la structure — parenthèses et signes inutiles, neutres,
   absorbants, termes semblables, calculs numériques, fractions numériques, ordre (§A). Les
   gardes que les appelants recopiaient autour de `tidy` (« le réécrirait en fraction »,
   « simplifierait `x/x` »…) étaient exactement ses écarts à cette définition : elles ont disparu.

_Vérifié le 2026-12-08._

---

## A. `tidy(node): MathNode` — le contrat

AST en entrée, AST en sortie, pas de représentation intermédiaire (comme la
forme canonique du Compute Engine, qui est une expression).

**Invariants** :

- **Valeur conservée** : `areEquivalent(tidy(x), x)` est vrai pour toute
  expression sans unité.
- **Idempotent** : `tidy(tidy(x))` est structurellement égal à `tidy(x)`.
- **Jamais de développement, jamais de factorisation** : `(x+1)²` reste
  `(x+1)²`, `x(x+1)` reste `x(x+1)`, `x²+x` reste `x²+x`. Une parenthèse que
  la priorité impose compte comme écrite, même sans nœud de parenthèse (arbre
  construit par le moteur : règle du quotient, substitution) : `a − (b + c)`
  et `−(b + c)` gardent leur signe devant la parenthèse, `x(2x+1) − (x²+x+1)`
  reste, et un facteur somme d'un produit porte sa parenthèse (`2·(n+1)` substitué dans `u_{n+1}`)
  (Q40, lot 5f-1 ; `withImpliedParentheses`, `tidy/index.ts`, exportée : le moteur pédagogique l'applique aussi
  après sa phase A, et `simplifiedKeepingDomain` à l'entrée de `.simplifier`, 2026-12-13).
- **Jamais de changement de domaine** (S3, David, 2026-10-23) : une base ne
  se simplifie entre numérateur et dénominateur que si elle **reste au
  dénominateur** (`x/x² → 1/x`, `(x+1)²/(x+1)³ → 1/(x+1)`) ou **ne peut pas
  s'annuler** (`eˣ/eˣ`, `2ˣ/2ˣ`, `(x²+1)/(x²+1) → 1` ; `tidy/sign.ts`, où le signe d'un nœud se lit
  en un seul passage, `provenSign` : « positif » et « positif ou nul » se relisaient l'un l'autre à
  chaque étage d'une somme, et `(n+1)^100` développé ne rendait pas la main, écart V163,
  2026-12-01). Les bornes de
  sin et cos (entre −1 et 1, `exactBounds` de `tidy/bounds.ts`, en rationnels exacts — pas
  `limits/bounded.ts`, qui borne en flottants) le prouvent aussi :
  `(sin(x)+2)/(sin(x)+2) → 1`, `ln(2−cos(x)) − ln(2−cos(x)) → 0`, `√(1+cos(x))` défini partout —
  donc aucune condition dite pour elles (`.dériver ln(sin(x)+2)` ne dit pas « pour sin(x) + 2 > 0 » ;
  David, 2026-11-29). Une borne touchée (`sin(x) + 1`) ou un paramètre hors du sinus (`a·sin(x) + 2`)
  ne prouve rien : la condition reste. Sinon
  elle reste des deux côtés de la barre, seuls les nombres se simplifient :
  `x/x`, `x²/x`, `√x/√x` inchangés, `(2x)/(4x) → x/(2x)`,
  `(−x−1)/(x+1) → −(x+1)/(x+1)`. Exception gardée : `x⁰ → 1` (convention des
  polynômes). Une base passée sous deux barres compte comme au dénominateur
  (`1/(1/x)`, `2/(1/x)`, `1/x⁻¹` : les deux inversions se compensent) : le
  terme reste une fraction à barres empilées, son numérateur et chaque
  dénominateur mis au propre (`2·3/(1/x) → 6/(1/x)`, `1/x⁻¹ → 1/(1/x)` ;
  `keepsUnderBar`, `collect.ts` ; tidy-conditions § 4.3, Q4, David 2026-10-26 :
  pas `x²/x`). Deux termes gardés de même dénominateur et de numérateur entier
  se regroupent, la barre reste (`1/(1/x) + 1/(1/x) → 2/(1/x)`, `mergeKeptFractions`, L67,
  David 2026-12-26 ; une annulation reste écrite) ; `tidyWithConditions` rend `x`, pour x ≠ 0 (`2x` pour la somme). De même, des termes semblables de somme nulle ne disparaissent
  que s'ils sont définis partout (David, 2026-10-24 ; `definedEverywhere`,
  `tidy/sign.ts`) : `x − x`, `eˣ − eˣ`, `ln(x²+1) − ln(x²+1)` → `0`, mais
  `ln(x) − ln(x)`, `1/x − 1/x`, `√x − √x`, `tan(x) − tan(x)` restent écrits ;
  une racine d'indice impair positif est définie partout (`∛x − ∛x → 0`, Q41 ;
  `x^{1/3}`, puissance réelle, reste restreint à x ≥ 0). En ordre
  rangé, les termes ainsi gardés restent côte à côte, à la place du premier :
  `3 − ln x + x + ln x → ln(x) − ln(x) + x + 3`. Un terme seul de coefficient nul n'est pas une annulation (`0/x`, `0·ln(x)`
  → `0`). Les options `typeCtx` et `domain` (§G.1) lèvent la restriction.
- **Ne lève jamais d'exception** : ce qu'il ne sait pas traiter ressort tel
  quel, enfants mis au propre. Seul un débordement de pile est rattrapé
  (l'entrée est rendue) ; toute autre exception est un bug et remonte.

**Comment** : `tidy` relit l'expression comme une **somme de termes**, chaque
terme étant un **coefficient rationnel exact** multiplié par des **facteurs**
(base opaque + exposant rationnel) ; il accumule, regroupe, range, puis
reconstruit l'AST (`build.ts`, qui décide aussi des parenthèses).

| fichier            | rôle                                                                                                           |
| ------------------ | -------------------------------------------------------------------------------------------------------------- |
| `index.ts`         | point d'entrée, `withImpliedParentheses` et `stripUnnecessaryBrackets` en pré-traitement, `tidyWithConditions` |
| `collect.ts`       | décomposition en termes, regroupements, unités, narration                                                      |
| `order.ts`         | l'ordre canonique des termes et des facteurs (étape 8)                                                         |
| `build.ts`         | reconstruction de l'AST (signes, barres de fraction, parenthèses)                                              |
| `affine.ts`        | l'arithmétique des températures (§D.2)                                                                         |
| `terms.ts`         | `tidyTerms` : chaque terme au propre, ordre des termes gardé (§G.1)                                            |
| `step-recorder.ts` | les étapes racontées à l'élève, `TidyOptions` (§G.1)                                                           |
| `sign.ts`          | signe prouvé, « défini partout », conditions de définition (S3)                                                |
| `bounds.ts`        | bornes exactes de sin et cos (S3)                                                                              |
| `conditions.ts`    | conditions de `tidyWithConditions`, `domainLoss`, `domainChanges` (§G.1)                                       |
| `decimal.ts`       | écriture décimale finie d'un rationnel (§A.3)                                                                  |
| `duration.ts`      | durées en h-min-s (§G.1)                                                                                       |
| `types.ts`         | `TidyTerm`, `TidyFactor`, `TidyCondition`                                                                      |

**Ce qu'il fait** :

| étape                                  | comportement                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | code                                                                                                         |
| -------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| 1. aplatir                             | `(a+b)+c` → somme à trois termes ; `(a·b)·c` → produit à trois facteurs                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | `flattenSumShallow`, `flattenProductShallow`                                                                 |
| 2. parenthèses                         | celles que la priorité rend inutiles disparaissent ; celles d'une somme dans un produit ou sous une puissance restent                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | `stripUnnecessaryBrackets`, `withImpliedParentheses`                                                         |
| 3. neutres et signes                   | `x+0 → x`, `x·1 → x`, `x·0 → 0`, `x/1 → x`, `0/x → 0`, `−(−x) → x`, `+x → x`, `x+(−3) → x−3`, `x/(−y) → −x/y`, `(−x)/(−y) → x/y`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | `collect.ts`                                                                                                 |
| 4. arithmétique exacte entre littéraux | `2·3·x → 6x`, `2/6+1/4 → 7/12`, `2/4·6/8 → 3/8`, `3/6 → 1/2` — fractions irréductibles ; un décimal reste décimal (§A.3)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | `extractRational`, `normal/rational`                                                                         |
| 5. termes semblables                   | clé = `hashMathNode` du terme mis au propre, coefficient rationnel replié : `x+x → 2x`, `3x+2x−x → 4x`, `2x+3−x+1 → x+4`, **`2(x+1)²+3(x+1)² → 5(x+1)²`**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | `hashMathNode`, `extractRational`                                                                            |
| 6. facteurs semblables                 | même base → exposants additionnés : `x·x → x²`, `x·x·x → x³`, `x²·x³ → x⁵`, `x/x² → 1/x`, `(x+1)²·(x+1) → (x+1)³` — `x/x` et `x²/x` restent (domaine, §A) ; **exponentielles identiques regroupées** (Q29, David, 2026-10-24) : règle des exposants, `eˣ·eˣ → e^{2x}`, `(eˣ)²·eˣ → e^{3x}`, `2ˣ·2ˣ → 2^{2x}` ; une puissance tapée seule reste (`(eˣ)²`), deux exposants différents aussi (`eˣ·e^{−x}` : `réduire`, Q31)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | `hashMathNode`                                                                                               |
| 7. radicaux numériques                 | `√9 → 3`, `√8 → 2√2`, `√2·√8 → 4`, `√12+√3 → 3√3` (extraction puis étape 5)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | `extractPerfectPower` (`normal/radical`)                                                                     |
| 8. ordre canonique                     | termes : degré décroissant, puis alphabétique, constante en dernier (`x+4`, `8x²+17x+1`, `4hx+2h²`, `x²cos(x)+2x sin(x)`) ; **le degré ne compte que les inconnues** (Q14, décision de David, 2026-10-26) : `√2`, `π`, `e`, `ln 2`, `cos 1` sont de degré 0 comme un nombre (`x+√2`, `2x+ln 2`, `x²+2x+√5`, `x²+πx`, `x+1+√2` — le rationnel d'abord entre constantes), `i` garde son degré 1 (l'écriture des complexes ne change pas) ; **somme sans variable** (`e`, `i`, `π` sont des constantes ; décision de David, 2026-10-12) : le rationnel passe en tête, comme dans les manuels (`1+√5`, `3+2√2`, `1+ln 2`, `1+π`, `½+√3`, `-3(1+√2)`) — négatif, seulement si tous les autres termes le sont (`-1-√2`, mais `√2-1`) ; une fonction de l'énoncé est une inconnue (`f(2)+1`, `f'(1)+3` gardent leur ordre), une fonction usuelle en un nombre non (`1+2sin(1)`) ; **nombre complexe** (décision de David, 2026-10-12) : forme algébrique a + ib, la partie réelle (les termes sans `i`) en tête, même négative ou irrationnelle (`-2+3i`, `-1+i√3`, `-1-i`, `-√2+i`, `π+i`, `√2-1+i`) ; la partie réelle se range comme un réel, `i` doit y être un facteur d'exposant 1 (`e^{iπ/3}-1` garde son ordre) ; **avec des lettres aussi, les termes sans `i` d'abord** (V34, décision de David, 2026-12-25 : `x+iy`, `x+3+iy`, `x²+ix`, `z+i`, `-2+ix`), étape propre `tidy-without-i-first` ; **partie imaginaire sous une barre de fraction** (V35, décisions de David, 2026-11-03 et 2026-11-27) : la fraction d'abord, `i` derrière, dans une somme ou seul (`-½+(√3/2)i`, `1+(3/2)i`, `√3/2+(1/2)i`, `(√3/2)i`), sauf avec π (`e^{iπ/3}` garde `iπ/3`) ou une inconnue (`ix/2`) ; sans fraction rien ne change (`-1+i√3`, `2i√3`) ; sous un `−`, que `tidy` ne distribue pas, une partie réelle négative ne passe pas en tête, pour éviter le double signe (`-(i-2)`, `-3(i-2)`, mais `-(2+i)`) ; étape propre `tidy-number-first`, « On écrit le nombre en tête », pour les deux règles ; **facteurs** (Q13, décision de David, 2026-10-23) : nombre, constantes, **valeurs** — une fonction usuelle en un nombre (`√2`, `ln 2`, `sin 1`, `\|−3\|`), rangée comme un coefficient (Q30, décision de David, 2026-10-24 : `2√2 x`, `√2(x+1)`, `ln(2) x`, `1/(ln(2) x)`, `2 ln(2) x·2^{x²}` ; une fonction de l'énoncé reste une inconnue : `x f(2)`) —, lettres et leurs puissances (`x²`, `xⁿ`), parenthèses (sommes et leurs puissances), fonctions d'une inconnue (ordre alphabétique : `ln x`, `sin x`, `√x`, `\|x\|`), exponentielles, base sans inconnue (`eˣ`, `2ˣ`, `(1/2)ˣ`), le reste — `6x(x²+1)²`, `(x+1)eˣ`, `x(x+1)eˣ`, `(2x+1)cos x`, `ln(2)·2ˣ`, `2cos(x)e^{sin x}` ; **entre deux parenthèses, l'ordre écrit** (`(x-1)(x+2)`, `(1-√2)(1+√2)` restent ; les termes semblables se regroupent quand même, clé triée : `2(x-1)(x+1)+3(x+1)(x-1) → 5(x-1)(x+1)`) ; codé (`tidy/order.ts`) : les constantes forment la première catégorie de facteurs, dans l'ordre `e`, `i`, `π`, devant toute lettre latine (minuscule ou majuscule) et grecque (`\pi a`, `\pi A`, `\pi\alpha`, `e a`, `i x`, `i\beta`, `e^{i\pi}`) ; clés `\euler` (`toCustom` écrit `e`, 2026-10-10) et `\i` (`complex(0, 1)`, 2026-10-11) | `tidy/order.ts` (`sortTermsAndFactorsAST`, que `checkForm` utilise encore, range mal : `3x+2x−x → −x+2x+3x`) |
| 9. fonctions                           | arguments mis au propre ; `sin(x)²` et `sin²(x)` : une seule forme, le `superscript` (comme `normalize` depuis la PR #376)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |                                                                                                              |
| 10. grandeurs                          | voir §D                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | `schoolFamily`, `recognizeDerivedUnit`, `exactConversion`                                                    |

Compléments mesurés :

- l'étape 3 couvre aussi `x⁰ → 1`, `(−x)³ → −x³`, `−2² → −4` ;
- l'étape 4 évalue les puissances numériques jusqu'à l'exposant 256
  (`2¹⁰ → 1024`, `2⁻¹ → 1/2`), et `3/(1/2) → 6`, `x÷2 → x/2` ;
- l'étape 7 rationalise un dénominateur **numérique** : `1/√2 → √2/2` ;
- **puissance d'un rationnel positif d'exposant non entier** (Q47, lot 5f-5,
  David 2026-10-24) : un exposant de dénominateur 2 s'écrit avec une racine
  carrée, par l'étape 7 — `2^{0,5} → √2`, `4^{0,5} → 2`, `8^{1/2} → 2√2`,
  `2^{3/2} → 2√2`, `3^{5/2} → 9√3`, `2^{−1/2} → √2/2`, `2^{0,5}x → √2 x`,
  registre du radicande gardé (`0,25^{0,5} → 0,5`) ; un autre dénominateur
  seulement sur un entier dont la racine est exacte (`27^{2/3} → 9`,
  `16^{3/4} → 8`) — `2^{1/3}`, `(8/27)^{1/3}` et `x^{1/2}` restent écrits ;
  écart visible, voulu : `(1/8)^{1/3}` reste, `8^{−1/3} → 1/2` (base entière) ;
- **signe d'une somme dans un facteur** (2026-10-06, étendu le 2026-10-20) :
  si son terme de gauche est négatif, le signe sort, à tout degré, parité
  respectée — `3(−x−1) → −3(x+1)`, `(−x²−1)² → (x²+1)²`,
  `3(−x²+2x−1) → −3(x²−2x+1)`. Une somme seule garde son signe (`−x²+2x−1`) ;
- **ordre** (2026-10-06, révisé le 2026-10-20) : au degré 1, positifs devant,
  négatifs derrière (`1−x`, `3−2x`, `b−a`) ; une somme de **deux termes**,
  quel que soit le degré, aussi (`3x−x²`, `1−x²`, `sin x − x cos x`), sauf un
  complexe, partie réelle en tête (`−1 + 1/i`) ; au-delà, l'ordre décroissant
  reste (`−x²+x+1`) ; **dans chaque groupe de signe** (un seul groupe quand les
  signes ne se séparent pas), les termes simples d'abord, puis ceux qui
  contiennent une somme en facteur, le degré passant après cette règle (David,
  2026-10-20) : `2x+3(x+1)`, `x²+2x(x+1)`, `3+(x+1)/2`, `1+(1−2x)/3`,
  `x²+3+2(x+1)`, `x²+1+(x+1)²`, `(2x+1)/3−1`, `−x²+1+x(x+1)` ;
- une relation est mise au propre membre par membre :
  `x+1=2x−3+x → x+1=3x−3`.

Un **décimal reste décimal** (§A.3) : `0,5+0,25 → 0,75`, `x×0,5 → 0,5x`.

_Vérifié le 2026-12-08._

### A.1 Fraction de sommes (décisions de David, 2026-10-20)

Quand le numérateur ou le dénominateur est une somme, la fraction est rendue
**irréductible sur ses coefficients numériques**, et **la barre de fraction
reste unique** : `(2x+1)/3`, jamais `2x/3 + 1/3` (ce serait distribuer la
division). Code : `reduceFractionOfSums` dans `collect.ts`.

| entrée            | sortie      | pourquoi                                               |
| ----------------- | ----------- | ------------------------------------------------------ |
| `(6x+3)/9`        | `(2x+1)/3`  | facteur commun 3                                       |
| `(2x+4)/2`        | `x+2`       | le dénominateur tombe à 1                              |
| `2x/(4x+6)`       | `x/(2x+3)`  |                                                        |
| `6/(4x+6)`        | `3/(2x+3)`  |                                                        |
| `(x/2+1)/3`       | `(x+2)/6`   | les fractions internes sont chassées                   |
| `(x/2+1/3)/5`     | `(3x+2)/30` |                                                        |
| `1/(x/2+1)`       | `2/(x+2)`   |                                                        |
| `(0,5x+1)/3`      | `(x+2)/6`   |                                                        |
| `(6x−3)/(−9)`     | `(1−2x)/3`  | le signe d'un dénominateur négatif passe au numérateur |
| `(2x+1)/(−3)`     | `−(2x+1)/3` | numérateur tout positif : le − reste devant            |
| `(−6x²+3)/(−9)`   | `(2x²−1)/3` | deux termes : le − entre dans le numérateur            |
| `(x/2+1/2)/(1/2)` | `x+1`       | produit `2(x/2+1/2)` : le 2 commun se simplifie        |
| `4(x/2+1)`        | `2(x+2)`    |                                                        |
| `6(x/2+1/3)`      | `3x+2`      |                                                        |
| `(6x²−3x)/(3x)`   | `(2x²−x)/x` | le 3 se simplifie, **pas le `x`** (domaine)            |
| `(6x+3)/2`        | inchangé    | déjà irréductible : le 6 reste où il est écrit         |
| `3(x+1)/4`        | inchangé    | idem, pas de développement                             |
| `(x²−1)/(x+1)`    | inchangé    | ce serait factoriser et changer le domaine             |
| `2x/3 + 1/3`      | inchangé    | `tidy` ne réunit pas deux fractions en une             |

La réduction travaille sur le **terme déjà accumulé** (coefficient × facteurs),
pas sur la fraction telle qu'elle est écrite : `(6x+3)/9 → (2x+1)/3`,
`−(6x+3)/9 → −(2x+1)/3`, `(x(6x+3))/(9x) → x(2x+1)/(3x)` (le `x` reste, S3), et
`tidy` reste idempotent. Deux
garde-fous, issus de la revue de la PR :

- **pas d'annulation cachée** : si la somme réduite devient égale à un facteur
  de l'autre côté de la barre, elle y reste des deux côtés, comme une base
  écrite des deux côtés (S3, `keepDomain`) — simplifier par une somme
  changerait le domaine. Le résultat est celui de l'écriture déjà réduite
  (`signes-06`, David, 2026-11-02) : `(2x+2)/(4(x+1)) → (x+1)/(2(x+1))`
  (comme `2(x+1)/(4(x+1))`, et non `1/2`), `(4x+4)/(2(x+1)) → 2(x+1)/(x+1)`,
  `(2x+2)/(4(x+1)²) → 1/(2(x+1))`, même sans nombre commun :
  `(2x+2)/(x+1) → 2(x+1)/(x+1)`, `(3x+3)/(x+1)² → 3/(x+1)` ; seul l'autre côté
  écrit primitif est reconnu (`(2x+2)/(4x+4)` donne `(x+1)/(2x+2)`, non traité) ; `tidyWithConditions` rend `1/2, pour
x ≠ −1`. Code : `mergeKeepingDomain`, `meetsAcross` ;
- **pas de développement** : un nombre venu de l'autre côté de la barre reste
  en coefficient — `(x+1)/(1/2) → 2(x+1)`, `((x+1)/2)/(x+3) → (x+1)/(2(x+3))`.
  Un produit sans dénominateur ne se réduit que si un nombre commun se
  simplifie, et n'y gagne jamais de dénominateur : `3(x/2+1)`, `6(x/4+1)`,
  `2(x/2+1)²` inchangés.

Le signe d'une fraction (David, 2026-10-20) :

- **numérateur de deux termes de signes opposés** : le − est entre les deux,
  le positif devant, et le − de la fraction y entre, avec ou sans réduction,
  qu'il vienne du dénominateur ou de l'écriture — `(x²−1)/(−3)`,
  `−(x²−1)/3` → `(1−x²)/3` ; `(2x−1)/(−3)`, `−(2x−1)/3` → `(1−2x)/3`
  (`collectWithSigns` : les termes semblables se regroupent d'abord, chaque
  numérateur retournable pris dans une orientation canonique, si bien que
  `−(x−1)/3−(1−x)/3 → 0` ; le − entre ensuite) ;
- **sinon**, le terme de gauche du numérateur est positif — c'est la règle du
  facteur (§A, étape 4) : `(3x²−6x+3)/(−9)` et `(−3x²+6x−3)/9` →
  `−(x²−2x+1)/3`, `(−6x³+3x−3)/(−9) → (2x³−x+1)/3` ;
- jamais dans un produit sans dénominateur (`−2(x/2−1/2) → −(x−1)`, comme
  `−(x−1)`), ni dans un complexe (`(3i−2)/(−1) → −(3i−2)`), ni s'il ferait
  rencontrer un facteur de l'autre côté : `(6x−3)/(−9(1−2x)) →
−(2x−1)/(3(1−2x))`, la réduction numérique étant gardée.

Hors périmètre : une somme dont un terme contient lui-même une somme
(`(2(x+1)+4)/2`), une grandeur avec unité, un nœud opaque, une somme à
exposant non entier.

_Vérifié le 2026-12-08._

### A.2 Ce que `tidy` ne fait pas (mesuré)

| non fait                                 | exemple qui ressort tel quel                                             | à qui c'est                            |
| ---------------------------------------- | ------------------------------------------------------------------------ | -------------------------------------- |
| développer, distribuer un signe          | `(x+1)²`, `x(x+1)`, `(x+1)(x−1)`, `−(x+2)`                               | `cleanest` (si plus court), `expanded` |
| factoriser, simplifier par une variable  | `(x²−1)/(x+1)`                                                           | `pedagogical-simplify`                 |
| réunir des fractions à variables         | `1/x + 1/y`, `2x/3 + 1/3`                                                | —                                      |
| appliquer une identité                   | `sin²x+cos²x` (rangé : `cos²x+sin²x`), `ln(eˣ)`, `e^{ln 2}`, `eˣ·e^{2x}` | règles de motif, `normalize`           |
| évaluer une fonction, utiliser la parité | `sin(0)`, `cos(−x)`                                                      | `normalize`                            |
| radical à variable, radical non carré    | `√(x²)`, `∛8` ; `√x·√x → √x²` (pas `x`)                                  | —                                      |
| valeur absolue                           | `\|−3\|`, `\|x\|²`                                                       | —                                      |
| ce qui n'a pas de valeur                 | `0⁰`, `x/0`                                                              | —                                      |

Un arbre construit par le moteur, `x(2x+1) − (x²+x+1)` sans nœud de parenthèse,
garde lui aussi son `−(…)` : `withImpliedParentheses` (§A, Q40) a fermé l'écart
relevé au lot 4c.

_Vérifié le 2026-12-08._

### A.3 Le registre décimal (S1, David, 2026-10-22 ; Q3, Q8 le 2026-10-23 ; Q9 le 2026-11-02)

Un décimal reste décimal. Le coefficient d'un terme s'écrit en **fraction** si
un opérande est une fraction — **une barre de fraction en est une**, quel que
soit son dénominateur (Q3, Q9), un facteur resté au dénominateur aussi
(`0,5·x⁻¹`) — ou si le résultat n'a pas
d'écriture décimale finie. Un entier ne compte ni pour l'un ni pour l'autre.
Code : `Accumulator.decimal` / `.fraction` / `.bar` et `readsFraction` dans `collect.ts`,
`TidyTerm.decimal` (`types.ts`), rendu par `buildTermMagnitude` (`build.ts`).

| entrée       | sortie    | pourquoi                                          |
| ------------ | --------- | ------------------------------------------------- |
| `0,5+0,25`   | `0,75`    | registre gardé                                    |
| `x×0,5`      | `0,5x`    |                                                   |
| `1,5²`       | `2,25`    |                                                   |
| `√0,25`      | `0,5`     |                                                   |
| `0,4^{−1}`   | `2,5`     | une puissance négative n'est pas une barre        |
| `0,5(x+1)`   | inchangé  | pas de barre : ni `(x+1)/2`, ni `−` dans la somme |
| `0,5(2x+4)`  | `x+2`     | un nombre commun qui laisse un entier (§A.1)      |
| `0,3x+1/2`   | inchangé  | deux termes, chacun son registre                  |
| `1/3+0,5`    | `5/6`     | une fraction parmi les opérandes                  |
| `0,5×3^{−1}` | `1/6`     | pas d'écriture décimale finie                     |
| `0,5/2`      | `1/4`     | Q3 : la barre compte comme fraction               |
| `2,5x/5`     | `x/2`     |                                                   |
| `(0,5x+1)/3` | `(x+2)/6` | table A.1                                         |

**Dénominateur avec une lettre (Q9, rouverte en entier par David le
2026-11-02, chantier registre-reference)** : la barre compte comme fraction,
les décimaux se chassent, au coefficient comme dans une somme — `0,5/x →
1/(2x)`, `0,5·x⁻¹ → 1/(2x)`, `1,5/x → 3/(2x)`, `0,5/(x+1) → 1/(2(x+1))`,
`(x+0,5)/(x−1) → (2x+1)/(2(x−1))`, `x/(0,5x+1) → 2x/(x+2)`, `(0,5x+1)/(x+1)
→ (x+2)/(2(x+1))`, `0,5x/x → x/(2x)` (S3), quel que soit le dénominateur :
`0,5√2/x → √2/(2x)`, `0,5/eˣ → 1/(2eˣ)`, `0,5/ln x → 1/(2 ln x)`. Une somme
se range terme par terme : `0,5/x + 0,5 → 0,5 + 1/(2x)`. Sauf une grandeur, dont la
valeur reste décimale (§D : `0,5 m/x` gardé), et une division par zéro, qui
ressort telle quelle (`1,5/0`, jamais `3/(2·0)`). Avant (2026-10-23),
ces décimaux restaient ; les raisons sont tombées (S3 accepte
`(x+1)/(2(x+1))`, et une règle limitée à certains dénominateurs dépendrait de
l'écriture).

**Racine d'un décimal (Q8)** : un décimal **sous** la racine donne une fraction
si la racine est irrationnelle — `√0,5 → √2/2`, `√0,2 → √5/5`,
`√1,5 → √6/2` ; `√0,25 → 0,5` et `(√0,5)² → 0,5` restent décimaux. Un décimal
écrit **devant** la racine n'est pas touché : `0,5√2` inchangé.

Limite connue : un exposant décimal devient une fraction (`x^{0,5} → x^{1/2}`),
l'exposant d'un facteur ne porte pas de registre.

_Vérifié le 2026-12-08._

---

## B. `simplify` avec `tidy`

> Historique : `simplify()` est retiré le 2026-12-13 (chantier fusion-moteurs, PR 5).
> `cleanest` reprend « développer seulement si plus court », rédigé comme `.développer`
> ([README § Deux moteurs](README.md#deux-moteurs-de-simplification-et-leur-fusion-adr-0007)).
> La section reste : sa lettre est citée dans le code.

Une itération du moteur de réécriture devenait :

1. `tidy` (à la place de `normalizePass` en pré-traitement) ;
2. règles de motif, sur la forme `tidy` — les motifs `P.sub` et `f^n` la voient
   déjà (PR #376, #377) ;
3. **développer seulement si moins cher** : candidat = `tidy(normalizePass(x))`
   (`normalizeExtended` puis `denormalizeExtended`), retenu si son coût est
   **strictement** inférieur — à coût égal, seulement s'il n'a pas plus de termes
   (une identité passe, `2(x+1) → 2x+2` non). Jamais pour une expression qui porte
   une température, ni pour un candidat qui écrit une unité absente de la forme
   mise au propre. C'est la seule place où `normalize` intervient dans `simplify`
   (`makeTidyThenExpandIfCheaper`, `simplify/simplify.ts`) ;
4. `tidy` en post-traitement, point fixe.

Conséquences sur le panel : `(x+1)²` reste (21 > 9), `(x+1)²−x² → 2x+1`
(13 < 18), `(3x+2)²−x²+5x−3 → 8x²+17x+1`, `(x+1)(x−1) → x²−1` (10 < 18),
`x(x+1) → x²+x` (9 < 13), `2(x+h)²−2x² → 4hx+2h²` (33 < 34, toujours d'un
point — voir le panel, §C).

`normalizeExtended` (infini, zéro signé) : conservé dans l'étape 3 ; `tidy`
laisse ces nœuds tels quels.

_Vérifié le 2026-12-08._

---

## C. Le panel de `simplify` — colonne « attendu »

> Les cases ⚠️ étaient ouvertes en phase 0 ; le panel figé est
> `src/lib/mathAST/pedagogical-simplify/__tests__/auto-panel.test.ts` : depuis le retrait
> de `simplify()` (2026-12-13), il fige la même colonne sur sa cible, `cleanest` réglé comme
> `.simplifier` (`sameDenominator`), sans un attendu changé.

Chaque ligne : entrée · attendu · qui le fait. ⚠️ = case ouverte au §7 du
relevé en phase 0 ; la valeur écrite est celle que le panel a figée.

| entrée                  | attendu                        | qui                                                           |
| ----------------------- | ------------------------------ | ------------------------------------------------------------- |
| `2/6+1/4`               | `7/12`                         | tidy 4                                                        |
| `1/2+1/3`               | `5/6`                          | tidy 4                                                        |
| `3/6`                   | `1/2`                          | tidy 4                                                        |
| `2/4*6/8`               | `3/8`                          | tidy 4                                                        |
| `(2x)/(4y)`             | `x/(2y)`                       | tidy 4                                                        |
| `sqrt(8)`               | `2√2`                          | tidy 7                                                        |
| `sqrt(12)+sqrt(3)`      | `3√3`                          | tidy 7 + 5                                                    |
| `sqrt(2)*sqrt(8)`       | `4`                            | tidy 7                                                        |
| `sqrt(9)`               | `3`                            | tidy 7                                                        |
| `1/sqrt(2)`             | ⚠️ `√2/2` (§7.2)               | tidy 7 — rationaliser un dénominateur **numérique** seulement |
| `x+x`                   | `2x`                           | tidy 5                                                        |
| `x^2+x^2`               | `2x²`                          | tidy 5                                                        |
| `3x+2x-x`               | `4x`                           | tidy 5                                                        |
| `2x+3-x+1`              | `x+4`                          | tidy 5 + 8                                                    |
| `x*x`, `x*x*x`          | `x²`, `x³`                     | tidy 6                                                        |
| `(x+1)^2`               | `(x+1)²`                       | tidy (rien) ; développement refusé                            |
| `(x+1)^2-x^2`           | `2x+1`                         | développement, moins cher                                     |
| `(3x+2)^2-x^2+5x-3`     | `8x²+17x+1`                    | développement, moins cher                                     |
| `(3x+2)^2+5x-3+2x`      | `9x²+19x+1`                    | développement, moins cher                                     |
| `(x+1)*(x-1)`           | ⚠️ `x²−1` (§7.3)               | développement, moins cher                                     |
| `2*(x+h)^2-2*x^2`       | ⚠️ `4hx+2h²` (§7.7)            | développement, moins cher **d'un point**                      |
| `2*3*x`                 | `6x`                           | tidy 4                                                        |
| `3*(x+1)^2*2`           | `6(x+1)²`                      | tidy 4 + 8, `×` implicite                                     |
| `x*(x+1)`               | ⚠️ `x²+x` (§7.4)               | développement, moins cher                                     |
| `2*x*3*y`               | `6xy`                          | tidy 4 + 8                                                    |
| `2*3*x*(x^2+1)^2`       | `6x(x²+1)²`                    | tidy 4 + 8                                                    |
| `exp(x)+x*exp(x)`       | ni factorisé ni développé      | hors périmètre (rangé : `xeˣ+eˣ`)                             |
| `2*x*sin(x)+x^2*cos(x)` | ⚠️ `x²cos(x)+2x sin(x)` (§7.6) | tidy 8                                                        |
| `(x^2-1)/(x+1)`         | `x−1`                          | développement, moins cher                                     |
| `(x^2+2x+1)/(x+1)`      | `x+1`                          | développement, moins cher                                     |
| `x/x`                   | `1`                            | développement (`tidy` garde `x/x`, S3)                        |
| `sin(x)^2+cos(x)^2`     | `1`                            | règle (tire depuis PR #376)                                   |
| `1-sin(x)^2`            | `cos(x)²`                      | règle (tire depuis PR #377)                                   |
| `exp(x)*exp(2x)`        | `exp(3x)`                      | développement (normalize le fait)                             |
| `ln(exp(x))`            | `x`                            | développement (normalize le fait)                             |
| `sin(0)`                | `0`                            | développement (normalize le fait)                             |
| `-(-x)`                 | `x`                            | tidy 3                                                        |
| `x+(-3)`                | `x−3`                          | tidy 3                                                        |
| `(-x)/(-y)`             | `x/y`                          | tidy 3                                                        |
| `-(x+2)`                | ⚠️ `−(x+2)` (§7.5)             | tidy (rien) — distribuer coûterait plus                       |
| `x+0`, `x*1`, `x*0`     | `x`, `x`, `0`                  | tidy 3                                                        |
| `12[km]`                | `12 km`                        | tidy 10                                                       |

**Trois cas hors panel à ajouter au contrat**, parce qu'ils distinguent `tidy`
de `normalize` :

| entrée                  | attendu     | note                                     |
| ----------------------- | ----------- | ---------------------------------------- |
| `2(x+1)^2+3(x+1)^2`     | `5(x+1)²`   | regroupement **sans** développer         |
| `(x+1)^2*(x+1)`         | `(x+1)³`    | facteurs semblables sur une somme        |
| `x^2*cos(x)+cos(x)*x^2` | `2x²cos(x)` | clé structurelle indépendante de l'ordre |

_Vérifié le 2026-12-08._

---

## D. Les grandeurs

### D.1 Équivalence (`normalize`) — décision 2

`normalize` convertit toute grandeur en unités de base, avec des coefficients
**rationnels exacts**. Un facteur opaque par unité **de base** (`m`, `s`,
`g` — `1[kg]` ressort `1000[g]` —, `K`, …), le coefficient replié dans le nombre.

> **Erratum du 2026-09-20 (mesuré après validation)** : la première version
> disait « `floatToRational` sur les coefficients des définitions ». Faux :
> `floatToRational(273.15)` rend `8535937499999999/31250000000000`, pas
> `5463/20`, et `floatToRational(1/3600)` n'est pas `1/3600`. L'exactitude
> vient de **l'écriture décimale des définitions** (`parseDecimalToRational`, par
> `extractRational`, sur `"273.15"`, `"0.3048"`, `"1000"` : exact ; `units/exact.ts`),
> composée **par unité nommée**
> (`km/h` = `1000` × `3600⁻¹` = `5/18`, jamais le flottant `0,2777…`). Deux
> familles n'ont pas d'écriture décimale finie et demandent une définition
> exacte : `°F` (`5/9`) et les angles `°`/`deg` (`π/180`, à porter comme
> multiple **symbolique** de π, ce que `normalize` sait déjà faire : `30° ≡ π/6 rad`).

| paire                     | attendu                   |
| ------------------------- | ------------------------- |
| `12000[m]` ≡ `12[km]`     | vrai                      |
| `1[h]` ≡ `3600[s]`        | vrai                      |
| `90[km/h]` ≡ `25[m/s]`    | vrai                      |
| `6[km^2]` ≡ `2[km]*3[km]` | vrai                      |
| `12[km]` ≡ `12`           | faux                      |
| `12[km]` ≡ `12[kg]`       | faux                      |
| `1[ft]` ≡ `0.3048[m]`     | vrai (exact : 3048/10000) |

⚠️ Ceci **remplace** le choix de la PR #376 (un facteur par unité nommée, sans
conversion) : `unit-factor.test.ts` (`normal/__tests__/`) a basculé, `12[km]` y ressort
`12000[m]`.

_Vérifié le 2026-12-08._

### D.2 Températures — les règles de l'ancien `evaluateWithUnits`, reprises telles quelles

L'ancienne évaluation (`evaluateWithUnits`, retirée depuis) refusait `20 °C + 5 °C` et
`2 × 20 °C`, et rendait `30 °C − 20 °C → 10 K`, `20 °C + 5 K → 25 °C`. `normalize`
applique les mêmes règles, **sans lever d'exception** :

| expression       | forme normale                       | équivalences attendues             |
| ---------------- | ----------------------------------- | ---------------------------------- |
| `20[°C]`         | `5863/20 · K` (293,15 K exact)      | `≡ 293.15[K]` vrai, `≡ 20[K]` faux |
| `30[°C]-20[°C]`  | `10 · K`                            | `≡ 10[K]` vrai                     |
| `20[°C]+5[K]`    | `5963/20 · K`                       | `≡ 25[°C]` vrai                    |
| `20[°C]+5[°C]`   | opaque (pas une grandeur)           | `≡` à rien d'autre que soi-même    |
| `2*20[°C]`       | opaque                              | idem                               |
| `-20[°C]-5[°C]`  | `-25 · K`                           | `≡ -25[K]` vrai                    |
| `-20[°C]+30[°C]` | opaque (somme de deux températures) | `≡ 10[K]` faux                     |

Depuis la PR 4 de lecture-grandeurs (2026-10-20), l'unité multiplie tout le terme : `2*20[°C]` se lit
(2×20) °C, une température dont la valeur est un produit — `tidy` la garde telle quelle et `normalize`
la laisse opaque (`isMultipliedTemperature`, `units/conversion.ts`) ; `(2*20)[°C]` vaut 40 °C. Le signe
fait partie de la valeur : `-20[°C]` est −20 °C (décision Q-T2 de David, qui remplace la lecture B2
« un opposé dans une somme est une soustraction », gardée pour `-(20[°C])+30[°C]` ≡ 10 K).

Pourquoi « ça change le sens de même grandeur » : une valeur en °C se lit soit
comme une température absolue (20 °C = 293,15 K), soit comme un écart (une
hausse de 20 °C = 20 K). La décision 2 choisit la lecture absolue pour une
grandeur seule ; la différence de deux absolues est un écart. C'est exactement
la convention de l'ancien `evaluateWithUnits`.

_Vérifié le 2026-12-08._

### D.3 Affichage (`tidy`, étape 10) — décision 3

> **Depuis le 2026-11-02, ce choix scolaire n'est plus le défaut** : `tidy` écrit une grandeur
> dans une unité TAPÉE (`unitChoice: 'written'`, la valeur avec le moins de chiffres, à égalité la
> plus petite unité ; durées en h-min-s quand au moins deux de h, min, s sont tapées). Règle et
> exemples : [grandeurs.md](../grandeurs.md#calculer--tidy-une-unité-tapée). Ce qui suit décrit
> l'option `unitChoice: 'school'`, que plus aucun appelant ne demande, et le repli de
> `'written'` quand aucune unité tapée ne convient.

Une grandeur **numérique** est écrite, en **décimal**, dans une unité scolaire de sa
famille (`schoolFamily`, `units/selection.ts`) — la phase 0 disait « l'unité qui place sa
valeur entre 0,1 et 1000 (`selectBestUnit`, mode `best`) » :

> **Erratum 2 du 2026-09-20 (revue de la PR 3, mesuré)** : le mode `best`
> parcourt la famille de la plus grande unité à la plus petite et retient la
> première au-dessus du plancher — il rend `5 m → 0,5 dam`, `0,3 kg → 3 hg`,
> `30 s → 0,5 min`. Décision prise pour `tidy` : **unités scolaires seulement**
> (km/m/cm/mm, km²…mm², m³/L/mL, kg/g/mg, an/j/h/min/s/ms ; une seule unité pour
> K, A, mol, cd, rad, €, $) et **valeur ≥ 1 préférée** — la plus
> grande unité scolaire dont la valeur est ≥ 1, sinon la plus petite. D'où
> `0,005 m → 5 mm` (et non `0,5 cm`, exemple hérité du mode `best`), `600 m → 600 m`, `0,3 kg → 300 g`. Une valeur sans écriture décimale
> finie garde son unité (`1/3 km`).

| entrée          | attendu   |
| --------------- | --------- |
| `12000[m]`      | `12 km`   |
| `0.005[m]`      | `5 mm`    |
| `12[km]+500[m]` | `12,5 km` |
| `3600[s]`       | `1 h`     |
| `1500[g]`       | `1,5 kg`  |
| `90[km/h]*2[h]` | `180 km`  |
| `2[km]*3[km]`   | `6 km²`   |
| `12[km]`        | `12 km`   |

Cas limites :

- **grandeur symbolique** (`x[m]`, `v[km/h]·t[h]`) : pas de choix d'unité, unité
  composée mise au propre (`t v km`) ;
- **unité composée sans famille** (`kg·m/s²`) : on affiche l'unité dérivée
  reconnue quand il y en a une (`N`, `recognizeDerivedUnit` de
  `units/conversion.ts`) ; en `'written'`, l'unité tapée passe d'abord
  (`3[kg·m/s²]` reste) ;
- **températures** : **jamais** de changement d'unité (`selectBestUnit` ignorait
  le décalage : `20[°C]` → `20 K`, faux). Une température s'affiche dans l'unité
  écrite par l'utilisateur ; une différence en K.
- **nombre exact vs décimal** : la valeur d'une grandeur avec unité s'écrit en
  décimal si elle est finie ; un nombre sans unité suit son registre (§A.3) :
  `7/12`, `2√2`, `0,75`.

_Vérifié le 2026-12-08._

---

## E. Cas limites et erreurs (toutes fonctions)

- `tidy` sur une relation, une matrice, un morceau, une limite (et une
  expression logique, un complexe, une composition) : enfants mis au propre,
  nœud conservé (`tidyStructure`, `collect.ts`) ; infini et zéro signé rendus tels
  quels.
- `tidy` sur une composition d'unités affines interdite : nœud conservé, pas
  d'exception ; `areEquivalent` rend `false` sans lever.
- Une expression sans variable ni unité qui n'est pas un rationnel exact
  (`√2+1`, `π/3`) : jamais évaluée en décimal (seulement rangée : `1+√2`).
- Coût : `tidy` ne consulte jamais la fonction de coût (`common/cost.ts`) ; elle sert
  au moteur pédagogique (`cleanest`, calculs de nombres) et à `exactValueToShow`.

_Vérifié le 2026-12-08._

---

## F. Ce qui ne change pas

- `normalize` reste le seul décideur d'équivalence ; `areEquivalent` ne
  regarde jamais `tidy`.
- `pedagogical-simplify` applique ses règles (phase A), puis met au propre
  par `tidy` en racontant ses gestes (`tidyAsSteps`, `reduce-steps.ts`, intentions
  `reduced` et `cleanest`).
- `simplify()` est retiré (2026-12-13, chantier fusion-moteurs) ; ses appelants (console
  de mathAST, conduite, Taylor) passent par le moteur pédagogique (`reduced`,
  `reducedUnderCondition`, `simplifyWithCondition`) ou `canonicalForm` ;
  `simplifyExact` (géométrie) passe par `evaluate`.

_Vérifié le 2026-12-08._

---

## G. Options, appelants, validation

### G.1 Options et narration

- `options.recorder` (`TidyStepRecorder`) : `tidy` raconte ses étapes
  (`tidy-fold-numbers` « On calcule les nombres », `tidy-collect-like-terms`,
  `tidy-sort-terms`, `tidy-sort-numbers` (somme sans lettre, « On range les nombres », V87), `tidy-number-first`, `tidy-without-i-first`, `tidy-choose-unit`,
  `tidy-write-duration` « On décompose la durée en heures, minutes, secondes » — dit
  même quand seul l'affichage change (`1[h]+30[min]` → `1[h] 30[min]`, 2026-11-03 ;
  `tidyAsSteps` compare l'écriture À L'ÉCRAN, `sameShown`, pour que `.simplifier` la montre),
  `tidy-power-to-root` « On écrit la puissance avec une racine carrée », …). Une étape
  n'est nommée que si une **seule** famille de gestes a travaillé ; sinon le
  filet `tidy-terms` « On met chaque terme au propre » (c'est le cas de la
  réduction d'une fraction de sommes, §A.1). Une relation est racontée entière
  (`3x+2x=5 → 5x=5`). Un enregistreur vaut pour **un** appel ; le résultat ne
  dépend jamais de sa présence. Spec : `docs/archive/wip/tidy-voix-phase0.md`.
- `options.unitChoice` : `'written'` (défaut depuis le 2026-11-02) — une unité
  tapée, celle où la valeur a le moins de chiffres, à égalité la plus petite
  (`7 mm · 5 cm → 3,5 cm²`, `120 km / 2 h → 60 km/h`, `5 km + 3 m → 5003 m`) ;
  ou `'school'` — §D.3 (2026-09-27).
- `options.durations` : `'hms'` (défaut) — une durée où au moins deux de h,
  min, s sont tapées s'écrit en h-min-s, au niveau de tête seulement
  (`2[h]+30[min] → 2[h] 30[min]`, somme juxtaposée, `tidy/duration.ts`) ;
  `'single'` — UNE grandeur (`2.5[h]`). Les sous-expressions reçoivent
  toujours `'single'` : `(2[h]+30[min])/1[s] → 9000`.
- `options.typeCtx` : les hypothèses déclarées sur les variables (ADR 0012) ;
  « x non nul » ou « x > 0 » permet `x/x → 1`, `x²/x → x` (S3, 2026-10-23).
- `options.domain` : des expressions dont le domaine de définition est acquis
  — `f` pour sa dérivée. L'argument d'un `ln`, un dénominateur, la base d'une
  puissance négative ou d'exposant variable y sont non nuls, et un produit non
  nul a tous ses facteurs non nuls : avec `f = ln(kx)`, `k/(kx) → 1/x` ; avec
  `f = x ln x`, `x·(1/x) → 1`. Les dérivées le passent toutes (`tidyTerms`,
  `finalDerivative` de `withTidyStep` et de la carte f′ de l'Atelier, `reducedDerivative`, `.diff`).
  Limite connue : une somme n'y est pas ramenée à sa partie primitive —
  `1/(2x+2)` dit `2x+2 ≠ 0`, pas `x+1 ≠ 0`.
- **`tidyWithConditions(node, options)`** → `{ result, conditions }` (chantier tidy-conditions,
  David 2026-10-26 ; la variante de S3) : fait ce que S3 refuse à `tidy` et dit à quelle
  condition — `x/x → 1`, pour x ≠ 0 ; `ln(x) − ln(x) → 0`, pour x > 0 ; `√x/√x → 1`, pour
  x > 0 ; `(x+1)²/(x+1) → x+1`, pour x ≠ −1. Les conditions sont réunies (une par expression,
  la plus forte : `x > 0` contient `x ≠ 0`, `x ≥ 0` et `x ≠ 0` donnent `x > 0`) et ne redisent
  ni une hypothèse déclarée, ni un domaine acquis, ni ce que le résultat dit encore
  (`x/x + ln(x) → ln(x) + 1`, sans condition). Domaines écrits (§ 5, L3, `domainConditions` de
  `tidy/sign.ts`) : `tan u` → `cos u ≠ 0`, `cot u` → `sin u ≠ 0` (L64, 2026-12-01), `arcsin u` / `arccos u` → `u + 1 ≥ 0` et `1 − u ≥ 0`
  (`tan(x) − tan(x) → 0`, pour cos(x) ≠ 0 ; `arcsin(x) − arcsin(x) → 0`, pour −1 ≤ x ≤ 1). Une
  condition qu'on ne sait pas écrire simplement (`sec`, `csc`, `arccosh`) : la
  simplification n'a pas lieu. Sans condition à poser, le résultat est
  celui de `tidy`. Écriture : `describeConditions` (`x ≠ −1`, `x \neq -1` ; sur la lettre si
  l'expression est affine en une seule lettre, entière sinon : `x^2−1 ≠ 0`). Le moteur :
  `settings.conditions` dans `collect.ts`, aux refus de S3 (`keepDomain`, `keepsUnderBar`,
  somme nulle).
- **`domainLoss(before, after)`** (`tidy/conditions.ts`) : ce que `after` a perdu du domaine de
  `before` — `[]` si rien, `null` si une condition perdue ne s'écrit pas. Comparaison
  des conditions de définition (dénominateurs, `ln`, racines, puissances), indépendante de
  l'écriture (`1+x` et `2x+2` disent x ≠ −1 comme `x+1`, `conditionKey`) : au pire elle redit
  une condition vraie. **`domainChanges(before, after)`** (§ 4.2 de tidy-conditions) : ce que
  la réécriture fait du domaine, `{ conditions, narrows }`. Une seule lettre et des conditions
  dont l'ensemble se lit (`conditionSet` : intervalles et points, pas de famille périodique) :
  les **ensembles** se comparent — égaux, `[]` (`ln(x³) → 3 ln x`, `ln(x²) + ln x → 3 ln x`) ;
  sinon les conditions perdues puis gagnées, chacune retirée si les autres (et celles que les
  deux écritures partagent) l'impliquent : `ln(x²) → 2 ln x` dit `x > 0` (pas `x² > 0`),
  `ln(x(x+1)) → ln x + ln(x+1)` dit `x > 0`, `√x √(x+1) → √(x(x+1))` dit `x ≥ 0`. Un domaine qui rétrécit sans point commun avec celui
  d'avant (`ln(x²) + ln(−x)`, défini pour x < 0 : « pour x > 0 » serait vide) : `null` (revue
  Opus du § 4.2). Plusieurs lettres, domaine rétréci (§ 5, L5, `narrowedByLetters`) : accepté
  quand chaque condition d'après porte sur une seule lettre (chaque lettre garde un point :
  l'ensemble d'après, un produit, n'est pas vide) et que chaque condition perdue s'en déduit
  par les signes de ses facteurs (`signsOf` : produit, quotient, opposé, puissance entière ;
  un facteur d'une lettre lu sur son ensemble, un nombre par sa valeur) — `ln(xy) → ln x + ln y`
  dit `x > 0, y > 0`, `ln(x/y)` aussi, `√(xy) → √x √y` dit `x ≥ 0, y ≥ 0`, `ln(−xy)` dit
  `x < 0, y > 0` ; les conditions gagnées, élaguées lettre par lettre. Une condition d'après
  affine en plusieurs lettres qu'aucune autre ne partage compte comme un morceau du produit
  (`affineAtom`, L62, 2026-11-29) : `ln((x+y)z) → ln(x+y) + ln z` dit `x+y > 0, z > 0`. Sinon
  `null` : `ln((x²+y²)z)` (pas affine), `ln((x+y)x)` (lettre partagée), `ln(xy) → ln x + ln(−y)`
  (`x > 0` et `y < 0` ne donnent pas `xy > 0`).
  Plusieurs lettres lues **lettre par lettre** (`byLetters`, `widenedByLetters`, V81 et L65,
  2026-11-29) : chaque condition d'une lettre donne son ensemble ; une condition de plusieurs
  lettres est impliquée par les signes des autres (`xy > 0` avec `x > 0` et `y > 0`), ou en fait
  déduire une (`xy > 0` et `y > 0` → `x > 0`, `deducedFactor`). Les deux domaines sont alors des
  produits comparés lettre par lettre : les mêmes, `[]` (`ln(xy) − ln y → ln x + ln y − ln y`) ;
  élargi, le domaine d'avant pour chaque lettre que la perte touche — `ln(xy) − ln y → ln x` dit
  `x > 0, y > 0`, `ln x + ln y − ln(xy) → 0` aussi (et non `xy > 0`), `ln x + y/y → ln x + 1`
  dit `y ≠ 0` ; sinon (`xy > 0` seul), la lecture d'avant.
  Plusieurs lettres, domaine élargi : la perte, sans élagage (`x/x + y/y` : `x ≠ 0`, `y ≠ 0`).
  Les conditions disent le signe d'une puissance entière (`x² > 0` → `x ≠ 0`, `x³ > 0` →
  `x > 0`, `x⁻² > 0` → `x ≠ 0`, `2/x > 0` → `x > 0`). **`plainConditions(conditions, answer)`** : `u ≠ 0` en points exclus quand `u`
  ne s'annule qu'en des points exacts — rationnels ou écrits sans lettre avec des entiers
  (`isExactPoint`, § 5 L2) : `ln(x) ≠ 0` → `x ≠ 1`, `x² − 1 ≠ 0` → `x ≠ −1 et x ≠ 1`,
  `4x² − 1 ≠ 0` → `x ≠ ±1/2`, `x² − 2 ≠ 0` → `x ≠ −√2 et x ≠ √2`, `x − √2 ≠ 0` → `x ≠ √2`,
  `arctan(x) − 1 ≠ 0` → `x ≠ tan(1)` (`inverseCircularZero` pour arctan, arcsin, arccos) ;
  `a x³ + b ≠ 0` → `x ≠ ∛2` pour `x³ − 2` (`cubeRootOf`, V276, 2026-12-26 ; `∛2` se relit dans
  `avec` / `dans`) ; sans écriture exacte (`x³ − x − 1`) : la condition entière. Un nombre non nul
  ne demande rien : `x eˣ ≠ 0` → `x ≠ 0` (`isNonZeroConstant`). Une condition seule non affine se dit
  en intervalles (`describeAsIntervals` : `x² − 2 > 0` → « x < −√2 ou x > √2 »), `x ≥ −1` et
  `x ≤ 1` en « −1 ≤ x ≤ 1 », les inégalités avant les points exclus ; `cos u ≠ 0` n'est pas
  redit à côté de `tan u ≠ 0`, ni `sin u ≠ 0` à côté de `cot u ≠ 0` (`withoutImpliedExistence` ;
  `cot(x)/cot(x) → 1`, pour cot(x) ≠ 0). L'ensemble écrit est vérifié contre celui d'origine, le domaine de `u` redit seulement si
  la réponse et les autres conditions ne le garantissent pas (`(ln x)²/ln x → ln x` : `x ≠ 1` ;
  `ln(x)/ln(x) → 1` : `x > 0 et x ≠ 1`). `narrows` : le domaine d'après est plus petit (l'atelier
  dit alors « Pour x > 0, on peut écrire 2ln(x) »). `null` : une condition ne s'écrit pas
  (`sec`). `domainChange` en rend les conditions seules. **`avoidsPeriodicPoints(condition,
domain)`** : `cos u ≠ 0` ou `sin u ≠ 0` (familles π/2 + kπ, kπ, que `conditionSet` ne lit pas) est vraie sur un
  domaine fait d'intervalles bornés qui n'en contiennent aucun point (§ 5, L4) ; seulement
  `cos u` ou `sin u` seul (`computeDomain(1/(sin x cos x))` rend kπ, pas kπ/2) ; un point sur
  une borne ne se reconnaît, à 1e-9 près, que sur une borne écrite avec π (une borne décimale
  `1.5707963267` laisse π/2 dedans). Ces fonctions servent à l'atelier pour garder le domaine
  de toutes ses lignes, et au registre pour lire `avec` / `dans`
  (`pedagogical-simplify/under-condition.ts`, `mathAST/hypotheses/`, `atelier/domain-guard.ts`).
- `options.order` : `'canonical'` (défaut, l'étape 8) ou `'kept'` — les
  termes de **chaque** somme gardent l'ordre écrit, parenthèses comprises
  (`3+2x`, `3(1+x)`), les termes semblables regroupés à la place du premier
  (`1+2x+3x → 1+5x`, `2−x+3x → 2+2x`). La clé d'un facteur reste celle de sa
  forme rangée : `2(1+x)+3(x+1) → 5(1+x)`, et la clé d'un terme ne dépend
  pas de l'ordre de ses facteurs : `eˣ(1+x) − eˣ(x+1) → 0`. Les **facteurs**
  restent triés par `sortFactors` (`x·2 → 2x`), dans le même ordre qu'en
  défaut (étape 8, Q13 : `(1+x)eˣ`). Aucune étape
  « On range » n'est racontée (S2, chantier simplify-carte, lot 4c,
  2026-10-23).
- `tidyTerms` (`terms.ts`) : dérivées, primitives, formules du tableur, valeurs
  interdites — `tidy({ order: 'kept' })`, l'ordre écrit ou de la règle gardé (u′v + uv′) ; un quotient garde son numérateur à
  part (signe compris : `(−sin²x − cos²x)/sin²x`), sauf si la mise au propre
  complète est plus courte, ou si elle seule retire un décimal sous la barre
  (Q3 : `2x/1,5 → 4x/3`, revue de #1655) ; un négatif en tête que l'ordre rangé évite, à
  nombre de termes égal, laisse l'ordre rangé l'emporter (`−6x + 2 → 2 − 6x`).
  Un arbre construit par le moteur porte `u′v − (uv′)` sans nœud de
  parenthèse : `tidy` la garde (§A), et `tidyTerms` ne l'ouvre que si cela
  regroupe des termes (`x − 1 − (x + 1) → −2`).

_Vérifié le 2026-12-08._

### G.2 Qui appelle `tidy`

`pedagogical-simplify` (§F), l'Atelier (`src/lib/atelier/`), `solve`
(`pedagogical-solve`), les variations, les limites, la réciproque, l'intégration (forme
de classe, valeur interdite), les dérivées des corrections (`withTidyStep`, par
`finalDerivative` : `tidy` autour de la politique `cleanest`), le REPL (`cli/`),
l'évaluation (`eval/`), la génération des questions (`questions/generator/`, ubumark),
la lecture de la valeur d'une grandeur (`questions/units/parser.ts`).

_Vérifié le 2026-12-08._

### G.3 ⚠️ La validation des réponses n'utilise pas `tidy`

La **valeur** d'une réponse est jugée par `areEquivalent` (`normalize`) ; sa
**forme** par `checkForm` (`cosmetic-transforms.ts`), qui passe réponse et
attendu dans sa propre chaîne (`buildASTPipeline` : `reduceRadicalsAST`,
`reduceFractionsAST`, `removeSignsAST`, …, `sortTermsAndFactorsAST`) puis
compare les LaTeX. Les deux définitions de « propre » peuvent diverger (ordre
des termes notamment).

Seule exception : un calcul tapé dans un trou à unité (`2×3 m`, `3m+2m`) est
réduit à une grandeur par `tidy` (`questions/units/student-calculation.ts`) avant
d'être comparé comme toute réponse ; sa forme reste jugée sans `tidy`.

_Vérifié le 2026-12-08._

## H. Historique

- 2026-09-20 : phase 0, décisions fondatrices (§0), contrat (§A).
- 2026-09-21 : narration (G.1).
- 2026-09-27 : `unitChoice: 'written'`.
- 2026-10-06 : ordre des sommes de degré 1, signe des sommes toutes négatives.
- 2026-10-12 : rationnel en tête, forme a + ib (étape 8).
- 2026-10-20 : fraction de sommes irréductible (§A.1) ; document réécrit
  d'après le code ; produit sans dénominateur réduit ; signe d'une fraction ;
  deux termes : le positif devant, à tout degré ; signe sorti d'un facteur dont
  le terme de gauche est négatif, à tout degré (révise 2026-10-06).
  Les termes simples avant ceux qui contiennent une somme ; le − d'une fraction
  entre aussi dans son numérateur quand elle est opérande d'une somme
  (`1−(2x−1)/3 → 1+(1−2x)/3`).
- 2026-10-23 : S3, plus de simplification qui perd le domaine (`x/x` reste) ;
  options `typeCtx` et `domain` (chantier simplify-carte, lot 4a) ; option
  `order: 'kept'` et `tidyTerms` reconstruit dessus (lot 4c).
- 2026-10-24 : S3 étendue aux sommes, des termes à domaine restreint ne
  s'annulent pas (`ln(x) − ln(x)` reste) ; la primitive de l'intégration
  pédagogique est mise au propre sur son propre domaine (`ln|x| − ln|x| → 0`).
  Lot 5f-1 : une parenthèse sous-entendue compte comme écrite dans `tidy`
  lui-même (Q40, avant : dans `tidyTerms` seul) ; `∛x − ∛x → 0` ; en ordre
  rangé, les termes gardés pour le domaine restent côte à côte (Q41).
- 2026-10-25 : lot 5f-5, une puissance d'un rationnel positif d'exposant de
  dénominateur 2 s'écrit avec une racine carrée (`8^{1/2} → 2√2`), une racine
  exacte d'un entier se calcule (`27^{2/3} → 9`) — Q47 ; étape
  `tidy-power-to-root`.
- 2026-10-26 : `tidyWithConditions` (variante de S3) ; une base sous deux
  barres ne quitte plus le dénominateur en silence (`1/(1/x)` reste, avant :
  `x` sans condition — chantier tidy-conditions § 4.3).
- 2026-10-26 : conditions écrites sur la lettre aux points irrationnels
  (`x ≠ √2`, `x ≠ tan(1)`), en intervalles (`x < −√2 ou x > √2`) ; `tan`,
  `arcsin`, `arccos` ont un domaine écrit (tidy-conditions § 5, PR A).
- 2026-11-02 : Q9 rouverte en entier (un décimal sous une barre à lettre se
  chasse : `0,5/x → 1/(2x)`) ; une somme réduite égale à un facteur de
  l'autre côté reste des deux côtés au lieu de bloquer la réduction
  (`(2x+2)/(4(x+1)) → (x+1)/(2(x+1))`) — chantier registre-reference.
- 2026-11-02 : `unitChoice: 'written'` par défaut, une unité tapée (moins de
  chiffres) ; durées en h-min-s (`durations`) ; chantier registre-reference.
- 2026-11-29 : bornes de sin et cos (`tidy/bounds.ts`), aucune condition toujours vraie.
- 2026-12-01 : `cot` a un domaine écrit (L64) ; signe prouvé en un passage (`provenSign`, V163).

_Vérifié le 2026-12-08._
