---
rubrique: outils
couvre:
  - 'src/lib/math/**'
  - 'src/lib/mathAST/equivalence*.ts'
  - src/lib/mathAST/assumptions.ts
  - src/lib/mathAST/decimal-comma.ts
  - src/lib/mathAST/domain/validation/parse-student-domain.ts
  - 'src/lib/questions/{intervals,equations,vectors,matrices,calculus,resolution}/**'
  - src/lib/questions/angle-modulo.ts
  - src/lib/questions/complex-forms.ts
verifie: 2026-12-08
---

## En clair

Ce que veut dire, pour Chiphre, « la réponse de l'élève est égale à la réponse attendue » : **deux
expressions sont égales quand elles ont la même valeur partout où toutes deux existent**. Ainsi
`(x²−1)/(x−1)` et `x+1` sont égales, même si la première n'existe pas en 1. La page range aussi les
cas tranchés un par un par David : la virgule (`3,14` : nombre ou liste ?), `|3 − x|` et `|x − 3|`,
une inégalité écrite de droite à gauche, deux écritures d'une même racine, les hypothèses de
l'énoncé (« x > 0 »). La bonne **écriture** de la réponse est jugée à part. Vue d'ensemble du
moteur : [mathAST](README.md).

# Quand deux expressions sont-elles égales ?

> Revérifiée en entier le 2026-12-08 (`verifie:`).
>
> Écrit le 2026-09-20, après une journée où la même question s'est reposée
> quatre fois de suite sous quatre déguisements différents.
>
> Les paragraphes « Mesure » donnent l'effet mesuré le jour de chaque décision, sur le corpus
> d'alors (dépôt, prod lue) : non refaits le 2026-12-08.

## La règle, en une phrase

**Deux expressions sont équivalentes quand elles prennent la même valeur en
tout point où elles sont TOUTES DEUX définies.**

Le domaine n'entre pas dans la comparaison. Ce qui se passe là où l'une des deux
n'existe pas ne compte pas.

_Vérifié le 2026-12-08._

## Ce que ça tranche, sans avoir à en rediscuter

| paire                 | verdict  | pourquoi                                                  |
| --------------------- | -------- | --------------------------------------------------------- |
| `(x²−y²)/(x−y) ≡ x+y` | **vrai** | égales partout sauf en `x = y`, où la gauche n'existe pas |
| `(x+y)²/(x+y) ≡ x+y`  | **vrai** | idem en `x = −y`                                          |
| `√x·√x ≡ x`           | **vrai** | écrire `√x` impose `x ≥ 0` ; égales sur ce domaine        |
| `√(x²) ≡ x`           | **faux** | `√(x²)` existe pour `x < 0` et y vaut `−x`                |
| `√(x²) ≡ \|x\|`       | **vrai** | mêmes valeurs partout                                     |
| `x/x ≡ 1`             | **vrai** | égales sauf en 0, où la gauche n'existe pas               |

La ligne 4 est la seule qui rende `faux`, et c'est la seule où les deux membres
**existent** au même endroit en y prenant des valeurs différentes.

_Vérifié le 2026-12-08._

## Pourquoi cette convention et pas l'autre

C'est celle de l'algèbre des fractions rationnelles, et c'est celle qu'attend un
élève de lycée. Quand on lui demande de simplifier `(x²−y²)/(x−y)` et qu'il
écrit `x+y`, il a fait ce qu'on lui a enseigné. Le compter faux au motif que les
domaines diffèrent serait défendable mathématiquement et absurde
pédagogiquement.

Décision de David, prise le 2026-09-20 sur les quotients multivariés, et
étendue aux racines le même jour.

_Vérifié le 2026-12-08._

## Ce que la convention NE dit pas

Elle ne dit pas que le moteur sait toujours conclure. Il a des **faux
négatifs** : des égalités vraies qu'il ne prouve pas, faute d'une règle ou d'un
budget. Un faux négatif est un refus, jamais une erreur de correction dans le
sens dangereux.

Elle ne dit pas non plus que le moteur peut se permettre un **faux positif**.
Déclarer équivalentes deux expressions qui ne le sont pas compte JUSTE une
réponse FAUSSE d'élève. C'est la seule faute qui ne se rattrape pas.

⚠️ **Toutes les réductions du moteur ne vérifient PAS leur résultat.** Celles qui
calculent un facteur, comme la division exacte et le pgcd multivarié, le font :
elles recalculent le produit avant d'accepter. Celles qui appliquent une
identité, comme `√a·√a → a`, reposent sur la justesse de leur condition — et
cette condition-là a déjà été trop large une fois, en s'appliquant aux racines
n-ièmes. **Ne pas lire cette section comme une garantie.**

_Vérifié le 2026-12-08._

## Conséquence pratique quand on ajoute une règle

Avant d'écrire une réduction, se poser la question dans cet ordre :

1. **La règle peut-elle produire un faux positif ?** Si elle calcule un facteur,
   elle doit vérifier son résultat en recalculant le produit. Si elle applique
   une identité, il faut prouver que sa condition d'application est exactement
   celle de l'identité — pas « à peu près ». `√a·√a → a` a été livrée avec une
   condition qui attrapait aussi `∛a·∛a`, où l'identité est fausse.
2. **Élargit-elle le domaine ?** Si oui, c'est permis par la convention, et ça
   n'a pas à être rediscuté.
3. **Le restreint-elle ?** Alors la règle est probablement fausse : la
   convention compare sur l'intersection, pas sur le plus petit domaine.

_Vérifié le 2026-12-08._

## Ce que le moteur ne sait pas faire, et qui n'est pas un bug

Le décideur ne porte **aucune information de domaine**. Il ne sait pas que
`x ≥ 0` dans `√x·√x`, il le sait seulement parce que la règle qui fusionne les
radicaux en tient compte au moment où elle s'applique. Un mécanisme général de
contraintes sur les variables existe (`numtype/VariableAssumption`,
`domain/computeDomain`) ; il n'atteint `normalize` et `areEquivalent` que par les
**hypothèses déclarées** d'une question (ADR 0012, section « Hypothèses de l'énoncé »), et
par la positivité d'une longueur `AB` (section « Longueurs de segments ») — jamais par défaut.

Le brancher d'office rendrait le décideur **plus strict**, alors que cette convention le
veut **large**. Les deux tirent en sens inverse : un exercice qui porte sur les domaines
passe par l'option de la question, pas par un changement du décideur.

_Vérifié le 2026-12-08._

## Conséquence connue et assumée

`√x·√x ≡ |x|` rend **faux**, alors que les deux sont égaux sur `[0, +∞)`, le
seul domaine où le membre de gauche existe. Le décideur compare `x` à `|x|` et
les sépare, faute de porter le domaine. Faux négatif, assumé : `√x·√x ≡ x` est
ce qu'un élève écrit, `√x·√x ≡ |x|` est exotique.

_Vérifié le 2026-12-08._

### `\ln(x^2)` et `2\ln x` (décision de David du 2026-10-08)

`normalize` écrivait `ln(u^{2k}) = 2k·ln u`, une règle qui **restreint** le domaine (ℝ\* →
]0 ; +∞[) : fausse au sens de la section « Conséquence pratique », et fausse pour tout ce qui
lit la forme normale hors de ]0 ; +∞[ (limites en −∞, équations, primitives — revue de #947).
Elle écrit désormais `2k·ln|u|` (`expandLogPower`, `normalize.ts`), pour `ln` comme pour
`log` / `log_b`, exposant de numérateur pair (`x^2`, `x^4`, `x^{-2}`), et pour un trinôme carré
développé (`ln(x²−2x+1) = 2 ln|x−1|`, comme `√`). Base prouvée positive (`x²+1`, `eˣ`) : pas de
valeur absolue. Puissance impaire inchangée (`ln(x³) = 3 ln x`, le domaine impose x > 0).

Conséquence pour la comparaison, **sans changer la convention** : `\ln(x^2) ≡ 2\ln|x|`
devient **vrai** (il était faux), `\ln(x^2) ≡ 2\ln x` devient **faux**. Par la convention, cette
seconde paire devrait être vraie (égales sur ]0 ; +∞[, seul domaine commun) : c'est un **faux
négatif**, de la même famille que `√x·√x ≢ |x|` et `\ln|x| ≢ \ln x` (le décideur compare
`ln|x|` à `ln x` sans porter le domaine). Contrairement à `√x·√x ≡ |x|`, il n'est pas
exotique : `2\ln x` est ce qu'un élève écrit. Remède par question, sans toucher au décideur :
déclarer l'hypothèse de l'énoncé `x > 0` (ADR 0012, plus bas) — `|x| → x` et la paire redevient
vraie (`\ln(x^2y) ≡ 2\ln x+\ln y` aussi). Non traités, même famille (domaine restreint) :
`ln(uv) → ln u + ln v` et `ln(u/v) → ln u − ln v` (`expandLogProduct`, `expandLogDivision`),
laissés tels quels — `\ln(xy) ≡ \ln x+\ln y` reste vrai.

_Vérifié le 2026-12-08._

## Virgule nue : décimale ou séparateur (#520)

MathLive n'a pas de `decimalSeparator` réglé : une virgule tapée au clavier physique arrive **nue**
(`1,5`), pas `1{,}5`. La règle (`src/lib/mathAST/decimal-comma.ts`) :

- **Contexte nombre** (case à précision, `rulesSuffice`, grandeur, évaluation numérique) : toute
  virgule nue entre deux chiffres est décimale.
- **`areEquivalent(élève, attendu)`** : c'est la **réponse attendue** qui décide. Si elle porte une
  virgule séparatrice — couple ou intervalle de deux nombres `(3,14)` `[3,14]` `]3,14[`, liste
  `1,2,3`, ensemble `\{1,2\}`, `f(x,y)`, `3, 4` — aucune virgule n'est convertie, ni d'un côté ni de
  l'autre. Sinon, toute virgule nue entre deux chiffres est décimale des deux côtés.
- Une écriture qui contient `;` a toujours ses virgules entre chiffres décimales (convention
  française : `A(1,5;2)`, `[1,5;2]`).

⚠️ **Pour un auteur** : dans une réponse attendue, `(3,5)` veut dire **le couple (3 ; 5)**, pas
3,5 entre parenthèses. Écrire un décimal avec `{,}` ou un point (`3{,}5`, `3.5`), jamais une
virgule nue entre délimiteurs. Aucun des 640 modèles n'était concerné au 2026-09-29.

_Vérifié le 2026-12-08._

## Puissance d'une fonction : trois écritures, une réponse

`\sin^3(x)`, `(\sin x)^3` et `\sin(x)^3` sont la même écriture pour `checkForm`
(`unifyFunctionPowerNotationAST`, sans pénalité), qu'on attende l'une ou l'autre ; de même pour
`cos`, `tan`, `ln`, `log`, `exp` (David, 2026-12-31, V437). Les parenthèses de `(\sin x)^3` ne sont
donc pas « inutiles » : sans elles, on lirait sin(x³). Restent jugés à part : l'exposant −1
(`\sin^{-1}` peut dire arcsin), les parenthèses en double (`((\sin x))^3`, signalées), une fonction
de l'énoncé (`(f(x))^2`). Pas besoin de `constraints.brackets: "off"` dans une carte. Garde :
`notations-puissance-de-fonction.test.ts`.

## Signes superflus : le `+` devant l'infini n'en est pas un

La contrainte `signs` (`removeSignsAST`, pipeline de `checkForm`) signale un `+` unaire : `+3`,
`+x`, `++\infty`, `-(-\infty)` restent « forme perfectible ». **Exception** : `+\infty` est
l'écriture standard au lycée. `+\infty` et `\infty` sont une seule notation
(`unifyInfinityNotationAST`, sans pénalité), qu'on attende l'une ou l'autre ; `-\infty` reste
distinct. Seul le `+` collé à `\infty` est absorbé : `++\infty` garde un `+` signalé. Les cases
`intervalles` ne passent pas par ce pipeline. Pas besoin de `constraints.signs: "off"` dans une
carte pour accepter `+\infty`.

_Vérifié le 2026-12-08._

## Racine simplifiable : forme perfectible (contrainte `reducedRadicals`)

Décision de David du 2026-10-04 : une racine carrée d'entier à facteur carré est jugée comme une
fraction simplifiable. `reduceRadicalsAST` (pipeline de `checkForm`, juste avant
`reduceFractionsAST`) réécrit `\sqrt{12}` → `2\sqrt{3}`, `3\sqrt{12}` → `6\sqrt{3}`,
`\sqrt{49}` → `7` ; la contrainte `reducedRadicals` (défaut `warn`) donne ½ avec « La racine peut
être simplifiée. » (`strict` : 0 point ; `off` : ni message ni pénalité, la forme est comparée après
réduction). `\frac{\sqrt{12}}{2}` pour `\sqrt{3}` cumule `reducedRadicals` et `reducedFractions`.
Une attendue écrite `\sqrt{12}` est réduite elle aussi (`2\sqrt{3}` juste). Restent : `\sqrt[3]{16}`,
`\sqrt{x}`, un radicande décimal ou au-delà de 10⁹ ; une valeur fausse reste fausse (`\sqrt{13}`).
⚠️ Un exercice dont l'objet est de réduire une racine ou de trouver une racine (« Réduire une
racine carrée », « Trouver une racine carrée ») doit poser `constraints.reducedRadicals: "strict"`,
sinon recopier `\sqrt{12}` vaut ½. Mesure (dépôt + `REAL_TEMPLATES` + 920 modèles de prod en lecture +
synthétiques ; specs, attendue sur tirages, variantes `k\sqrt{m}` ↔ `\sqrt{k^2m}`, `n` ↔
`\sqrt{n^2}`, valeur fausse) : 34 226 verdicts, 1 238 modèles, 3 709 changés, tous sur une racine
simplifiable : 3 459 variantes `bad_form` → `unoptimal_form`, 42 `correct` → `unoptimal_form`
(cases `form: "off"`), 150 messages ou listes de contraintes, 40 specs (17 dans le dépôt, mises à
jour ; 23 en prod dont 6 sur 4 modèles PUBLIÉS : « Réduire une racine carrée », « Trouver une
racine carrée », « Trouver un nombre positif de carré donné », « Réduire une expression avec des
racines carrées »), 18 synthétiques. Aucune attendue réelle ne change de verdict.

_Vérifié le 2026-12-08._

## Même racine, indice différent (V137, 2026-12-05)

La forme normale garde un radical à **indice minimal** (`reduceRadicalIndex`, `normal/radical.ts`) :
`⁴√4 = √2`, `⁶√8 = √2`, `⁴√9 = √3`, `⁶√4 = ∛2`, et `4^{1/4}` ≡ `√2`, `4^{3/4}` ≡ `2√2`,
`∜2 · ∜2` ≡ `√2`. `⁴√8` et `∛4` restent tels quels. Une réponse de bonne valeur à un attendu écrit en
puissance (`√2` pour `4^{1/4}`) est donc reconnue : « bonne valeur, pas la forme demandée »
(`bad_form`), comme `2` pour `8^{1/3}` (décision de David du 2026-12-05).

_Vérifié le 2026-12-25._

## Racine n-ième au dénominateur, n ≥ 3 (V199, 2026-12-25)

`1/∛2 ≡ ∛4/2 ≡ ∛(1/2) ≡ 2^{-1/3}`, `∜(1/5) ≡ 1/∜5`, `(1/2)^{4/3} ≡ 2^{-4/3}` : comme pour la racine
carrée, le dénominateur est rationalisé (`rationalizeNthRootDenominator`, `normal/normalize.ts`,
multiplicateur `ⁿ√(rⁿ⁻¹)`). Sur le chemin de `equivalenceForm` **seul** : `1/∛2` s'affiche toujours
`1/∛2`. Verdict du juge : `bad_form` au lieu de `incorrect` (décision de David du 2026-12-25). Restent
non reconnus : une somme avec racine n-ième au dénominateur (`1/(1+∛2)`, `x(2+∛2)/(2+∛2) ≢ x`), un
indice > 12, `rⁿ⁻¹` > 10¹².

Mesure (V281, L168, V199 ensemble) : 38 198 paires aléatoires contrôlées numériquement, 0 faux
positif, égalités manquées 651 → 194 (17 perdues, presque toutes de la famille ci-dessus) ; 92 600
réponses de spec des 7 349 modèles du dépôt : aucun verdict changé.

_Vérifié le 2026-12-25._

## Racine d'une fraction numérique : même valeur que sa forme rationalisée

Depuis le 2026-10-23 (chantier simplify-carte, § 40) : `√(1/3) ≡ √3/3`, `√(3/2) ≡ √6/2`,
`√0,5 ≡ √2/2`, `√(1/2) ≡ 1/√2`. Avant, `normalize` (branche B4 de `sqrt`) ne développait
`√(n/d)` que si un carré sortait (`√(1/8) = √2/4` passait) ; sinon la racine restait opaque et
n'était égale qu'à elle-même. Verdict du juge, mesuré : `√(1/3)` pour `√3/3` passe de
`incorrect` à `bad_form` (« pas écrite sous la forme demandée »), comme `1/√3` ; `√3` pour `√3/3`
reste `incorrect`. Effet d'écriture : une valeur exacte calculée s'affiche rationalisée,
`{{eval:(2/3)^(1/2)}}` → `√6/3` (au lieu de `√(2/3)`). 1 008 modèles de prod × 8 tirages : aucune
différence. Reste opaque : une racine de monôme à coefficient fractionnaire (`√(x/2)`).

_Vérifié le 2026-12-08._

## Valeur absolue de deux opposés : |u| = |−u| (outil n° 79, 2026-11-28)

Une distance écrite à l'envers est juste : `|3 − x|` pour `|x − 3|`, `|b − a|` pour `|a − b|`,
`|1 − x²|` pour `|x² − 1|` (décision de David : règle générale, pas seulement une différence).
Deux endroits, il faut les deux :

- **équivalence** (`normalize.ts`, cas `abs`, `absOfMixedSignArgument`) : un argument aux termes
  des deux signes est orienté, des deux opposés, vers celui qui s'écrit sans moins en tête
  (`x − 3`). Avant, seul un argument aux termes tous négatifs était retourné
  (`|−x − 1| = |x + 1|`) ;
- **écriture** (`checkForm`, `unifyAbsoluteOppositeAST`, après le tri des termes) : une somme entre
  les barres se compare premier terme positif ; une fraction, au numérateur et au dénominateur
  chacun pour soi (`|(3 − x)/(1 − x)|` = `|(x − 3)/(x − 1)|`). Sans elle, `|3 − x|` restait refusé
  « pas écrite sous la forme demandée ».

Effet d'écriture : une valeur absolue simplifiée (`simplify`) s'affiche orientée, sans étape
ajoutée (`|3 − x|` → `|x − 3|`, `|1 − x²|` → `|x² − 1|`) ; une primitive en `ln|…|` aussi,
`∫ 1/(1 − x) = −ln|x − 1|` (au lieu de `−ln|−x + 1|`), `∫ −3/(4 − 2x) = 3/2 ln|x − 2|` (comme
`∫ 1/(2x − 4)` déjà). Hors de la règle d'écriture (équivalence juste, forme refusée, aucun cas
d'élève) : un coefficient négatif sans moins écrit (`|(√2 − 1)x + 1|` pour `|(1 − √2)x − 1|`),
`|−(x − 3)|`, un facteur sorti des barres (`2|x − 3|` pour `|2x − 6|`, refusé même en
équivalence) ; `cos(3 − x)` n'est pas retourné.

_Vérifié le 2026-12-08._

## Inégalité et encadrement lus de droite à gauche (outil n° 81, 2026-12-01)

Une relation se lit dans les deux sens : `x<2` et `2>x`, `y=x+1` et `x+1=y` sont la même
relation, membres échangés et signe retourné (décision du 2026-10-02). Un **encadrement** (chaîne
`−2 < x ⩽ 3`) se compare maillon à maillon, à l'endroit ou **entièrement** retourné
(`comparison-backwards.ts`) : `3 ⩾ x > −2` est juste pour `−2 < x ⩽ 3` ; `3 > x > −2` est faux
(3 exclu) et fait l'erreur prévue `−2 < x < 3` ; `3 ⩽ x < −2` et `x > −2 ⩽ 3` (un seul maillon
retourné, que la comparaison membre à membre acceptait jusque-là) sont faux.

La comparaison d'écriture (`checkForm`, attendue comme modèle de forme) accepte de même la
réponse qui, retournée, s'écrit comme l'attendue : `3 ⩾ x` pour `x ⩽ 3` était « pas écrite sous
la forme demandée ». Les égalités ne sont pas retournées pour la forme. `x > −2 et x ⩽ 3` n'est
pas lu (aucun élève vu, phase 0 du 2026-12-01).

Seules les chaînes de comparaisons (`<`, `>`, `⩽`, `⩾`) sont lues à plat : une chaîne d'égalités
ou d'implications (`x=2 ⟹ y=3` contre `2=x ⟹ y=3`, `a=b=c` contre `b=a=c`) garde la comparaison
maillon par maillon, chaque maillon pouvant être échangé.

_Vérifié le 2026-12-08._

## Factorisation : facteurs écrits avec l'autre signe (V156, 2026-12-05)

La comparaison d'écriture (`checkForm`) accepte un produit dont les facteurs sont ceux de
l'attendue **à un signe près**, dans n'importe quel ordre, si le signe d'ensemble est le même :
pour `(x − 3)(5x + 3)`, `(3 − x)(−5x − 3)`, `−(3 − x)(5x + 3)` et `(−5x − 3)(3 − x)` sont justes ;
`−2(3 − x)` pour `2(x − 3)` aussi. Chaque facteur est comparé, écriture contre écriture, au facteur
attendu ou à son opposé écrit terme à terme (`x − 3` → `−x + 3`) : un facteur non réduit
(`5x + 4 − 1`) ou non décomposé (`(2x − 6)(5x + 3)` pour `2(x − 3)(5x + 3)`) reste « pas écrit
sous la forme demandée » (`sameFactorsUpToSign`, `cosmetic-transforms.ts`). Décision de David du
2026-12-05 : toute factorisation complète et juste est juste.

_Vérifié le 2026-12-08._

## Décimal attendu, fraction légitime : attendue EXACTE + `acceptDecimal`

Pas de règle générale « fraction exacte juste pour un décimal attendu » (abandonnée le
2026-10-06 : elle aurait changé 82 cartes publiées où écrire le décimal EST l'exercice). Quand une
fraction est aussi légitime qu'un décimal (probabilité, coefficient d'une matrice de transition),
l'auteur écrit l'attendue sous sa forme exacte (`\frac{2}{5}`) et active `acceptDecimal` : la
fraction et le décimal exact (`0.4`) sont justes, un arrondi (`0.33` pour ⅓) reste faux. Exemples :
`scripts/questions/graphes-matrices-expertes/` B-12 à B-14.

**Pourcentage d'une proportion** (option `acceptPercent`, décision de David du 2026-11-30) : un
pourcentage est une écriture d'une proportion. Case réglée `acceptPercent: true` (ou
`blankDefaults`), attendu `\frac{1}{8}` ou `0{,}125` : `12{,}5\,\%` est juste (pourcentage d'un
nombre simple, de même valeur ; zéro inutile `12{,}50\,\%` à ½ point). Un calcul non effectué
(`10\%+2{,}5\%`), une fraction suivie de `%` et une valeur différente gardent leur verdict ;
un attendu déjà en pourcentage est jugé comme avant. Sans l'option, `12{,}5\,\%` pour `\frac{1}{8}`
reste `bad_form`. Symbole oublié (`12{,}5` pour `\frac{1}{8}`, accord de David du 2026-12-01) :
faux, avec le message « N'oublie pas le symbole % », comme pour un attendu en pourcentage ; un
nombre simple seulement (`\frac{25}{2}` n'y a pas droit), ni précision, ni unité, ni forme imposée
(suivie de %, la réponse n'y serait pas juste) ; case seule et ordre libre (en ordre imposé à
plusieurs cases, message générique, comme pour un attendu en pourcentage). Éditeur : « Accepter
le pourcentage d’une proportion (12,5 % pour 1/8) ». Tests :
`answer-validator-accept-percent.test.ts`, `accept-percent-template.test.ts`.

_Vérifié le 2026-12-08._

## Notation combinatoire : `n!`, `\binom{n}{k}` (option `acceptCombinatorialNotation`)

Depuis le 2026-10-05, les deux parseurs (LaTeX et maison) lisent la factorielle postfixe `n!` et
`\binom{n}{k}` (`\dbinom`, `\tbinom`) ; ils produisent le MÊME nœud que `factorial(n)` /
`binom(n, k)` d'`eval` (#821). Avant, `6!` donnait « Unexpected token: ! » et l'élève qui tapait
`6!` pour 720 avait faux.

- **Priorité** : `!` s'applique à ce qui le précède immédiatement sur la ligne, comme à l'écran.
  `2^3!` = (2³)! (l'exposant TeX est un seul atome : MathLive écrit `2^3!` quand le `!` est HORS
  de l'exposant ; même lecture en syntaxe maison), `2^{3!}` = 2^(3!), `n!^2` = (n!)²,
  `-3!` = −(3!), `2n!` = 2·(n!), `(n+1)!` = factorial(n+1), `3!27!` = 3!·27! (un nombre juste
  après `!` ouvre une multiplication implicite, pour `\frac{30!}{3!27!}`). `3!!` (double
  factorielle) est **refusé** ; `(3!)!` est lu.
- `\!` (espace négatif LaTeX) reste un espace, jamais une factorielle. En syntaxe maison, `!=`
  reste la relation ≠ (`x!=3` = x ≠ 3 ; écrire `x! = 3` avec une espace pour une factorielle) et
  `!x` le NON logique. Exception : entre dollars dans une **question** (`$4!=24$`, `$n!=…$`), `!=` collé
  est une factorielle suivie d'un égal, comme en LaTeX, où ≠ s'écrit `\neq` (V392, David, 2026-12-25 ;
  `FACTORIAL_EQUALS_REGEX`, `questions/generator/content-resolver.ts`). Conditions inchangées.
- **Valeur** : `normalize` calcule en entiers exacts (BigInt) quand les arguments sont des
  entiers, n ⩽ 200 : `6!` ≡ 720, `\binom{10}{3}` ≡ 120, `\frac{30!}{3!27!}` ≡ 4060 (borne sur n,
  pas sur le résultat, contrairement à `eval` qui reste à ≤ 2⁵³ − 1). `n!`, `(1/2)!`,
  `1000000000!` restent des nœuds opaques, jamais une erreur.
- **Affichage** : `toLatex` écrit `n!`, `\left( n+1 \right)!`, `\left( 3! \right)!`,
  `\binom{n}{k}` ; relu à l'identique.

**Verdict dans une case ordinaire** (décision de David) : par défaut, une notation non calculée
pour un attendu numérique est jugée comme `10\times9\times8` — même statut, quel qu'il soit
(`bad_form` + contrainte `form` en général ; `unoptimal_form` sur une case à forme exigée
acceptable ; `correct` sur une case de calcul). L'option de case (ou de `blankDefaults`)
`acceptCombinatorialNotation: true` la rend `correct` : au bac, en dénombrement, `\binom{32}{5}` est
une réponse acceptée. Admis : nombres, + − × ÷, fraction, puissance, parenthèses, et au moins une
factorielle ou un coefficient binomial (`\binom{4}{2}\times\binom{28}{3}`,
`\binom{32}{5}-\binom{28}{5}`) ; `10\times9\times8` garde son statut, une valeur fausse reste
fausse. ⚠️ Ne pas poser l'option quand la consigne demande de calculer un coefficient
(« Calcule $\binom{n}{2}$ ») : la recopie serait juste. Éditeur : « Accepter la notation
combinatoire (n!, coefficient binomial) » (paramètres partagés). Clavier virtuel : une carte de
Terminale reçoit un onglet « n! » (touches `n!` et `\binom{}{}`,
`questions/combinatorics/keyboard-combinatorics.ts`) ; ailleurs, `!` n'est qu'en Maj sur la touche
`|` de la couche « symboles » de MathLive (non vérifié le 2026-12-08 ; clavier physique : `!`).

Mesure (dépôt + `REAL_TEMPLATES` + prod du 2026-10-05 en lecture, 1 271 modèles ; specs, rendu
et attendue sur 8 tirages par variation, variantes `k!` / `\binom{n}{k}` de même valeur) :
80 346 entrées, 2 546 changées, toutes des variantes de la classe visée (`incorrect` →
`bad_form[form]` 2 536, → `unoptimal_form[form]` 6, → `correct` 4 sur des cases de calcul
intégral / primitive, où `3\times5` est déjà `correct`). 0 spec, 0 attendue, 0 rendu changé —
dont 1 480 rendus contenant `!` (ponctuation, images, `{{k}}!` des corrigés) dans 25 modèles.

_Vérifié le 2026-12-08._

## Exposants littéraux (#521)

La forme normale ne porte que des exposants **rationnels** (`SymbolicFactor.exponent: Rational`).
Plutôt que de la changer (800-1 200 lignes, écarté le 2026-09-29), cinq règles sur le chemin de
`equivalenceForm` seul — rien ne change à l'affichage :

- **Base numérique strictement positive** (`rules/general-power.ts`) : `a^u → exp(u·ln a)` quand
  `u` n'est pas rationnel. `2^{2x}/2^x ≡ 2^x`, `4^x ≡ 2^{2x}`, `2^x·3^x ≡ 6^x`, `3·2^n ≡ 6·2^{n-1}`.
- **Base numérique négative** (`mergeNegativeBasePowers`) : `a^{u+k} = a^u·a^k` (k entier) et
  `(a^u)^p(a^v)^q = a^{pu+qv}` (p, q entiers), vrais partout où les deux membres existent.
  `5(-2)^n ≡ -10(-2)^{n-1}`. `(-2)^{2n} ≢ 4^n` (en n = ½ : −2 contre 2).
- **Exposant opaque** (L137, 2026-12-07) : le drapeau `canonicalOpaquePowers` de `normalize.ts`, posé par `equivalenceForm` et par la comparaison seuls, bâtit la puissance sur sa base et son exposant mis sous forme normale : `x^{i/2} ≡ x^{\frac12 i}`, `x^{y+1} ≡ x^{1+y}`. Sur le chemin de l'affichage il reste éteint : `x^{1.5}` et `\ln(0.1)` gardent l'écriture de l'élève.
- **Exposant à calculer** (L168, 2026-12-25, `rules/integer-shift-power.ts`) : un exposant de valeur
  entière est écrit comme cet entier. `2^{3!} ≡ 64`, `2^{2+1} ≡ 8`, `x^{3!} ≡ x^6` (jusqu'à 1000 en valeur
  absolue).
- **Décalage entier, base quelconque** (V281, 2026-12-25, même fichier) : `a^{u+k} = a^u·a^k` pour `k`
  **entier**, vrai partout où les deux membres existent, sans hypothèse. `q^{k-1}-q^k ≡ q^{k-1}(1-q)`,
  `q·q^{k-1} ≡ q^k`, `q^{n+1}/q^n ≡ q`. Verdict du juge pour un attendu factorisé : `bad_form` au lieu
  de `incorrect` (décision de David du 2026-12-25). Bornes communes aux
  deux règles : exposant ou décalage ≤ 1000 ; base à plusieurs termes, puissance développée ≤ 64
  termes. Au-delà, le nœud reste opaque.
- **Dérivée n-ième** : `y^{(3)}`, `f^{(n+1)}(x)` (exposant entre parenthèses, sur une lettre) ne sont
  touchés par aucune des deux règles, `y^{(3)} ≢ y^3`. En revanche `y^{(n)} ≡ y^n`, défaut antérieur.
- **Base variable, le reste** : **aucune règle** sans hypothèse — `x^a·x^b ≢ x^{a+b}`, `(x^2)^n ≢ x^{2n}`
  (supposer x > 0 d'office donnerait un faux positif en x = −1, n = ½). Tranché par l'ADR 0012 :
  reconnu quand le modèle déclare l'**hypothèse de l'énoncé** x > 0 (section suivante).

Faux négatifs connus : `(-2)^n/(-2)^m ≢ (-2)^{n-m}`, `(-2)^n(-3)^n ≢ 6^n`, `(-8)^{x/3} ≢ (-2)^x`,
`(√2)^x ≢ 2^{x/2}`, `0^x ≢ 0`. Revue adverse : 7 729 paires, 0 faux positif.
Reconnu en revanche : `(2^x+4^x)/2^x ≡ 1+2^x`.

_Vérifié le 2026-12-25._

## Hypothèses de l'énoncé (ADR 0012)

`areEquivalent(a, b, { assumptions: { x: 'positive', n: 'integer' } })` compare sur l'intersection
des domaines ∩ le domaine **déclaré**. Vocabulaire : `positive` (x > 0), `nonnegative` (x ≥ 0),
`nonzero`, `integer`, `natural` (`src/lib/mathAST/assumptions.ts`, traduit en `TypeContext` de
`numtype`). Sans hypothèse, ou `{}` : rien ne change (verdicts de la revue #521 identiques à l'octet).

| hypothèse   | devient juste                                                                         | reste faux                                         |
| ----------- | ------------------------------------------------------------------------------------- | -------------------------------------------------- |
| x > 0       | `x^a·x^b ≡ x^{a+b}`, `(x^a)^b ≡ x^{ab}`, `2^x·x^x ≡ (2x)^x`, `√(x²) ≡ x`, `\|x\| ≡ x` | `x^a ≡ x^b`, `(−x)^a(−x)^b ≡ (−x)^{a+b}`, `−x ≡ x` |
| x ≥ 0       | `√(x²) ≡ x`, `\|x\| ≡ x`                                                              | `x^a·x^b ≡ x^{a+b}` (0^a)                          |
| n entier, ℕ | `(−2)^{2n} ≡ 4^n`, `(−1)^{2n} ≡ 1`, `(−1)^n(−1)^n ≡ 1`, `((−2)^n)² ≡ 4^n`             | `2^n ≡ 3^n`, `(−2)^n ≡ 2^n`, `(−2)^{3n} ≡ 8^n`     |

Trois règles, sur le chemin de `equivalenceForm` seul, chacune gardée par un prédicat de `numtype`
ET par la présence d'une variable déclarée dans l'expression (une hypothèse sur `y` ne change rien
ailleurs) : base déclarée strictement positive → `exp(u·ln base)` (`rules/general-power.ts`) ;
`|u| → u` pour `u ≥ 0` déclaré (`normalize.ts`, cas `abs`) ; `a^{2k} → |a|^{2k}` pour une base
négative et un exposant entier pair en variables déclarées entières (`foldEvenIntegerPower`).
Revue adverse, tirages dans le domaine déclaré seul : 11 533 paires, 0 faux positif (2026-09-29).

**La forme aussi** (2026-10-04) : sous l'hypothèse `u ≥ 0`, la comparaison de forme d'une case
ordinaire lit `|u|` comme `u` (`absoluteUnderAssumptionsAST`, `cosmetic-transforms.ts`, même
oracle et même garde « algèbre simple » que `areEquivalent`). `\ln|x|+2` pour `\ln(x)+2` avec
x > 0 est **juste**, sans remarque (avant : juste en valeur, puis « pas sous la forme demandée ») ;
`2\left|x+1\right|` pour `2(x+1)` aussi. Sans hypothèse, `\ln|x|` pour `\ln(x)` reste faux
(les deux existent en x = −1 et y diffèrent). L'hypothèse se déclare dans
`options.answerAssumptions` du modèle.

_Vérifié le 2026-12-08._

## Logarithmes de base quelconque

**`\log` sans base est décimal** (convention du dépôt : `normalize`, l'évaluateur, la dérivation).
Sur le chemin de `equivalenceForm` seul, `\log_{b}(a)` devient `\ln(a)/\ln(b)` et `\log(a)` devient
`\ln(a)/\ln(10)` (`normal/rules/log-base.ts`) — même domaine des deux côtés (a > 0, b > 0, b ≠ 1),
rien ne change à l'affichage. Deviennent justes : `\log_{x}(2) ≡ \frac{\ln 2}{\ln x}`,
`\log_{4}(x) ≡ \frac{1}{2}\log_{2}(x)`, `\log_{10}(x) ≡ \log x`, `\log_{e}(x) ≡ \ln x`,
`\log_{1/2}(8) ≡ −3`, `\log^{2}_{2}(x) ≡ (\log_{2}x)^{2}` (exposant conservé, réciproque `^{-1}` exclue),
`\log_{x}(x^{a}) ≡ a` (`log_b(b^u) → u` avant le quotient). `\log_{x}(x) ≡ 1` est vrai par la convention (comme `x/x ≡ 1`).

Faux positif corrigé : `|\log_{x}(2)| ≡ \log_{x}(2)` rendait vrai, l'évaluateur lisant `\log_{x}(2)`
comme `\log 2` (base ignorée, donc « positif »). Le signe de `\log_{b}(a)` n'est connu que si `b`
l'est : `b > 1` garde le signe de `\log a`, `0 < b < 1` l'inverse, base variable → inconnu. Un log à
base reste hors de la liste blanche des hypothèses (`isPlainAlgebra`).

Revue adverse (2026-09-29) : 38 422 paires (bases 2, 3, 4, 9, 10, ½, ¼, 0.5, e, x, y, x+1, x² ;
valeurs absolues, carrés, quotients, inverses `1/\log_{a}(b)`, bases inversées), chaque verdict
« équivalent » évalué en 121 points réels : **0 faux positif** (contre 137 sur `main`, tous des
`|\log_{b}(a)|` à base < 1 ou variable). Écarts avec `main` : 137 vrai → faux (exactement ces 137
faux positifs), 3 680 faux → vrai (tous vérifiés numériquement). Échantillon sans base (4 000 paires) :
0 écart. Seconde passe après la revue de #524 (exposants, `log_b(b^u)`) : 70 194 paires, 0 faux
positif ; 177 vrai → faux (exactement les 177 faux positifs de `main`), 4 051 faux → vrai.

**La forme : `\ln 9` et `2\ln 3`** (2026-10-04). Dans une case ordinaire, le logarithme d'une
puissance et le multiple d'un logarithme sont une seule écriture (`unifyLogPowerNotationAST`,
`cosmetic-transforms.ts`, sœur des règles du monôme fractionnaire et des angles en π) : `\ln 9` ≡
`2\ln 3`, `\ln 8` ≡ `3\ln 2`, `\ln(3^2)` ≡ `2\ln 3`, `\ln\frac{1}{2}` ≡ `-\ln 2`, `3\ln 4` ≡
`\ln 64` ≡ `6\ln 2`, `\ln\sqrt{3}` ≡ `\frac{1}{2}\ln 3` (argument entier, puissance d'entier,
inverse d'entier, racine d'entier ; coefficient entier ou fraction d'entiers). Placée après les
contraintes : `\frac{2}{4}\ln 3` reste perfectible. Exclus, jugés comme avant : `\ln 6` /
`\ln 2+\ln 3`, `\ln\frac{4}{3}` / `\ln 4-\ln 3`, `\frac{\ln 3}{2}`, `\ln e^{2}`, un produit
explicite ; une forme imposée (`requiredForm`, ex. `{ "pattern": "u*ln(v)" }`) distingue toujours.
La VALEUR de `\ln\sqrt{3}` et `\frac{1}{2}\ln 3` est reliée depuis V447 (ci-dessous). Mesure : 25 111 verdicts sur
1 711 modèles (dépôt + prod du 2026-10-04 en lecture), 0 changement réel ; 20 changements, tous
sur des modèles synthétiques `a\ln(n)` (bad_form → correct).

**La valeur : un facteur numérique sort du logarithme** (V447, phase 0 validée par David le
2026-12-31). Sur le chemin de `equivalenceForm` seul (drapeau `splitLogNumericFactors` de
`normalize.ts`), `\ln(k·u)` devient `\ln k+\ln u` pour un nombre k > 0 en facteur : entier, fraction,
racine écrite dans tous les termes, facteur commun d'une somme. Même chose pour `\log`. Deviennent
justes : `2\ln\frac{e+3}{4} ≡ 2\ln(e+3)-2\ln 4`, `\ln(2e) ≡ 1+\ln 2`, `\ln\sqrt{2} ≡ \frac{1}{2}\ln 2`,
`\ln(2x+2) ≡ \ln 2+\ln(x+1)`, `\log(100x) ≡ 2+\log x`. Le signe reste dans le logarithme :
`\ln(-2x) ≡ \ln 2+\ln(-x)`, jamais `\ln 2+\ln x` ; `\ln(-2)` reste écrit. `\ln(3x^2)` est
`\ln 3+2\ln|x|`, pas `\ln 3+2\ln x` (décision du 2026-10-08). Sous une valeur absolue aussi :
`\ln|2x| ≡ \ln 2+\ln|x|`. Dans un exposant, le logarithme n'est pas découpé : `e^{\frac{1}{2}\ln(2x)}`
deviendrait `\sqrt{2}x^{1/2}`, que rien ne relie à `\sqrt{2x}`. L'affichage n'en dépend pas : étendue
à `normalize`, la règle écrivait `x\ln x+x\ln 2-x` pour une primitive de `\ln(2x)`. Non relié :
`\ln(1+\sqrt{2})` et `-\ln(\sqrt{2}-1)`. Mesure : 29 613 verdicts sur les 379 modèles du dépôt qui
contiennent un logarithme, 4 changements, tous des réponses justes refusées à tort.

**La forme : `\frac{1}{e^a}` et `e^{-a}`** (décision de David, 2026-10-04). Dans une case
ordinaire, l'inverse d'une exponentielle et l'exponentielle d'exposant négatif sont une seule
écriture (`unifyNegativeExponentialNotationAST`, `cosmetic-transforms.ts`, placée après les
contraintes comme la règle des logarithmes) : `\frac{1}{e^2}` ≡ `e^{-2}`, `\frac{3}{e^2}` ≡
`3e^{-2}`, `-\frac{3}{e^2}` ≡ `-3e^{-2}`, `\frac{1}{e}` ≡ `e^{-1}`, `\frac{1}{e^{2x}}` ≡ `e^{-2x}`,
`\frac{1}{e^{\frac{1}{2}}}` ≡ `e^{-\frac{1}{2}}`, y compris dans une expression (`2-\frac{1}{e^3}`,
`\frac{\frac{1}{e^2}-1}{3}`). Numérateur : un nombre ; exposant : entier, fraction de nombres,
lettre ou monôme. `\exp(-2)` était déjà `e^{-2}` (`unifyEulerNotationAST`, qui ramène `\exp(u)` à la puissance de
la constante `euler()`). Exclus, jugés comme
avant : écriture développée / combinée (`\frac{e^3}{2}-\frac{1}{2}` / `\frac{e^3-1}{2}`), quotient
d'exponentielles (`\frac{e^3}{e^5}` / `e^{-2}` : un calcul non fait, deux formes), dénominateur
produit (`\frac{1}{2e^3}`), exposant somme (`\frac{1}{e^{x+1}}` / `e^{-x-1}`) ou déjà négatif ;
une forme imposée (`requiredForm`, ex. `{ "pattern": "e^u" }`) distingue toujours. Valeur et
`simplify` inchangés. ⚠️ Un énoncé qui demande « sous la forme $e^{\cdots}$ » SANS `requiredForm`
accepte désormais `\frac{1}{e^3}` (carte `exponentielle-1spe/A-02-produit` : son énoncé est devenu
« Simplifie $A$ en réduisant l'exposant », les deux écritures justes).
Mesure : 27 395 verdicts sur 1 797 modèles (dépôt + prod du 2026-10-04 en lecture + synthétiques ;
specs, attendue sur tirages, variantes `\frac{k}{e^a}` ↔ `ke^{-a}`), 30 changements, tous dans la
classe et vers `correct` : 10 synthétiques, 10 dans le dépôt (cartes C-03, B-06, A-02), 10 sur
leurs copies en brouillon en prod ; aucun modèle publié touché.

_Vérifié le 2026-12-08._

## Nombres complexes (décisions de David du 2026-10-05)

La lettre `i` est l'unité imaginaire (`normalize` : i² = −1). Depuis le 2026-10-11 (décision de
David), les quatre parseurs la lisent `complex(0, 1)`, le même nœud que `\imaginaryI` et
`\mathrm{i}` ; dans un indice (`u_i`) ou suivie d'un indice (`i_1`), elle reste une variable —
qu'aucune équivalence ne lit comme l'imaginaire (`u_i` ≢ `u_1`). Sondes sur les cartes de maths
expertes (`scripts/questions/complexes-expertes/`), corrigées point par point :

- **`\imaginaryI`** (MathLive : « ii », variante « i imaginaire » de la touche i) est la même
  notation que `i` : `2-3\imaginaryI` et `2-3i` donnent le même arbre (depuis le 2026-10-11 ;
  avant, `unifyEulerNotationAST` les ramenait à la lettre). `2-3\imaginaryI` pour `2-3i` est
  juste (avant le 2026-10-05 : « pas sous la forme demandée »). Mesure (dépôt + `REAL_TEMPLATES` + 994 modèles
  de prod en lecture + synthétiques) : 37 973 verdicts, 330 changés, tous des réponses contenant
  `\imaginaryI` (dont l'attendue recopiée du corrigé, qui l'écrit ainsi), mauvaise forme → juste,
  sur 11 brouillons ; aucun modèle publié.
- **Forme algébrique** : sur un dénominateur nombre, `\frac{1-i}{2}`, `\frac12-\frac12i` et
  `\frac{1}{2}-\frac{i}{2}` sont UNE forme (`unifyComplexAlgebraicNotationAST`, même famille que
  `\frac{x^3}{3}` / `\frac13x^3`) ; `\frac{1+i\sqrt{3}}{2}` ≡ `\frac12+\frac{\sqrt{3}}{2}i` ;
  `\frac{i\pi}{3}` ≡ `\frac{\pi}{3}i` ≡ `i\frac{\pi}{3}` (exposant d'une forme exponentielle
  compris). `\frac{2-2i}{4}` reste perfectible (`reducedFractions`), `\frac{1}{1+i}` de mauvaise
  forme (calcul non fait) ; `\frac{x+1}{2}` / `\frac{x}{2}+\frac12` inchangé (lettre autre que
  `i`). Décimal : aligné sur le réel (`0.5` pour `\frac12` est de mauvaise forme) —
  `0.5-0.5i` pour `\frac{1-i}{2}` est de mauvaise forme, juste avec l'option `acceptDecimal`
  (`isDecimalComplexLatex`). Mesure (même corpus) : 37 changés, tous de la classe : 33
  synthétiques, 2 specs de la carte A-02 (`\frac{1-i}{2}` : mauvaise forme → juste, mise à jour ;
  `\frac{5+5i}{5}` → perfectible) et leurs copies en brouillon en prod.

- **Forme exponentielle — valeur** : sur le chemin de `equivalenceForm` seul,
  `exp(a + iθ)` devient `exp(a)(cos θ + i sin θ)` quand la partie imaginaire θ est constante
  (aucune lettre que `i` ; `normal/rules/euler-formula.ts`, après `expandEulerPowers`). C'est
  une identité, vraie pour tout θ : aucun faux positif possible ; les valeurs remarquables de
  `cos`/`sin` font le reste. `2e^{i\frac{\pi}{3}}` ≡ `1+i\sqrt{3}` ≡
  `2(\cos\frac{\pi}{3}+i\sin\frac{\pi}{3})`, `e^{i\pi}` ≡ −1, `e^{1+i\pi}` ≡ −e,
  `2e^{i\frac{7\pi}{3}}` ≡ `2e^{i\frac{\pi}{3}}` ≡ `-2e^{i\frac{4\pi}{3}}`. Argument non
  remarquable : `e^{i}` ≡ `\cos 1+i\sin 1` (mêmes atomes), faux négatif sinon. `e^{ix}` (argument
  variable) n'est pas touché. Avant : réponse exponentielle juste comptée FAUSSE.
- **Forme exponentielle — forme** : exponentielle et algébrique sont deux formes. Sans
  `requiredForm`, la forme se compare à l'attendue : `2e^{i\frac{\pi}{3}}` pour `1+i\sqrt{3}` est
  « pas sous la forme demandée » (et l'inverse), comme la forme trigonométrique ; `\frac{i\pi}{3}`,
  `i\frac{\pi}{3}`, `\frac{\pi}{3}i` dans l'exposant sont une seule forme. Nouvelles formes
  exigeables (`requiredForm`, `questions/complex-forms.ts`, éditeur : « Complexe : forme
  exponentielle (re^{iθ}, r > 0) », « Complexe : forme algébrique (a + ib) ») : `exponentielle` = `re^{iθ}`, r > 0 constant, θ réel constant,
  argument LIBRE (`2e^{i\frac{7\pi}{3}}` juste pour `2e^{i\frac{\pi}{3}}`) ; refusées :
  `-2e^{i\frac{4\pi}{3}}`, forme trigonométrique ou algébrique. `algebrique` = `a+ib`
  (`\frac{1-i}{2}` compris) ; refusées : exponentielle, trigonométrique, `\frac{1}{1+i}`.
  La base `e` de `re^{iθ}` est la constante `euler()` (`isUnitExponential`) ; un `e` ailleurs
  (module ou partie réelle : `e\,e^{i\pi}`, `e+2i`) n'est pas un réel « simple »
  (`isPlainRealConstant` l'exclut, comme avant le 2026-10-10 où il était lu comme une lettre).
  Mesure (même corpus) : 37 973 verdicts, 46 changés, tous des réponses exponentielles de valeur
  juste : 42 synthétiques et 2 specs de la carte D-05 (copie de prod comprise ; faux → mauvaise
  forme, spec mise à jour) ; 2 lignes de description renommée (A-02) ; aucun modèle publié.

- **Argument modulo 2π** (option de case `angleModulo: "2pi"`, case ou `blankDefaults`,
  éditeur : « Angle juste à 2π près (un argument) ») : une réponse qui diffère de l'attendue d'un multiple
  entier NON NUL de 2π est juste (`questions/angle-modulo.ts` : multiple estimé numériquement,
  égalité `réponse = attendue + 2kπ` prouvée par l'équivalence exacte). `-\frac{7\pi}{4}`,
  `\frac{9\pi}{4}` pour `\frac{\pi}{4}` : juste ; `\frac{5\pi}{4}` : faux ; écriture jugée seule
  (`-\frac{14\pi}{8}` perfectible, `\frac{\pi}{4}+2\pi` de mauvaise forme). Câblé comme
  `openableBounds` : Zod strict et souple, générateur (case ordinaire seulement), validateur,
  barème serveur, `orderIndependent`, verdicts par case, specs. Sans l'option, rien ne change.
  Mesure (même corpus, dont 438 variantes `θ − 2π` sur des cases réelles sans l'option) :
  37 973 verdicts, 15 changés, tous synthétiques AVEC l'option ; 0 sans.

- **Ensemble fini de complexes** (case `answerKind: "intervalles"`) : une attendue `\{1+i;1-i\}`
  était « illisible » (la lecture des intervalles ne connaît que des réels). Un ensemble FINI
  dont un élément au moins contient `i` est lu élément par élément
  (`questions/intervals/complex-finite-set.ts`) : ordre libre, éléments appariés par
  équivalence de valeur (`\{1-i;1+i\}`, `\{1+\imaginaryI;1-\imaginaryI\}`,
  `\{\sqrt{2}e^{i\frac{\pi}{4}};1-i\}` justes) ; manquant, en trop ou faux : faux ; fraction
  simplifiable dans un élément : ½ (`intervalForm`). Un élément ne contient aucune variable
  (seule la base indicée `e_1` passe encore, écart connu) : `i` y est `complex(0, 1)`, `i_1` une
  variable refusée. Jamais d'intervalle complexe. Ensembles réels inchangés. Mesure (même corpus) : 37 973 verdicts, 15 changés, tous synthétiques
  (ensembles de complexes) ; 0 sur les cases intervalles réelles.

_Vérifié le 2026-12-08._

## Longueurs de segments (`AB`), en mode `capitalPairs: 'length'`

Une longueur est une inconnue dont l'identité est la **paire de points triée** : `BA` ≡ `AB`,
`BA^2=CA^2+CB^2` ≡ `AB^2=AC^2+BC^2`, `\frac{MA}{BA}=\frac{NA}{CA}` ≡
`\frac{AM}{AB}=\frac{AN}{AC}`. Une longueur n'est **pas** le produit de ses lettres :
`AB` ≢ `A\times B`. Un **nom de figure** (`ABC`) ne se calcule pas : une expression qui en contient
n'est équivalente qu'à la **même écriture** (`ABC` ≡ `ABC`, `ABC` ≢ `ACB`) ; le calcul et la
forme le refusent avec le message de `figureNameRefusal`. Sans l'option (défaut du
parseur), `AB` reste le produit `A·B`, comme avant. Journal du chantier : [longueurs-segments-progress.md](../../archive/wip/longueurs-segments-progress.md).

**Une longueur est strictement positive** (décision de David du 2026-10-12, Q-F) : sans
hypothèse déclarée, `√(AB²)` ≡ `AB`, `|AB|` ≡ `BA`, `√(9AB²)` ≡ `3AB`. Mécanisme : celui des
hypothèses de l'énoncé — `numtype` type `AB` en réel positif, et `areEquivalent` pose l'oracle
(`assumptionOracle(…, [a, b])`) dès qu'une des deux expressions mentionne une longueur ; il ne
répond que pour un nœud qui mentionne une longueur (ou une variable déclarée). Restent faux :
`|AB−CD|` ≡ `AB−CD` (signe inconnu), `|AA|` ≡ `AA` (points identiques : la longueur vaut 0, rien
n'est supposé). Une hypothèse déclarée sur `AB` (ou `BA`) **garde la priorité**, même si elle dit
moins : avec `{ AB: 'nonzero' }`, `|AB|` ≢ `AB`. Une longueur n'est plus un nœud qui coupe les
hypothèses (`segmentLength` est dans la liste blanche `isPlainAlgebra`) : une hypothèse déclarée sur
`x` s'applique aussi dans une expression qui contient une longueur — `|x|·AB` ≡ `x·AB` sous x > 0,
et la forme (`checkForm`) le lit pareil (`correct`, avant : `bad_form`). En revanche, sans
hypothèse, la comparaison de forme ne lit pas `|AB|` comme `AB` : `|AB|` pour l'attendu `AB` reste
`bad_form` (décision de David du 2026-10-12).

**Deux choix confirmés par David (2026-10-12)** :

- une hypothèse déclarée sur `AB`, ou un `domain` passé à `solve`, **remplace** la positivité par
  défaut, elle ne s'y ajoute pas : le moteur fait ce qui est écrit, sans contrainte cachée ;
- `AB² = 0` n'a **aucune solution** (`AB = 0` est exclu : deux points distincts) ; un exercice qui
  voudrait une longueur nulle déclare `AB: 'nonnegative'`.

**Hors champ** (décision de David du 2026-10-12, à rouvrir seulement sur un cas réel) : les
notations `\overline{AB}`, `\widehat{ABC}`, vecteurs, `(AB)`, `[AB]` — aucune réponse attendue en
base ne les utilise, et l'affichage passe par MathLive ; la déclaration du sens lettre par lettre
dans l'éditeur de modèle.

_Vérifié le 2026-12-08._

## Réponse « intervalles » : bornes ouvrables (option `openableBounds`)

Une case `answerKind: "intervalles"` juge l'ENSEMBLE (`questions/intervals/interval-answer.ts`) :
`]2;+\infty[` pour `[2;+\infty[` est faux, ce qui est juste pour l'ensemble de solutions d'une
inéquation. Pour un intervalle de croissance ou de convexité, la borne fermée n'est qu'une
convention : option de case `openableBounds: true` (case ou `blankDefaults` ; éditeur : « Intervalles :
une borne fermée peut être ouverte (pas pour une inéquation) »), spécification de David du 2026-10-04.

| Attendue                   | Réponse                    | Verdict                                                 |
| -------------------------- | -------------------------- | ------------------------------------------------------- |
| `[2;+\infty[`              | `]2;+\infty[`              | juste                                                   |
| `[-1;3]`                   | `]-1;3[`, `[-1;3[`         | juste                                                   |
| `]0;+\infty[`              | `[0;+\infty[`              | faux (on ne FERME jamais une borne ouverte)             |
| `[2;+\infty[`              | `]3;+\infty[`              | faux (valeur de borne)                                  |
| `]-\infty;-1]∪[1;+\infty[` | `]-\infty;-1[∪]1;+\infty[` | juste (bornes appariées une à une)                      |
| `[0;1]∪[1;2]`              | `]0;1[∪]1;2[`              | faux : l'attendue EST `[0;2]`, 1 n'en est pas une borne |
| `[0;2]`                    | `]0;1]∪[1;2[`              | ½ (morceaux contigus non réunis, `intervalForm`)        |

Appariement : sur les composantes connexes de l'ensemble attendu (rangées), même nombre
d'intervalles, mêmes valeurs de bornes, chaque borne de l'élève ouverte dès que l'attendue l'est.
ℝ et ∅ n'ont rien à ouvrir. Sans l'option, rien ne change (mesure du 2026-10-04 : 0 verdict
changé sur 1 711 modèles, dont 418 réponses « bornes ouvertes » sur des cases intervalles réelles).

_Vérifié le 2026-12-08._

### Ensemble fini : séparateur et fractions (décision de David, 2026-10-05)

La virgule est le séparateur DÉCIMAL : `\{\frac{\pi}{3},\frac{5\pi}{3}\}` reste faux, avec le message
« Sépare les solutions par un point-virgule : {a ; b}. » (les intervalles gardent « Sépare les bornes
par un point-virgule : ]2 ; 3[. »). Entre accolades sans point-virgule, une virgule est séparatrice si
elle n'est pas entre deux chiffres, ou s'il y en a plusieurs (`\{1,3,6\}`) ; une seule virgule entre
deux chiffres reste décimale (`\{0,5\}` = {0,5}), et `\{1{,}5;2\}`, `\{1,5;2\}` sont inchangés. Ce
contrôle passe avant le garde de complexité : quatre solutions séparées par des virgules donnaient
« une borne est trop longue ». Mesure (dépôt + `REAL_TEMPLATES` + prod en lecture, 1 929 modèles,
24 472 instances) : 202 verdicts changés, tous des réponses « virgule » déjà fausses dont seul le
message change ; 0 changement sur les specs et les réponses attendues.

Ensemble fini attendu, réponse faite de nombres **sans accolades** (`1`, `-3 ; 3`, `x = 2`,
`x = -3 ou x = 3`) : toujours faux, même avec les bonnes valeurs, mais avec le message « Un ensemble
de solutions s'écrit entre accolades : {-3 ; 3}. » (les valeurs de l'élève, écrites comme le message
du singleton : `1/2`, `√2`) au lieu de « Réponse illisible : écris un intervalle… » (décision de
David, 2026-10-29). Attendu intervalle, ∅ ou ℝ : message inchangé. Seul le message change : la
réponse était déjà fausse.

Une fraction simplifiable dans un ensemble fini se traite comme une borne non simplifiée :
`\{-\frac{10\pi}{12};\frac{\pi}{3}\}` pour `\{-\frac{5\pi}{6};\frac{\pi}{3}\}` vaut ½ (`unoptimal_form`,
contrainte `intervalForm` : `strict` → mauvaise forme, `off` → juste), message « La fraction peut
être simplifiée. » (la borne `]\frac{2\pi}{6};…[` garde « Simplifie les bornes (par exemple 2 plutôt
que 4/2). »). Elle était jugée juste sans réserve. Mesure (même corpus) : 154 verdicts changés,
tous des réponses « fraction doublée » dans un ensemble fini, de juste à ½ (sentinelle, 3 cartes
trigo du dépôt, 3 modèles de prod) ; 0 changement sur les specs et les réponses attendues.

Une racine carrée simplifiable aussi (décision de David, 2026-10-27, lot 2 de la 2de, x² = 12) :
`\{-\sqrt{12};\sqrt{12}\}` pour `\{-2\sqrt{3};2\sqrt{3}\}` vaut ½, message « La racine peut être
simplifiée. » ; en borne d'intervalle (`]-\infty;\sqrt{8}]`), « Simplifie les racines des bornes (par
exemple 2√3 plutôt que √12). ». Même règle que la contrainte `reducedRadicals` des cases ordinaires
(`reduceRadicalsAST` : √12 → 2√3, √4 → 2, 3√12 → 6√3) ; même réglage `intervalForm`. Mesure : specs
de toutes les cases intervalles du dépôt inchangées ; en prod, une seule attendue avec une racine
(9e1d084e, `p ± √r`, r sans facteur carré). Aussi dans un ensemble fini de complexes (`\{1+\sqrt{12}i;…\}`).
Limites connues : `\sqrt{1}` et `\sqrt{0}` restent justes (la règle part de √4) ; un point exclu
`\mathbb{R}\setminus\{\sqrt{12}\}` n'est pas contrôlé, comme `\mathbb{R}\setminus\{\frac42\}`.

_Vérifié le 2026-12-08._

### Ensemble de points faux

Deux ensembles de points de même taille (V294, David, 2026-12-26) : « Une valeur de l'ensemble est
incorrecte. », ou « La valeur de l'ensemble est incorrecte. » s'il n'y en a qu'une ; un intervalle
garde « La valeur d'une borne est incorrecte. » (`mistakeFeedback`, `interval-answer.ts`).

### Constante e dans une borne

Une borne est un **nombre**, jamais une expression en x : la lettre `e` y est **toujours** la
constante d'Euler, et `\exp(u)` s'y lit `e^{u}` (`withEulerConstant` dans
`mathAST/domain/validation/parse-student-domain.ts`). La comparaison reste **exacte**
(`compareNumericNodes`) : `\frac{1}{e}` = `e^{-1}` = `\exp(-1)`, `\frac{1}{e^2}` = `e^{-2}`,
`\sqrt{e}` = `e^{\frac12}`, `\frac{e}{2}` = `e/2`, `\exp(2)` = `e^{2}` ; `\pi` et `\ln 2`
(`\ln 4` = `2\ln 2`) se comparent de même. Le corrigé affiché d'un intervalle écrit `e`, pas
`\exponentialE` (`boundLatex`, `questions/intervals/interval-answer.ts`).

Les deux parseurs lisent `e` comme la constante ; `withEulerConstant` ne fait que lire `\exp(u)` en
`e^{u}` (`\exp(2) - e^{2}` n'est nul qu'au flottant près). Avant ce correctif (sonde du
2026-10-04), `[\frac{1}{e};+\infty[` pour `[e^{-1};+\infty[` était **faux**. Mesure (dépôt + `REAL_TEMPLATES` + 880 modèles de prod en
lecture, 1 778 modèles, 29 002 verdicts dont 608 sur une borne en e) : 0 verdict changé sur les
specs et les réponses attendues ; 57 réponses « autre écriture de e » passées de faux à juste
(46 synthétiques, 5 sur la carte C-04 de `feat/cartes-fonctions-terminale`, 6 sur deux brouillons
de prod).

_Vérifié le 2026-12-08._

## Réponse « équation » : même ensemble de points (case `answerKind: "equation"`)

`areEquivalent` compare deux équations comme deux relations : `2x-y+1=0` et `y=2x+1` ne sont pas
« la même chose » pour lui. Une case marquée `answerKind: "equation"` (géométrie repérée,
spécification de David du 2026-10-03) ne passe PAS par `areEquivalent` :
`questions/equations/equation-answer.ts` réduit P = (gauche − droite) avec `normalize` (exact :
rationnels et radicaux, aucun flottant) et exige un polynôme non constant en x et y. Réponse et
attendue sont justes si P_rép = k·P_att, k constante non nulle (produits en croix exacts) :

| Attendue            | Réponse                                           | Verdict                  |
| ------------------- | ------------------------------------------------- | ------------------------ |
| `2x-y+1=0`          | `y=2x+1`, `4x-2y+2=0`, `x-\frac12y+\frac12=0`     | juste (droite : tout k)  |
| `x=4`               | `x-4=0`, `2x=8`                                   | juste                    |
| `(x-1)^2+(y+2)^2=9` | `x^2+y^2-2x+4y-4=0`, `…=3^2`, `9=(x-1)^2+(y+2)^2` | juste (coefficient ±1)   |
| `2x^2+2y^2=8`       | `x^2+y^2=4`                                       | juste (attendue ramenée) |
| `(x-1)^2+(y+2)^2=9` | `2x^2+2y^2-4x+8y-8=0`, `-2x^2-2y^2…=0`            | ½ : \|k\| = 2 (degré 2)  |
| `2x-y+1=0`          | `2x-y+1`, `x<3`, `x=\sqrt{y}`, `a+b=0`            | faux, sans exception     |

Formes exigeables (`requiredForm`) : `reduite`, `cartesienne`, `centre-rayon`, jugées sur
l'écriture APRÈS la valeur (mauvaise forme seulement si l'équation est juste). Sans `answerKind`,
rien ne change : une équation reste comparée par `areEquivalent`.

Degré ≥ 2 (décision du 2026-10-03) : l'équation est ramenée au coefficient 1 d'un terme de
référence avant de mesurer k : x², sinon y², sinon le premier terme de plus haut degré dans
l'ordre canonique de mathAST (`xy` pour `xy=1`). La réponse est juste si ce coefficient vaut ±1
(signe libre : membres échangés, tout changé de signe), ½ sinon. L'écriture de l'attendue
(`2x^2+2y^2=8`) n'est donc jamais imposée à l'élève.

**Espace : plan et sphère** (décision de David du 2026-10-04). La lecture accepte x, y et z :
un plan (degré 1 en x, y, z) est jugé comme une droite (tout multiple non nul juste,
`2x-y+3z=4` pour `2x-y+3z-4=0`), une sphère comme un cercle (coefficient ±1 de x², sinon y²,
sinon z² ; multiple → ½). Formes exigeables : `cartesienne` (membre droit 0, message
« ax + by + cz + d = 0 »), `centre-rayon` (`(x-a)^2+(y-b)^2+(z-c)^2=r^2`, un carré par
variable, trois carrés pour une sphère). Une attendue sans z garde exactement le jugement du plan
repéré ; une réponse en z y est fausse avec « L’équation attendue est en x et y : ta réponse ne
doit pas contenir z. ». Mesure (dépôt + `REAL_TEMPLATES` + 920 modèles de prod en lecture +
synthétiques ; specs, attendue sur tirages, 7 variantes par équation : membres échangés, ×2, tout
à gauche, `+z`, `-()`, faux, sans `=`) : 31 185 verdicts, 1 241 modèles, 0 statut changé hors
synthétiques ; 212 messages ajoutés sur la variante `+z` (fausse avant comme après) des
14 modèles réels à case équation ; 168 changements synthétiques (plans et sphères :
faux → juste / ½ / mauvaise forme ; une case ORDINAIRE `requiredForm: "centre-rayon"` reçoit
désormais une sphère centre-rayon comme bien formée).

_Vérifié le 2026-12-08._

## Réponse « vecteur » : coordonnées exactes, ou colinéaire (case `answerKind: "vecteur"`)

`areEquivalent` ne lit pas un couple `(2;-3)`. Une case marquée `answerKind: "vecteur"`
(spécification de David du 2026-10-03) est jugée par `questions/vectors/vector-answer.ts` :

- écritures lues, dans UNE case : `(a;b)`, `\left(a;b\right)`, `(a\,;\,b)`, colonne
  `\begin{pmatrix}a\\b\end{pmatrix}` (le `\\ ` de MathLive compris), dimension 2 ou 3 ; un
  préfixe `\vec{u}=` / `\overrightarrow{AB}=` est ignoré ;
- coordonnées constantes (fractions, racines, π, virgule décimale `0,5`) réduites par la forme
  d'équivalence (`equivalenceForms`, ADR 0006 : identités lourdes comprises, `\sin^2 2+\cos^2 2` = 1)
  et comparées EXACTEMENT, aucun flottant : `\frac{2}{\sqrt2}` = `\sqrt2`, `1,414` ≠ `\sqrt2` ;
- la VALEUR décide du juste / faux ; un vecteur juste voit ensuite chaque coordonnée jugée comme
  une case ordinaire (2026-10-04) : `(\frac{2}{4};1)` pour `(\frac12;1)` est juste avec « La
  fraction peut être simplifiée » (`unoptimal_form`), `(0.5;1)` est de mauvaise forme, juste avec
  l'option `acceptDecimal` de la case, qui vaut pour chaque coordonnée (2026-10-29) ; en
  `colineaire`, seule l'écriture compte (fraction simplifiable), la valeur étant libre.

| `vectorMode`     | Attendue  | Réponse                                                  | Verdict                 |
| ---------------- | --------- | -------------------------------------------------------- | ----------------------- |
| `exact` (défaut) | `(2;-3)`  | `(2;-3)`, `\begin{pmatrix}2\\-3\end{pmatrix}`            | juste                   |
| `exact`          | `(2;-3)`  | `(-2;3)`, `(4;-6)`                                       | faux                    |
| `colineaire`     | `(2;-3)`  | `(-2;3)`, `(4;-6)`, `(1;-\frac32)`, `(2\sqrt2;-3\sqrt2)` | juste (tout k ≠ 0)      |
| `colineaire`     | `(2;-3)`  | `(0;0)`                                                  | faux, « vecteur nul »   |
| les deux         | `(1;2;3)` | `(1;2)`                                                  | faux, « 3 coordonnées » |
| les deux         | `(2;-3)`  | `(2,3)`, `(x;1)`, `)(`, matrice ligne                    | faux, sans exception    |

Colinéarité : tous les déterminants 2×2 a_i·e_j − a_j·e_i nuls (calcul exact), réponse non nulle.
Une attendue illisible, de dimension autre que 2 ou 3, ou nulle en mode `colineaire` fait échouer
les specs du modèle. Sans `answerKind`, rien ne change.

_Vérifié le 2026-12-08._

## Réponse « matrice » : dimensions, puis coefficients par valeur (case `answerKind: "matrice"`)

Dans une case ordinaire, une matrice est comparée au TEXTE : la même matrice tapée avec les
espaces de MathLive, `1+1` ou `\frac{4}{2}` en coefficient étaient jugés faux (sondes du
2026-10-05). Une case marquée `answerKind: "matrice"` (décision de David du 2026-10-05) est jugée
par `questions/matrices/matrix-answer.ts`, sur le modèle de la case « vecteur » :

- écritures lues : `\begin{pmatrix}…\end{pmatrix}`, `bmatrix`, `\left(\begin{matrix}…\end{matrix}\right)` ;
  `&` entre coefficients, `\\` entre lignes (espaces de MathLive, ligne vide finale ignorée) ;
  préfixe `A=`, `AB=`, `M^{2}=`, `A^{-1}=` ignoré ;
- dimensions comparées d'abord ; coefficients CONSTANTS réduits par la forme d'équivalence (même
  `isExactlyZero` que les vecteurs) et comparés
  EXACTEMENT (aucun flottant) ; puis chaque coefficient jugé comme une case ordinaire contre le
  coefficient attendu (le pire verdict l'emporte), `acceptDecimal` de la case compris ;
- facteur devant la matrice (`\frac{1}{2}\begin{pmatrix}…`, `\times`/`\cdot` toléré, `-` seul) :
  décision de David du 2026-10-06, facteur × matrice comparé à l'attendue ; juste →
  `unoptimal_form` (contrainte `form`, « Distribue le facteur dans la matrice. »), faux sinon.
  Mesure : aucune case matrice publiée (6 modèles en brouillon, prod lue le 2026-10-06).

| Attendue                 | Réponse                                                   | Verdict                                     |
| ------------------------ | --------------------------------------------------------- | ------------------------------------------- |
| `(1 2 ; 3 4)` en pmatrix | même matrice, espaces de MathLive, `bmatrix`, `A=` devant | juste                                       |
| `(2 -1 ; 0 3)`           | `\frac{4}{2}` pour 2                                      | juste, « fraction simplifiable »            |
| `(2 -1 ; 0 3)`           | `1+1` pour 2                                              | mauvaise forme (comme une case)             |
| `(1 2 ; 3 4)`            | transposée, un coefficient faux, BA au lieu d'AB          | faux                                        |
| `(1 2 ; 3 4)`            | `(1 2 0 ; 3 4 0)`, une ligne seule                        | faux, « 2 lignes et 2 colonnes »            |
| `(1 2 ; 3 4)`            | `\frac{1}{2}\begin{pmatrix}2&4\\6&8\end{pmatrix}`         | perfectible, « Distribue le facteur… »      |
| `(1 2 ; 3 4)`            | `\frac{1}{3}\begin{pmatrix}2&4\\6&8\end{pmatrix}`         | faux (facteur × matrice ≠ attendue)         |
| `(1 2 ; 3 4)`            | `5`, `(1;2)`, ligne incomplète, case vide, `x`            | faux (message selon le cas), sans exception |

Une attendue illisible, non rectangulaire, de dimension > 6 ou à coefficient non défini fait
échouer les specs du modèle. Sans `answerKind`, rien ne change.

_Vérifié le 2026-12-08._

## Réponse « primitive » / « solution-ed » : par le calcul (cases `answerKind: "primitive"` / `"solution-ed"`)

Comparer `x^3+C` à l'attendue `x^3` avec `areEquivalent` dirait « faux ». Ces deux cases
(spécification de David du 2026-10-04) sont jugées par `questions/calculus/` avec les outils de
mathAST (`parseLatexSafe`, `differentiate`, `areEquivalent` sous budget de 300 ms par
comparaison, `computeNumericValue`) — aucun calcul formel propre :

- toute lettre libre autre que la variable (défaut `x`) est une CONSTANTE (`e`, `i` et `π` n'en
  sont pas : le parseur les lit en constantes) ;
- **primitive** : juste ⇔ `areEquivalent(d(réponse)/dx, integrand)` ; avec `interval`, la réponse
  doit en plus avoir une valeur réelle finie en 5 points de chaque intervalle (6 sur ℝ ;
  constantes à 0,7) ;
- **solution-ed** : `y` ← réponse, `y'` ← sa dérivée, puis `areEquivalent(membre gauche, membre
droit)` (identité en x) ; chaque constante est remplacée par 2, −1 puis 3 et la réponse doit
  être solution les trois fois ; en mode `generale`, les trois fonctions obtenues doivent être
  deux à deux distinctes (la constante compte) ; `initial` y(x₀) = y₀ vérifiée numériquement
  (tolérance relative 10⁻⁹) ;
- la VALEUR décide du juste / faux ; une réponse juste voit ensuite son écriture jugée comme une
  case ordinaire comparée à elle-même (seules restent les contraintes d'écriture).

| Case                   | Réglage         | Réponse                    | Verdict                          |
| ---------------------- | --------------- | -------------------------- | -------------------------------- |
| primitive, f = 3x²     |                 | `x^3`, `x^3+5`, `x^3+C`    | juste                            |
| primitive, f = 3x²     |                 | `6x`                       | faux, « C'est la dérivée de f… » |
| primitive, f = 3x²     |                 | `3x^3`                     | faux                             |
| primitive, f = 3x²     |                 | `\frac{3x^3}{3}`           | ½, « La fraction peut être… »    |
| primitive, f = 1/x     | `]0;+\infty[`   | `\ln x`, `\ln\vert x\vert` | juste                            |
| primitive, f = 1/x     | `]0;+\infty[`   | `\ln(-x)`                  | faux (non définie)               |
| solution-ed, y' = 2y   | `generale`      | `Ce^{2x}`                  | juste                            |
| solution-ed, y' = 2y   | `generale`      | `5e^{2x}`                  | faux, « solution particulière… » |
| solution-ed, y' = 2y   | `une`           | `5e^{2x}`, `Ce^{2x}`       | juste                            |
| solution-ed, y' = 2y   | les deux        | `Ce^{2x}+3`                | faux                             |
| solution-ed, y' = 2y−6 | `une`, `y(0)=4` | `e^{2x}+3` / `3`           | juste / faux                     |

Limites connues : un `areEquivalent` qui ne sait pas conclure (budget dépassé) rend la réponse
fausse ; l'intervalle n'est vérifié qu'en des points d'essai (une réponse indéfinie en un point
isolé de l'intervalle passe). Sans `answerKind`, rien ne change.

_Vérifié le 2026-12-08._

## Réponse « résolution » : ligne par ligne (case `answerKind: "resolution"`)

L'élève résout une équation en écrivant les équations successives (outil 55, spécification de
David du 2026-11-28). `questions/resolution/resolution-answer.ts` juge avec le solveur de
mathAST (`solveEquation`) — aucune comparaison d'écriture entre les lignes :

- deux lignes sont équivalentes ⇔ même statut du solveur (une solution, plusieurs, aucune,
  toutes) et mêmes solutions (`areEquivalent` deux à deux) ; la première ligne est comparée à
  `equation`, chaque suivante à la précédente ;
- une ligne illisible, sans relation, avec plusieurs `=` (« une seule égalité par ligne »), avec une
  autre lettre que l'inconnue, ou que le solveur ne sait pas résoudre : marquée illisible ; au-delà
  de 20 lignes (`RESOLUTION_MAX_LINES`), rien n'est lu ;
- garde de coût, AVANT le solveur : chaque exposant est un entier écrit d'au plus 10, et le degré
  écrit de la ligne (produit : somme, puissance : multiple) ne dépasse pas 20 ; sinon illisible
  (`(x+1)^{999}=…` coûtait des secondes, `((x+1)^{10})^{10}…` épuisait la mémoire) ;
- une seule ligne fausse ou illisible → faux (même si la dernière est juste) ; le jugement
  s'arrête là, les lignes suivantes restent sans marque ;
- `minLines` compte la conclusion plus les étapes avant elle qui ne sont ni une autre conclusion
  `x = …` (recopiée) ni l'équation de l'énoncé recopiée ;
- la dernière ligne doit être `x = valeur` (x seul à gauche, pas de x à droite) ; la valeur est
  ensuite une case ordinaire, comparée au membre droit de l'attendue (`x={{s}}` → `{{s}}`) avec
  les réglages de la case (`acceptDecimal`, règles, forme exigée).

| Équation   | Lignes de l'élève         | Verdict                                           |
| ---------- | ------------------------- | ------------------------------------------------- |
| 3x − 5 = 7 | `3x=12`, `x=4`            | juste                                             |
| 3x − 5 = 7 | `x=4`                     | juste (`minLines` 1) ; faux avec `minLines` 2     |
| 3x − 5 = 7 | `3x=12`, `x=\frac{12}{3}` | ½ (fraction à simplifier)                         |
| 3x − 5 = 7 | `3x=12`, `x=8-4`          | 0, mal écrit (calcul non effectué)                |
| 3x − 5 = 7 | `x=\frac{12}{3}=4`        | faux, « écris une seule égalité par ligne »       |
| 2x = 5     | `x=2{,}5`                 | juste avec `acceptDecimal`, sinon mal écrit       |
| 3x − 5 = 7 | `3x=2`, `x=\frac{2}{3}`   | faux, « La ligne 1 n'a pas les mêmes solutions… » |
| 3x − 5 = 7 | `3x=12`                   | faux, « Termine ta résolution par « x = … ». »    |
| 3x − 5 = 7 | `0=0`                     | faux (toutes les valeurs ≠ une solution)          |
| 4/x = 5/3  | `12=5x`, `x=\frac{12}{5}` | juste                                             |

**Inéquation et produit nul** (outil 89, phase 0 du 2026-12-01). L'énoncé peut être une
**inéquation** : les lignes sont des inégalités, comparées par leurs ensembles de solutions
(`solveInequality`), la dernière s'écrit `x ⩽ valeur` (x à gauche ; `-3 ⩾ x` reçoit « Écris x à
gauche ») ; une ligne qui garde le sens alors qu'il fallait le changer (`-2x ⩾ 6` puis `x ⩾ -3`)
reçoit « en multipliant ou en divisant par un nombre négatif, on change le sens ». Ou un **produit
nul** : une ligne `x-1=0 \text{ ou } x+2=0` réunit les solutions de ses morceaux (quatre au plus),
la dernière est `x = 1 ou x = -2`, dans n'importe quel ordre ; « et » à la place de « ou » reçoit
« écris « ou » entre les solutions ».

_Vérifié le 2026-12-08._
