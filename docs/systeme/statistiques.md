---
couvre:
  - 'src/lib/statistics/**'
  - src/lib/utils/random.ts
  - 'src/lib/atelier/{center-draw,chart,classes-command,compare,desk.svelte,dot-plot,filter,simulate}.ts'
  - 'src/lib/mathAST/cli/core/{law-commands,law-lines,law-calls}.ts'
  - src/lib/components/atelier/DataView.svelte
  - src/lib/ubumark/parser/stat-chart-parser.ts
  - src/lib/ubumark/types/stat-chart.ts
  - 'src/lib/ubumark/utils/{comparison-scene,scatter-lines,stat-chart-scene}.ts'
verifie: 2026-12-08
---

# Statistiques et probabilités (`src/lib/statistics/`)

> Revérifiée en entier le 2026-12-08 (`verifie:`). Chaque section porte sa propre date (« _Vérifié le AAAA-MM-JJ._ » en fin de section). Usage dans l'atelier : [atelier.md](atelier.md)
> (§ « Liens avec `mathAST` et `statistics` ») ; syntaxe des blocs statistiques :
> [ubumark.md](ubumark.md) (genres de `stat-chart`). Cette doc ne décrit que le **calcul**.

## En clair

### Ce que ça fait

Cette partie de Chiphre est **la calculatrice des statistiques et des probabilités** du site.
Elle n'a pas d'écran à elle : elle fait les calculs que montrent l'Atelier, la calculatrice et les
graphiques des énoncés, des cours et des fiches. Tous passent par elle, si bien qu'**un même
calcul donne le même nombre partout**.

Ce qu'elle sait faire, du collège au post-bac :

- **Une série statistique** (une liste de valeurs, une liste avec effectifs, des classes
  `[a ; b[`) : effectif, moyenne, médiane, quartiles, déciles, étendue, variance, écart type,
  tableau des effectifs et des fréquences cumulées. Une liste brute peut aussi être regroupée en
  classes.
- **Un tableau croisé** : totaux, fréquences, fréquences par ligne ou par colonne.
- **Deux séries** (un nuage de points) : point moyen, droite d'ajustement, coefficient de
  corrélation, prévision ; aussi après un changement de variable (`z = ln(y)`…).
- **Les lois de probabilité** : une loi donnée par un tableau, binomiale, géométrique, uniforme,
  hypergéométrique, de Poisson, à densité (uniforme, exponentielle, normale), et celles du
  supérieur (Student, khi-deux, Fisher, gamma, bêta). Pour chacune : probabilités, espérance,
  variance, écart type, seuils (« le plus petit k tel que… »), quantiles, intervalle de
  fluctuation ; la loi de la somme de deux lois ; l'approximation d'une loi par une autre, avec
  l'écart affiché.
- **Les simulations** : tirer au hasard selon une loi, suivre la fréquence au fil des tirages,
  répéter des échantillons.
- **Les tests et les intervalles de confiance** du post-bac : proportion, moyenne, Student,
  khi-deux, avec la p-valeur.

Les nombres sont écrits **à la française** (virgule, `= 15,75` quand c'est exact, `≈ 14,44`
quand c'est arrondi), avec la valeur exacte quand elle existe : `E(X) = 7/2 = 3,5`.

<!-- capture: /aide-ecriture/blocs/statistiques compte=prof zone="article:has-text('Un dé équilibré')" -->

![Un exemple de l'Aide à l'écriture : à gauche, le bloc tapé par l'auteur (la loi d'un dé équilibré, espérance et écart type demandés) ; à droite, ce qu'il donne : le tableau de la loi, l'espérance et l'écart type calculés](images/statistiques-loi.webp)

### Comment s'en servir

On ne s'en sert jamais directement : on passe par l'un des outils qui l'appellent.

**L'élève — dans l'Atelier.** Une liste (`L = 12 ; 15 ; 9`) a dans son menu « Statistiques » et
ses diagrammes. La console, rubriques « Statistiques » et « Probabilités et simulations » de
`.aide`, fait le reste : `.stats L`, `.classes L pas 5`, `.comparer L M` (de 2 à 5 séries,
boîtes à moustaches côte à côte), `.croiser L M`, `.ajustement`, `.binomiale X 10 0,3`,
`.poisson X 3 P(X ⩽ 4)`, `.approcher X par N`, `.simuler`, `.fréquence`, `.échantillons`,
`.test`, `.confiance`. Voir [atelier.md](atelier.md).

**L'élève — dans la calculatrice.** Applications « Statistiques » (grille « Valeur | Effectif »),
« Hasard » au collège (simuler, sans jamais donner la probabilité théorique) et « Probabilités »
au lycée (binomiale, géométrique, loi donnée par un tableau). Voir
[calculatrice.md](calculatrice.md).

**Le prof — dans un énoncé, un cours ou une fiche.** Des blocs dessinent et calculent à partir des
données écrites : diagramme en barres, circulaire, histogramme, fréquences cumulées, tableau
croisé, tableau d'effectifs, loi, simulation, nuage de points, boîte à moustaches. Leur mode
d'emploi est dans « Aide à l'écriture » › « Graphiques statistiques » et « Boîte à moustaches ».
Dans une question, l'élève peut **construire** des barres ou une boîte à moustaches : la réponse
attendue est calculée ici. Une **simulation porte une graine** : les mêmes tirages sortent à
l'écran et sur le PDF.

<!-- capture: /aide-ecriture/blocs/statistiques compte=prof zone="article:has-text('La droite d’ajustement, son équation')" -->

![Un exemple de l'Aide à l'écriture : le bloc « nuage » tapé par l'auteur (années et ventes, ajustement affine, prévision en x = 7) et le nuage de points qu'il donne, avec la droite d'ajustement, le point moyen, l'équation, r et la prévision](images/statistiques-nuage.webp)

Une saisie fausse ne fait jamais planter la page : un message en français dit ce qui ne va pas et
où (« Ligne 1 : « [0 ; 10 » : écrire une classe sous la forme [a ; b[ », « La somme des
probabilités fait 7/6, pas 1. »). Chaque calcul a un plafond (10 000 valeurs, 1 000 dans
`.stats` ; B(n ; p) exacte jusqu'à n = 1 000 ; 100 000 tirages…) pour rester instantané.

### Les décisions et pourquoi

- **Les quartiles du programme de Seconde**, pas ceux des calculatrices : Q1 est la plus petite
  valeur qui atteint 25 % des effectifs cumulés, c'est toujours une valeur de la série. Sur
  `3 ; 5 ; 7 ; 8 ; 12 ; 13 ; 14 ; 18 ; 21`, Q1 = 7 (une calculatrice donne 6). La médiane est la
  médiane usuelle et ne s'appelle **jamais « Q2 »**. Au post-bac (2026-12-06), la méthode des
  calculatrices est montrée **en plus** dans `.stats`, seulement quand elle diffère, et nommée par
  sa méthode, jamais par une marque.
- **L'écart type divise par l'effectif total** (celui du programme et de la touche σₓ), tranché le
  2026-09-16. L'écart type « s » des calculatrices (division par n − 1) est donné en plus au
  post-bac.
- **Exact d'abord, arrondi une seule fois** : les probabilités et les espérances sont calculées en
  fractions (`E(X) = 7/2`, pas 3,5000000000000004), puis arrondies à l'affichage par **une seule
  règle** pour tout le site (2026-10-11).
- **Une probabilité très petite n'est jamais écrite « 0 »** : « ≈ 6,2 × 10⁻¹⁶ », ou
  « < 10⁻³⁰⁰ » ; « = 0 » seulement pour un événement impossible.
- **Une approximation affiche son écart** au lieu d'une règle du type « valable si n ⩾ 30 » : on
  voit de combien elle se trompe.
- **Un test ne conclut jamais sur le monde réel** (2026-12-06) : il donne la p-valeur et, avec un
  seuil, « on rejette H₀ » ou « on ne rejette pas H₀ », jamais « on accepte », ni « donc le
  traitement est efficace ».
- **Une simulation a une graine** : un atelier partagé montre au prof les tirages qu'a vus
  l'élève, un PDF les mêmes que l'écran.
- **Un seul endroit calcule** : l'Atelier, la calculatrice et les blocs ne refont pas leurs
  propres calculs.
- **Aucun code copié** d'un autre logiciel de statistiques, même libre : on s'en inspire et on
  réécrit. Les résultats sont vérifiés contre des références à 50 chiffres, et contre R
  (2026-12-09 : tout d'accord, sauf 42 quantiles extrêmes où R se trompe).
- **Hors champ** : modèles linéaires complets, séries temporelles, classification ; écartés :
  courbe de densité lissée, matrice de corrélations.

### Ce qu'on pourrait améliorer

- **Ce qui a été mis de côté pour plus tard** (chantier des lois post-bac, décembre 2026) : ANOVA,
  test F, test sur la pente, tests sans hypothèse de normalité et tests de normalité, test exact
  de Fisher, McNemar, puissance et taille d'échantillon, taille d'effet, loi d'un couple, lois de
  Pascal, Weibull, log-normale, Cauchy, asymétrie et aplatissement, corrélation de rang,
  rééchantillonnage, test par permutation, Bayes, diagramme quantile-quantile, **courbe des
  fréquences cumulées dans l'Atelier**, loi construite en tirant les barres, **jeux de données
  d'exemple**.
- Les lois de **Student, du khi-deux, de Fisher, gamma et bêta** ne se tirent pas au hasard dans
  l'Atelier. La **loi d'une somme** n'est donnée que pour deux lois finies et quelques familles
  (deux binomiales de même p, deux Poisson, deux normales, deux khi-deux) : ailleurs, seules
  l'espérance et la variance de la somme sont données. Une loi donnée par un tableau n'a pas
  encore d'approximation.
- Sur un **petit téléphone**, la dernière graduation d'un graphique des fréquences cumulées est
  coupée au bord droit.
- Sur un nuage de points, les points n'ont pas chacun leur forme (reporté le 2026-11-03).
- Côté code, sans effet visible : la droite d'ajustement est calculée à trois endroits, et
  quelques plafonds sont écrits deux fois.

## À quoi ça sert

**La** source de calcul des statistiques et probabilités du site : indicateurs d'une **série
statistique** (brute, à effectifs, en classes), tableau croisé, série à deux variables et
ajustement, changement de variable, lois discrètes et à densité, seuils, simulation à graine.
L'atelier, le moteur web (`.stats`, `.ajustement`, `.linreg`) et les blocs ubumark l'appellent ;
aucune seconde implémentation ailleurs. Il calcule et met en forme des **nombres et des
lignes de texte** ; les scènes (diagrammes, courbes de densité) sont construites dans
`src/lib/ubumark/utils/stat-chart-scene.ts`.

Termes ([CONTEXT.md](../../CONTEXT.md)) : **Série statistique** — toujours avec l'adjectif
(sans lui, « série » = composition de questions) ; jamais `series` dans le code pour des données.

_Vérifié le 2026-12-08._

## Carte du code

37 modules, 20 fichiers de tests. Aucun point d'entrée unique (pas de `index.ts`) : on importe
le module voulu.

| Fichier                                         | Rôle                                                                                                                                                                                                                |
| ----------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `src/lib/statistics/describe.ts`                | Série brute / à effectifs : `Summary`, tableau d'effectifs, fréquences de catégories                                                                                                                                |
| `src/lib/statistics/more-indicators.ts`         | Mode, quartiles des deux moitiés (comparaison avec certaines calculatrices), coefficient de variation : `.stats` seulement                                                                                          |
| `src/lib/statistics/classes.ts`                 | Série en classes `[a ; b[` : moyenne aux centres, médiane et quantiles interpolés                                                                                                                                   |
| `src/lib/statistics/grouping.ts`                | Regrouper une liste brute en classes (pas et début, ou bornes écrites) ; largeur de départ ronde : `.classes` et l'histogramme réglable (L3b)                                                                       |
| `src/lib/statistics/cumulative.ts`              | `reaches` / `isExactly` : comparer un cumul à un seuil (tolérance relative 1e-12)                                                                                                                                   |
| `src/lib/statistics/cross-table.ts`             | Tableau croisé : totaux, fréquences, fréquences conditionnelles                                                                                                                                                     |
| `src/lib/statistics/fit.ts`                     | `fitAffine` : moindres carrés en flottants, paires complètes (atelier)                                                                                                                                              |
| `src/lib/statistics/bivariate.ts`               | Deux variables en fractions EXACTES : point moyen, droite, r, covariance, prévisions                                                                                                                                |
| `src/lib/statistics/variable-change.ts`         | `z = ln(y)`, `t = x²`… : lecture, domaine, ajustement décimal, relation retrouvée                                                                                                                                   |
| `src/lib/statistics/fraction.ts`                | Classe `Fraction` (bigint, irréductible) : lecture d'auteur, `fromNumber`, `div`, `sqrt` exacte                                                                                                                     |
| `src/lib/statistics/exact-summary.ts`           | Les indicateurs et le tableau d'une série, en fractions (`exactSummary`), pour les valeurs pleines de `.stats`                                                                                                      |
| `src/lib/statistics/random-variable.ts`         | Variable aléatoire finie : contrôle de la loi, E, V (König-Huygens), σ                                                                                                                                              |
| `src/lib/statistics/binomial.ts`                | B(n ; p) exacte, intervalle de fluctuation, seuil                                                                                                                                                                   |
| `src/lib/statistics/geometric.ts`               | G(p) exacte : P(a ⩽ X ⩽ b), conditionnelle sans mémoire, moments, seuil                                                                                                                                             |
| `src/lib/statistics/uniform.ts`                 | U(a ; b) discrète, exacte                                                                                                                                                                                           |
| `src/lib/statistics/density.ts`                 | Lois à densité : uniforme U([a ; b]) exacte, exponentielle E(λ) et normale N(μ ; σ²)                                                                                                                                |
| `src/lib/statistics/threshold.ts`               | `findThreshold` : recherche dichotomique du seuil k, commune binomiale / géométrique                                                                                                                                |
| `src/lib/statistics/special-functions.ts`       | ln Γ, gamma et bêta incomplètes régularisées, probabilités de Poisson et binomiale « brutes » (point-selle)                                                                                                         |
| `src/lib/statistics/tails.ts`                   | Queues (`TailPair`), P(a ⩽ X ⩽ b) sans perte, quantiles des lois en flottants (continues et discrètes)                                                                                                              |
| `src/lib/statistics/poisson.ts`                 | P(λ) en flottants : P(X = k), queues, encadrement, quantile                                                                                                                                                         |
| `src/lib/statistics/student.ts`                 | T(ν), ν réel > 0 : densité, queues, encadrement, quantile                                                                                                                                                           |
| `src/lib/statistics/chi-squared.ts`             | χ²(ν), ν réel > 0 : densité, queues, encadrement, quantile                                                                                                                                                          |
| `src/lib/statistics/fisher.ts`                  | F(d₁ ; d₂), d₁, d₂ réels > 0 : densité, queues, encadrement, quantile ; la cote d'une loi bêta mise à l'échelle (L4a)                                                                                               |
| `src/lib/statistics/gamma.ts`                   | Γ(k ; λ), forme k et **intensité** λ (Γ(1 ; λ) = E(λ), Γ(ν/2 ; 1/2) = χ²(ν)) : densité, queues, encadrement, quantile (L4a)                                                                                         |
| `src/lib/statistics/beta.ts`                    | Bêta(a ; b) sur [0 ; 1] : densité, queues, encadrement, quantile cherché sur la cote x/(1 − x) ; fonctions « de la cote » reprises par Fisher (L4a)                                                                 |
| `src/lib/statistics/two-parameter-densities.ts` | Fisher, gamma, bêta derrière une seule porte (L4b) : densité, queues, quantile, support, moments exacts (E de F pour d₂ > 2, V pour d₂ > 4), lois du cours qu'elles sont aussi (`twoParameterAlias`), bords infinis |
| `src/lib/statistics/hypergeometric.ts`          | H(N ; K ; n) exacte (n tirages sans remise parmi N dont K succès, N ⩽ 1000) : P(X = k) sur le dénominateur C(N, n), tableau, E, V, refus des paramètres (L4a) ; queues en flottants (L4b-H)                         |
| `src/lib/statistics/binomial-float.ts`          | B(n ; p) en flottants pour 1000 < n ⩽ 1 000 000 : P(X = k), queues, encadrement, quantile                                                                                                                           |
| `src/lib/statistics/law-events.ts`              | Un événement d'une loi en flottants ET son contraire, chacun par ses queues ; P(A \| B), valeur absolue                                                                                                             |
| `src/lib/statistics/probability-text.ts`        | Écrire une probabilité loin du centre : « ≈ 6,2 × 10⁻¹⁶ », « < 10⁻³⁰⁰ », « ≈ 1 (l’événement contraire…) » ; `scientificNumberText` : tout nombre non nul, « 1,0 × 10⁻²² », « −2,7 × 10²² »                          |
| `src/lib/statistics/law-sum.ts`                 | Loi de X + Y (X, Y finies, indépendantes) par toutes les paires, sur dénominateurs communs (`finiteLawSum`)                                                                                                         |
| `src/lib/statistics/law-quantile.ts`            | Quantiles `P(X ⩽ ?) = p` d'une loi discrète (`PointLaw`) : flottants pour chercher, fractions pour trancher                                                                                                         |
| `src/lib/statistics/approximation.ts`           | Approcher une loi : N et P choisies (mêmes moments), B(n ; K/N) pour H (L4b-H), queues des deux lois, correction de continuité                                                                                      |
| `src/lib/statistics/quantile-text.ts`           | Les lignes de réponse d'un quantile : « P(Y ⩽ a) = 0,95 pour a ≈ 1,645 », « plus petit k tel que … »                                                                                                                |
| `src/lib/statistics/sample.ts`                  | Un échantillon pour l'inférence : n, x̄ et **s** (division par n − 1, D1) ; différences appariées                                                                                                                    |
| `src/lib/statistics/hypothesis-tests.ts`        | Tests : proportion(s), moyenne z, Student (un, deux, apparié), khi-deux ; p-valeur, valeur critique                                                                                                                 |
| `src/lib/statistics/confidence.ts`              | Intervalles de confiance d'une proportion (f ± z√(f(1 − f)/n)) et d'une moyenne (t ou z)                                                                                                                            |
| `src/lib/statistics/confidence-simulation.ts`   | Cent intervalles tirés (L2h) : `drawProportionIntervals`, `drawMeanIntervals` (Student), valeur critique calculée une fois, s'ils contiennent la vraie valeur                                                       |
| `src/lib/statistics/simulation.ts`              | Échantillonneurs (`LawSampler`) et simulations à graine                                                                                                                                                             |
| `src/lib/statistics/format.ts`                  | Mise en forme française : `= 15,75` / `≈ 14,44`, lignes d'indicateurs, E/V/σ                                                                                                                                        |
| `src/lib/statistics/rounding.ts`                | **L'arrondi d'affichage, une seule règle** : `roundExact`, `roundFraction` (exacts), `roundNumber` (flottants)                                                                                                      |
| `src/lib/statistics/read-value.ts`              | Lire `12,5`, `1/6`, `−3` (virgule décimale, vrai signe moins)                                                                                                                                                       |
| `src/lib/statistics/outcome.ts`                 | `Outcome<T>` : une valeur ou un message français situé — jamais d'exception sur une saisie                                                                                                                          |
| `src/lib/statistics/limits.ts`                  | `STATISTICS_LIMITS.maxValues` = 10 000 (plafond commun)                                                                                                                                                             |

Imports hors du module, par chemins relatifs : `RandomSource` de `src/lib/utils/random.ts`
(`simulation.ts`, `confidence-simulation.ts`) et `groupNumberText` de
`src/lib/mathAST/digit-grouping.ts` (`simulation.ts`, messages).

_Vérifié le 2026-12-08._

## Ce que le module calcule

### Séries à une variable (`describe.ts`, `classes.ts`, `cross-table.ts`)

- `summarizeList(values)` → `Outcome<Summary> | null` : effectif, moyenne, médiane, min, max,
  étendue, variance, écart type, Q1, Q3, écart interquartile, D1, D9. `describeList` en est la
  version sans message (`Summary | null`) ; le bloc ` ```boite-a-moustaches ` l'appelle pour sa
  boîte `données:` (min, `q1`, `median`, `q3`, max), sans autre calcul de quartile — l'attendu
  d'une boîte à construire avec `données:` aussi.
- `summarizeTable(values, counts)` → `Outcome<FrequencyTable> | null` : lignes triées et **fusionnées**
  par valeur (fréquence, effectif cumulé, fréquences cumulées croissante et décroissante) + le
  `Summary`. Les effectifs peuvent être des pourcentages (seules les proportions comptent).
- `categoryFrequencies(counts)` : fréquences d'une variable qualitative, dans l'ordre donné.
- `summarizeClasses(classes)` → `Outcome<ClassSummary> | null` : par classe amplitude, **densité**
  (effectif / amplitude = hauteur d'histogramme), fréquences cumulées ; moyenne aux centres,
  indice de la classe médiane, médiane estimée par interpolation linéaire.
  `estimateClassQuantile(classes, percent)` : même interpolation pour un quantile quelconque.
- `more-indicators.ts` (lois-post-bac, L3a ; D8), sur les lignes fusionnées de `summarizeTable`
  (une série à effectifs n'est jamais dépliée) : `modeOf` (toutes les valeurs ex aequo),
  `halvesQuartiles` (Q1 et Q3 par la méthode des deux moitiés, la médiane exclue si n est impair :
  celle de TI « 1-Var Stats » et de Casio réglé sur « Std » ; null pour un effectif total de 1),
  `variationCoefficient` (σ / moyenne en %, null si la moyenne n'est pas strictement positive,
  Q-L3-2). **Les quartiles de l'Atelier restent ceux du programme** : `.stats` n'écrit les deux
  moitiés qu'à côté, et seulement quand ils diffèrent. Ni la vue Données ni les blocs ne les écrivent.
- `grouping.ts` (lois-post-bac, L3b ; D6, D8) : `groupIntoClasses(values, spec)` regroupe une
  liste brute, par un pas (`{ kind: 'step', width, start? }`, la première classe au multiple du
  pas au-dessous du minimum sans `start`) ou des bornes (`{ kind: 'bounds', bounds }`). Une valeur
  sur une borne va dans la classe qui commence là ; le maximum sur la dernière borne va dans la
  dernière classe, alors **fermée** (`lastClosed`). Refus : pas nul ou négatif, bornes non
  croissantes, valeurs hors des classes (« 3 valeurs sont hors des classes : 2, 25, 31. », dix
  citées au plus), plus de 50 classes (`MAX_GROUPED_CLASSES`). Les bornes passent par
  `cleanDecimal` (12 chiffres significatifs : 0,1 × 3 = 0,3). `defaultClassWidth` : la plus petite
  largeur 1, 2 ou 5 × 10ᵏ qui donne au plus 12 classes (1 si toutes les valeurs sont égales).
- `crossTable(counts, mode)` : modes `effectifs`, `fréquences`, `fréquences par ligne`,
  `fréquences par colonne` (`CrossTableMode`) ; `null` dans une case quand le total de sa ligne
  ou colonne est nul.

_Vérifié le 2026-12-08._

### Deux variables (`fit.ts`, `bivariate.ts`, `variable-change.ts`)

Trois ajustements affines coexistent, chacun pour un usage :

| Fonction       | Arithmétique        | Rend                                                                                                                      | Utilisé par                                           |
| -------------- | ------------------- | ------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| `fitAffine`    | flottants           | a, b, **R²**, paires utilisées / ignorées                                                                                 | atelier (`desk.svelte.ts`)                            |
| `bivariateFit` | `Fraction` (exacte) | point moyen, a, b, **r** (± r² exact), covariance (division par n, écrite par `.ajustement` seulement, Q-L3-3), min/max x | bloc ` ```nuage `, atelier, `.ajustement` / `.linreg` |
| `decimalFit`   | flottants           | idem en décimal (`DecimalFit`)                                                                                            | changement de variable (ln, log, √ irrationnels)      |

- Prévisions exactes : `predictY`, `predictX` (null si pente nulle), `isInterpolation`
  (x dans l'étendue observée, bornes comprises). Leurs lignes (`exactPredictionLines`,
  `changedPredictionLines` de `scatter-lines.ts`) rendent aussi chaque prévision rangée
  (`outcomes` : valeur `Fraction` ou décimale, `null` sans valeur, interpolation, ligne), que le
  registre range dans `predictions` (V188, 2026-12-06).
- Lecture d'une valeur d'auteur : `readExactValue` (refuse `1e3`, `0x1A`, pourcentages, plus
  de 15 chiffres, dénominateur > `MAX_WRITTEN_DENOMINATOR` = 1000) et `invalidValueReason`
  (le message français). `toSafeNumber` convertit une fraction géante sans `NaN`.
- Changement de variable : `readVariableChange` reconnaît les douze formes
  (`VARIABLE_CHANGE_LIST`, z sur y, t sur x : ln, log décimal, carré, √, inverse, 1/√ — log et
  1/√ ajoutés pour le BO de Tle techno, outil 42) ; `changeDomainProblem`
  situe la valeur interdite ; `transformValue`, `squaredSign` (branche de ± √ pour un carré) ;
  `relationY`, `relationX`, `relationPole` donnent la relation retrouvée entre x et y, avec
  `'overflow'` au-delà de `MAX_COMPUTED_VALUE` (1e15) pour `relationY` et `relationX`.

_Vérifié le 2026-12-08._

### Lois (`random-variable.ts`, `binomial.ts`, `geometric.ts`, `uniform.ts`, `density.ts`)

Toutes rendent leurs moments sous la forme `RandomVariableLaw` : `expectation` et `variance` en
`Fraction`, `deviation` décimal, `exactDeviation` quand la racine tombe juste.

- **Loi finie écrite à la main** : `randomVariable(values, probabilities)` refuse valeurs en
  double, probabilité hors de [0 ; 1], somme ≠ 1 (égalité exacte en fractions).
- **Binomiale** : `binomialDistribution(n, p)` (n ⩽ `BINOMIAL_MAX_N` = 1000) garde les
  numérateurs sur le dénominateur commun bⁿ ; `binomialProbability(law, contains)`,
  `binomialMoments`, `binomialInterval(law, level)`, `binomialThreshold`.
- **Géométrique** (X ⩾ 1) : `geometricProbability(p, low, high)`, `geometricConditional`,
  `geometricMoments`, `geometricThreshold` (k ⩽ `GEOMETRIC_MAX_K` = 1000).
- **Uniforme discrète** : `uniformProbability`, `uniformMoments` (au plus `UNIFORM_MAX_VALUES`).
- **À densité** : `uniformDensityProbability` / `uniformDensityMoments` (exactes) ;
  `exponentialProbability`, `exponentialMoments`, `exponentialDensity` ; `normalCdf` (Φ),
  `normalProbability`, `normalDensity`, `normalMoments` ; quantiles `normalQuantileOf`,
  `exponentialQuantile`.
- **Poisson, Student, khi-deux, binomiale au-delà de n = 1000** (chantier
  [lois-post-bac](../archive/wip/lois-post-bac/lois-post-bac-progress.md), PR L1a, 2026-12-06) : flottants, mêmes
  quatre fonctions pour chaque loi — masse ou densité, queues (`…Tails` : P(X ⩽ x) et
  P(X > x)), encadrement (`…Probability`, `null` : pas de borne), quantile (`…Quantile`,
  `Tail` = `lower` | `upper`). Plafonds `POISSON_MAX_LAMBDA`, `STUDENT_MAX_DF`,
  `CHI_SQUARED_MAX_DF`, `BINOMIAL_FLOAT_MAX_N` (10⁶) ; les trois premiers ne sont lus par aucun
  code : le parseur du bloc borne λ et ν par sa propre constante `POST_BAC_MAX_PARAMETER` (10⁶).
  Lois discrètes : une borne non entière
  est ramenée aux entiers qu'elle encadre (P(X ⩽ 2,5) = P(X ⩽ 2), P(X ⩾ 2,5) = P(X ⩾ 3)). Au bloc
  ```loi et dans l'Atelier depuis la PR L1b (2026-12-06) : `X ~ P(λ)`, `T ~ T(ν)`,
  `K ~ χ²(ν)`, `X ~ B(n ; p)` jusqu'à n = 10⁶ — voir § Conventions, points 10 et 13.
- **Fisher, gamma, bêta** (lot 4, PR L4a pour le calcul, L4b pour le bloc et l'Atelier,
  2026-12-08) : `fisher.ts`, `gamma.ts`, `beta.ts`, servis au bloc par
  `two-parameter-densities.ts` (`TwoParameterLaw` : `first`, `second` en fractions). Au bloc
  ```loi : `F ~ F(d₁ ; d₂)`, `G ~ Γ(k ; λ)` (intensité λ, Q-L4-2), `Y ~ Bêta(a ; b)`, paramètres
  réels dans ]0 ; 10⁶] ; E, V, σ exacts, probabilités par les queues. Γ(1 ; λ) se dit
  « c’est-à-dire E(λ) », Γ(ν/2 ; 1/2) « c’est-à-dire χ²(ν) », Bêta(1 ; 1) « c’est-à-dire loi
  uniforme sur [0 ; 1] ». Une courbe qui part de l'infini (d₁ < 2, k < 1, a < 1, b < 1) est
  coupée au haut du cadre, par le bord où elle monte. Pas de tirage ni de loi d'une somme (E et
  V seulement), Q-L4-4 ; `.approcher G par N` marche (même E et même V).
- **Hypergéométrique** (lot 4, PR L4a pour le calcul, L4b-H pour le bloc et l'Atelier,
  2026-12-09) : `hypergeometric.ts`, exacte (BigInt sur C(N, n)) ; `hypergeometricTails` donne
  les queues en flottants, chacune sommée à part (approximation, curseur de F, quantiles). Au
  bloc ```loi : `X ~ H(N ; K ; n)` ou `Hypergéométrique(…)`, N, K, n entiers, K ⩽ N, n ⩽ N,
  N ⩽ 1 000 ; valeurs de max(0, n − (N − K)) à min(n, K), tableau et bâtons comme la loi
  binomiale (`LawData.hypergeometric`) ; une seule valeur possible : « X = 5 à coup sûr » dans
  le titre. Loi finie à part entière : somme `S = X + Y`, tirages (`.confiance X`,
  `.échantillons X`), `.test adéquation ; L ; X`. Approchée par B(n ; K/N) (`approximation: B`,
  `chooseBinomial`, Q-L4-3 (a)) : bâtons hachurés de 0 à n, et la condition usuelle n ⩽ N/10
  rappelée dans l'annonce, « non remplie » quand elle ne l'est pas ; N et P l'approchent aussi.
  Exception à la règle « un événement impossible ou certain n'a pas d'approximation » (David,
  2026-12-09, L4b-H-bis) : sous H approchée par B seulement, P(X ⩽ 2) = 0 de H(10 ; 8 ; 5) garde
  sa ligne « avec B(5 ; 0,8) : ≈ 0,058 », sauf si B le dit impossible (ou certain) aussi.
- **Somme de deux lois finies** (`law-sum.ts`, PR L1e, 2026-12-06) : `finiteLawSum(x, y,
maxValues)` additionne chaque paire de valeurs, garde les numérateurs sur un dénominateur commun
  et ne réduit qu'une fois par valeur de S ; au-delà de `maxValues` valeurs distinctes, il rend
  leur nombre (compté avant tout calcul pour des valeurs entières). `randomVariable` réduit lui
  aussi une seule fois, par `Fraction.sum` (B(500 ; 0,3) + B(499 ; 0,5) : 2,2 s → 0,34 s, non
  vérifié le 2026-12-08). Les familles (B + B, P + P…) sont reconnues plus haut, dans
  `ubumark/utils/law-sum.ts`.

_Vérifié le 2026-12-08._

### Seuils (`threshold.ts`)

`findThreshold(last, open, probability, event, comparison, alpha)` cherche le k qui vérifie
« P(X ⋄ k) ⩽ α » ou « ⩾ α ». Le sens (plus petit ou plus grand k) se déduit de la monotonie
de l'événement : décroissante pour `>` / `⩾`, croissante pour `<` / `⩽`. Recherche
dichotomique, comparaisons en entiers (`atMost`, `atLeast`). `open` (géométrique : le support
continue après 1000) rend `beyond: true` au lieu d'annoncer un faux « plus grand k ».

_Vérifié le 2026-12-08._

### Simulation et échantillonnage (`simulation.ts`)

- Échantillonneurs `LawSampler` (un tirage + la loi) : `discreteSampler` (probabilités
  cumulées), et par **inversion** `geometricSampler`, `uniformSampler`, `uniformDensitySampler`,
  `exponentialSampler`, `normalSampler` (μ + σ·Φ⁻¹(u), u = 0 ramené au plus petit flottant
  positif ; D7, décision de David du 2026-10-11). Dans un bloc ` ```simulation `, `Y ~ N(μ ; σ²)`
  se tire en histogramme sur **μ ± 3σ**, les deux classes du bord prenant ce qui dépasse (mention
  des deux bords sous le graphique), courbe de ` ```loi ` superposée ; modes `moyenne` et
  `échantillons` comme les autres lois. Tests : `statistics/__tests__/simulation-normale.test.ts`,
  `ubumark/__tests__/stat-chart/simulation-laws.test.ts`.
- `simulateCounts` (effectifs par valeur), `simulateDraws` (tirages bruts),
  `simulateRunningMean` / `simulateLawRunningMean` (loi des grands nombres ; la scène
  `MeanScene` de `stat-chart-scene.ts` a une droite y = E(X) **facultative** : absente pour la
  fréquence observée de l'application Hasard de la calculatrice, qui n'affiche aucune
  probabilité théorique, [calculatrice.md](calculatrice.md)),
  `simulateSamples` / `simulateLawSamples` (N échantillons de taille n, nombre de moyennes à
  au plus 2σ/√n de μ ; leur boucle, `drawSampleMeans`, sert aussi la loi retenue d'une variable
  et le curseur n du théorème central limite, L3g ; `checkSampleCounts` dit les bornes). Bornes : `SIMULATION_LIMITS` (100 000 tirages, 10 000 pour la moyenne
  courante, 1 000 × 1 000 pour les échantillons). Les nombres des messages sont groupés par
  trois dès 5 chiffres (`100 000`, mais `1000`, règle du BIPM, `mathAST/digit-grouping.ts`).
- Le hasard vient d'une `RandomSource` : avec une graine (`createRandomSource(seed)`), les
  mêmes tirages à chaque fois (un atelier partagé montre ce qu'a vu l'élève).

_Vérifié le 2026-12-08._

### Lecture et mise en forme (`read-value.ts`, `fraction.ts`, `format.ts`)

- `readNumber` : virgule décimale ; `readListValue` : en plus fractions d'entiers, `−`, et la
  virgule MathLive `{,}` (elle lit aussi les fractions des cinq valeurs d'une boîte à moustaches,
  comme celles de `données:`, écart L90). `Fraction.parse` : `1/6`, `0,25`, `25 %` ; `Fraction.fromNumber` :
  fractions continues, dénominateur ⩽ 10 000, à 10⁻⁹ près (null pour π). `Fraction.parse`
  plafonne une saisie à 15 chiffres ; `Fraction.parseComputed` relit sans plafond un nombre que le
  code a écrit (la loi d'une somme), jamais une saisie. `Fraction.sum` : une somme réduite une
  seule fois.
- `formatSummary` (13 lignes, ordre du programme), `formatApproxValue`, `formatLawApproxValue`
  (deux chiffres significatifs sous 0,01), `formatStatNumber`, `formatFraction`,
  `formatLawIndicators` (`E(X) = 7/2 = 3,5`, `V(X) = 35/12 ≈ 2,92`). `StatLocale` : `fr` | `en`.
  `StatWriting` = `StatLocale` | `'internal'` : phrases françaises, nombres au point, espace des
  milliers gardée (`G(2000 ; 40 000.167)`). C'est l'écriture du registre des commandes (`.stats`,
  `.linreg`, [ADR 0046](../adr/0046-registre-en-langue-interne-une-porte-traduit.md)), que la porte
  rend à la virgule ; les blocs et la vue Données écrivent dans la langue du document. `formatSummary`,
  `formatStatNumber`, `formatApproxValue` et les fonctions de `scatter-lines.ts` la reçoivent
  (`writingLocale` : la langue des phrases ; `withDecimalMark` : le séparateur).

_Vérifié le 2026-12-08._

## Conventions mathématiques non évidentes

1. **Variance de population** (division par l'effectif total, pas n − 1) : celle du programme
   et de la touche σₓ — tranché par David le 2026-09-16 (en tête de `describe.ts`).
2. **Quartiles et déciles du programme de 2de**, pas ceux des calculatrices : Q1 = plus petite
   valeur dont la fréquence cumulée atteint 25 % (rang ⌈n/4⌉ en série brute). Sur
   `3 ; 5 ; 7 ; 8 ; 12 ; 13 ; 14 ; 18 ; 21` : Q1 = 7 (calculatrice : 6), Q3 = 14. Q1 et Q3 sont
   toujours des valeurs de la série ; la **médiane** est usuelle (moyenne des deux valeurs
   centrales si l'effectif total est atteint pile) et n'est **jamais appelée « Q2 »** : sur
   `1 ; 2 ; 3 ; 4`, médiane 2,5 mais Q1 = 1, Q3 = 3. Testé :
   `src/lib/statistics/__tests__/summary.test.ts` (A).
3. **Séries à effectifs** : mêmes définitions via les fréquences cumulées ; une valeur
   d'effectif nul reste dans le tableau mais hors des indicateurs (même hors de la variance :
   `0 × ∞` donnerait `NaN`). Pourcentages flottants (33,8 + 15,8 + 0,4) : `cumulative.ts`
   compare avec une tolérance **relative** à l'effectif total.
4. **Classes** `[a ; b[` contiguës, répartition supposée uniforme ; la médiane et les
   quantiles de classes sont des **estimations** — à ne pas confondre avec ceux d'une série
   brute.
5. **Série constante** : variance forcée à 0 (la moyenne flottante de `0,1 ; 0,1 ; 0,1` n'est
   pas 0,1) ; dans `fitAffine` et `decimalFit`, on teste les **valeurs** égales, pas une
   variance flottante nulle ; R² = 1 si toutes les ordonnées sont égales.
6. **`fitAffine` n'utilise que les paires complètes** (liste plus longue : valeurs ignorées,
   comptées dans `ignored`) ; `bivariateFit` suppose des longueurs égales (contrôlées par
   l'appelant). L'atelier lui passe déjà des séries appariées par ligne de la grille
   (`src/lib/atelier/pairs.ts`, décision P1) : ce sont les lignes incomplètes qu'il compte.
7. **Exact d'abord, arrondi une seule fois** : probabilités et moments en `Fraction` / `bigint`
   (E(X) = 7/2, pas 3,5000000000000004). r est irrationnel en général : décimal, mais r² exact
   dit si r = ±1. Exponentielle, normale, changement de variable : flottants.
8. **Arrondis d'affichage : une seule règle** (`rounding.ts`, écart V6 corrigé le 2026-10-11) :
   demi vers le haut sur la valeur absolue (−0,125 → −0,13), calculé **en entiers**, sans
   « −0,00 ». `roundExact` / `roundFraction` pour les fractions exactes ; `roundNumber` pour les
   flottants, lus d'abord comme le décimal qu'ils écrivent (12 chiffres : 1,005 → 1,01, là où
   `Math.round(1,005 × 100)` donnait 1). `formatApproxValue` (`=` si exact à 2 décimales, `≈`
   sinon), `formatLawApproxValue`, E et V d'une loi et les moyennes simulées au millième passent
   par elle. Test : `src/lib/statistics/__tests__/arrondi-unique.test.ts`.
9. **Loi normale** : Φ par série puis fraction continue de Laplace (pas de table), précision
   relative des queues (Φ(−8) ≈ 6,2 × 10⁻¹⁶) ; une seule borne → la queue directement.
   Φ⁻¹ (`normalQuantile`, tirages et quantiles) : approximation rationnelle d'Acklam affinée par
   un pas de Halley sur Φ (≈ 10⁻¹⁵), pas sauté seulement quand la densité sous-déborde
   (|z| > 38,5).
10. **Probabilités loin du centre** (PR L1b, phase 0 § 3, Q-L1-4) : lois normale, de Student,
    du khi-deux, de Poisson, binomiale. Chaque événement se calcule avec son contraire, chacun par
    ses queues (`eventProbability` de `law-events.ts`, `TailLaw` = les queues et le support) ;
    `floatProbabilityText` écrit « ≈ 0,00029 » (deux chiffres significatifs dès que l'arrondi
    donnerait 0), « ≈ 6,2 × 10⁻¹⁶ » sous 10⁻⁴, « < 10⁻³⁰⁰ » sous les flottants (jamais « = 0 »
    pour un événement possible), « ≈ 1 (l’événement contraire a une probabilité ≈ …) » au lieu de
    « ≈ 1,000 » ; « = 0 » et « = 1 » seulement hors du support. Binomiale exacte (n ⩽ 1000) :
    `exactExtremeProbabilityText`, même écriture tirée de la fraction, sans limite de taille
    (« ≈ 9,3 × 10⁻³⁰² »). Lois géométrique, uniforme, exponentielle : inchangées. Les cases du
    tableau d'une loi gardent l'arrondi ordinaire (« 0,000 »).
11. **Intervalle de fluctuation binomial** (`binomialInterval`) : le plus petit [a ; b] tel que
    P(X < a) ⩽ α/2 et P(X > b) ⩽ α/2 — le programme n'impose pas de méthode, celle-ci est
    écrite sous le résultat par le bloc.
12. **Simulation** : une valeur de probabilité nulle n'est jamais tirée ; une moyenne pile sur
    la marge 2σ/√n compte dedans (tolérance 1e-9).
13. **Lois en flottants, précision relative jusque dans les queues** (`special-functions.ts`,
    `tails.ts`) : chaque queue est calculée directement quand elle est petite, jamais
    « 1 − l'autre » (P(T > 100) pour T(5) juste à 10 chiffres) ; P(X = k) par le point-selle de
    Loader (erreur de Stirling δ et déviance bd0), pas par une différence de ln Γ qui perdrait
    ~ 10⁻⁹ pour n = 10⁶ ; P(a ⩽ X ⩽ b) par la différence de deux queues du même côté quand les
    deux bornes sont dans la même moitié de la loi, sinon 1 moins les deux queues extérieures
    (`betweenTails`). Gamma et
    bêta incomplètes : série, ou fraction continue de DLMF 8.9.2 et 8.17.22 évaluée par un seul
    algorithme de Lentz modifié (Thompson et Barnett, 1986). Réécrit depuis les formules, aucun
    code repris (décision de David du 2026-12-06). Limite connue : χ² à ν < 10⁻³, la queue haute
    sous x < ν + 2 (x/2 < ν/2 + 1 pour la gamma) vient de 1 − P (écart relatif ~ 10⁻⁹ pour
    ν = 10⁻⁶), hors des usages scolaires.
14. **Quantiles** (`tails.ts`) : loi à densité, x tel que P(X ⩽ x) = p (`lower`) ou
    P(X > x) = p (`upper`), Newton sur ln(queue) dans un encadrement, sur ln x pour un support
    [0 ; +∞[ (χ² près de 0) ; loi discrète, le plus petit k tel que P(X ⩽ k) ⩾ p ou
    P(X > k) ⩽ p (la règle de `seuil:`). p hors de ]0 ; 1[ : `RangeError` (l'appelant l'a déjà
    refusé à l'élève). Loi à densité : p > ½ se pose par l'autre queue avec 1 − p (sinon
    jusqu'à 7 chiffres perdus pour p = 1 − 10⁻¹⁴) ; un quantile hors des flottants (χ²(1) à
    p = 10⁻²⁰⁰ : x ≈ 10⁻⁴⁰⁰ ; T(0,5) à p = 10⁻²⁰⁰ : t ≈ 10³⁹⁹) rend le flottant le plus proche,
    0 ou ±∞, jamais une valeur fausse : à l'affichage de dire « < 10⁻³⁰⁰ » ou « > 10³⁰⁰ ».
15. **Quantiles demandés par l'élève** (`P(X ⩽ ?) = 0,95`, PR L1c, 2026-12-06, phase 0 § 2,
    Q-L1-3) : `law-quantile.ts` pour les lois discrètes (binomiale exacte ou en flottants,
    géométrique, Poisson, uniforme, loi donnée par un tableau). Règles : `⩽` → le plus petit k
    tel que P(X ⩽ k) ⩾ p ; `<` → P(X < k) ⩾ p ; `>` → P(X > k) ⩽ p ; `⩾` → P(X ⩾ k) ⩽ p ;
    deux « ? » → la règle de `intervalle:` (a le plus grand avec P(X < a) ⩽ α/2, b le plus petit
    avec P(X > b) ⩽ α/2) ; écrits avec `<`, a et b sont décalés d'un cran vers l'extérieur
    (a − 1 et b + 1, point d'avant et d'après pour un tableau, une unité plus loin hors du
    tableau) pour que P(a < X < b) soit vrai. k hors du support (B(2 ; 0,5), `P(X ⩾ ?) = 0,2`)
    → « aucune valeur de X ne vérifie … », comme pour un tableau. La recherche part des
    flottants, les fractions exactes tranchent (« = » quand la valeur est atteinte pile) ;
    p > ½ en flottants se compare par le contraire (P(X > k) ⩽ 1 − p), sans quoi p = 1 − 10⁻¹⁴
    décalait k. Loi à densité : le quantile de `tails.ts` (point
    14), forme exacte quand elle existe (μ pour p = ½, `ln(20)/0,5` pour l'exponentielle,
    fraction pour l'uniforme). `quantile-text.ts` écrit la réponse avec assez de décimales pour
    qu'aucune probabilité voisine ne s'écrive comme p (au plus 15), puis en écriture
    scientifique du côté petit (la probabilité, ou son contraire face à 1 − p) à assez de
    chiffres significatifs ; p a au plus 15 chiffres (refus qui le dit). `pointThreshold` : le
    `seuil:` de la binomiale au-delà de n = 1000, même recherche que `findThreshold`.
16. **Approximations annoncées** (`approximation: N`, `.approcher X par N`, PR L1d, 2026-12-06,
    phase 0 § 4, Q-L1-5 (a)) : `approximation.ts`. N : la loi normale de même espérance et même
    variance (refusée pour une loi déjà normale, T(ν) avec ν ⩽ 2, F(d₁ ; d₂) avec d₂ ⩽ 4, une loi d'une seule valeur) ;
    P : la loi de Poisson de même espérance (lois à valeurs entières seulement, espérance > 0).
    B (PR L4b-H) : B(n ; K/N) pour H(N ; K ; n) seulement, les mêmes tirages avec remise, la
    condition n ⩽ N/10 dite ; la binomiale qui approche se dessine en bâtons hachurés, comme P.
    Pas de règle « valable si n ⩾ 30 » : l'écart est affiché, à deux chiffres significatifs, lu
    sur les événements contraires quand la probabilité dépasse ½ (P(X ⩽ 60) pour B(100 ; 0,3) :
    1,4 × 10⁻¹⁰ contre 2,9 × 10⁻¹¹, sans soustraction à 1). D'une loi à valeurs entières vers
    une loi à densité, l'événement est relu en bornes entières (P(X < 25) est P(X ⩽ 24)), puis
    sans et avec la correction de continuité (`continuousEvent`, ±0,5 ; une borne au bord du
    support disparaît : P(X ⩽ 25) → P(Y ⩽ 25,5) ; le contraire de [l ; h] est celui de
    [l − 1 + d ; h + 1 − d]). La probabilité exacte de l'écart est recalculée en flottants par
    les queues de la loi (`sourceTailLaw`) ; la ligne exacte reste celle de la loi. La loi
    donnée par un tableau n'a pas encore d'approximation (refus). Dessin coupé à μ ± 4σ ou
    absent (plus de 60 valeurs) : une mention dessous le dit, avec la probabilité des valeurs
    non représentées (L1d-bis ; détail dans [ubumark.md](ubumark.md)).
17. **Tests d'hypothèse et intervalles de confiance** (PR L2a, 2026-12-07, phase 0 du lot 2,
    `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot2.md`) : `hypothesis-tests.ts` calcule la statistique, sa loi
    sous H₀ (`NullLaw` : N(0 ; 1), T(ν), χ²(ν)), la p-valeur (`pValueOf`, par les queues précises du
    lot 1 : bilatérale = 2 × P(S > |s|), jamais 1 − l'autre queue) et la valeur critique d'un seuil
    (`criticalValue`) ; **il ne conclut jamais** (D2 : la phrase « on rejette H₀ » est à l'appelant).
    H₁ = `Alternative` (`two-sided`, `greater`, `less`) ; le khi-deux est à droite seulement.
    Deux proportions : proportion commune ; deux moyennes : **Welch par défaut** (ν de
    Welch-Satterthwaite, non entier), variance commune sur demande (Q-L2-2) ; apparié : Student sur
    les différences. Une proportion : test z **et** p-valeur exacte binomiale à côté (Q-L2-3 ;
    bilatérale = somme des P(X = j) ⩽ P(X = k) à 10⁻⁷ près en relatif, convention de R et de SciPy, queue du côté de k plus
    queue opposée trouvée par dichotomie), conditions rappelées (n ⩾ 30, n p₀ ⩾ 5, n(1 − p₀) ⩾ 5)
    sans refuser. Khi-deux : tableau observé / attendu / contributions, cases attendues < 5
    signalées (`smallExpected`), jamais regroupées en silence (Q-L2-4). Intervalles
    (`confidence.ts`) : proportion f ± z √(f(1 − f)/n), bornes ramenées dans [0 ; 1] (`clamped`,
    Q-L2-5) ; moyenne x̄ ± t s/√n (T(n − 1)) ou x̄ ± z σ/√n. **Branchés à l'Atelier** par `.confiance` (PR L2g,
    `atelier/confidence-command.ts`, syntaxe dans `atelier-syntaxe.md`) : bornes arrondies vers
    l'extérieur, lecture sur les intervalles, jamais sur p. Cent intervalles (PR L2h,
    `confidence-simulation.ts`) : `count` échantillons tirés à graine (10 à 1000, n ⩽ 1000), un
    tirage du hasard par épreuve de Bernoulli ou par valeur d'une loi (inversion,
    `atelier/law-draw.ts`) ; un échantillon sans dispersion donne un intervalle réduit à un point. **s** (`sample.ts`) en deux passes
    corrigées (juste pour 10⁹ + 0,1 ; 10⁹ + 0,2…). Welch : erreur-type et ν calculés sur des rapports à la plus grande
    valeur (`Math.hypot`, poids w₁ et w₂), aucun carré qui déborde ou s'annule pour s = 10⁻²⁰⁰ ou 10¹⁵⁵.
    Résumé impossible (moyenne ou s non fini, s < 0, valeur non finie) : `RangeError`, jamais le
    message « s = 0 ». Paramètre impossible (p₀ hors de ]0 ; 1[,
    58 sur 40, seuil, niveau) : `RangeError` ; données qui rendent la statistique indéfinie
    (s = 0, aucune réussite des deux côtés, ligne vide d'un tableau croisé) : `Outcome` en échec,
    message en français. **Branché à l'Atelier** par `.test` (PR L2b, `atelier/test-command.ts`) :
    une proportion, deux proportions, une moyenne à σ connu, puis Student (un échantillon, deux
    échantillons, apparié ; PR L2c) et le khi-deux (ci-dessous) ; la phrase de décision (« on rejette
    H₀ », « on ne rejette pas H₀ », jamais « on accepte ») ou, sans seuil, une lecture de la
    p-valeur ; une proportion aux conditions non remplies : avertissement en tête, p-valeur de z
    dite « approximation peu fiable ici », et **la p-valeur exacte décide seule** (lecture ou
    « p exacte ≈ … : on (ne) rejette (pas) H₀ », sans région de rejet en z ; David, 2026-12-07). **Le dessin du test** (PR L2d,
    `ubumark/utils/test-scene.ts`, scène `densite` avec `test`) : la loi sous H₀ (N(0 ; 1), T(ν),
    χ²(ν)), la valeur observée en trait plein, l'aire de la p-valeur coloriée (couleur d'accent), avec
    un seuil la région de rejet hachurée légèrement et ses bornes en pointillé ; le cadre de la loi du
    lot 1, étiré jusqu'à 1,5 fois pour montrer une valeur, au-delà une flèche au bord (« t = 40 → »).
    Pas de curseur (Q-L2-6) : « Ouvrir la loi » écrit `.student T 29 P(|T| ⩾ 2,2)` (ν de Welch à deux
    décimales), avec ses poignées. Quand la p-valeur exacte décide (proportion aux conditions non
    remplies, PR L2d-bis, Q-L2d-1) : les bâtons de B(n ; p₀) (`buildExactBinomialTestScene`, scène
    `barres` avec `test`), ceux de la p-valeur exacte en couleur, les autres en gris, la flèche
    « k = 3 » sur la valeur observée, la légende « p-valeur exacte ≈ 0,445 : P(X ⩽ 0) + P(X ⩾ 3) » ;
    les valeurs comptées viennent de `exactBinomialRegion` (`hypothesis-tests.ts`, X ⩽ `below` ou
    X ⩾ `above`, dont `exactBinomialPValue` fait la somme). Fenêtre comme au lot 1 (L1d-bis) :
    E ± 4σ, étendue jusqu'à la valeur observée si le tout tient en 60 bâtons, côtés coupés dits
    sous le dessin ; « Ouvrir la loi » écrit `.binomiale X 20 0,1 P(X ⩾ 3) ; P(X ⩽ 0)`, le morceau
    de la valeur observée d'abord (la loi ouverte ne colorie que le premier événement). **Khi-deux**
    (PR L2e, `atelier/chi-squared-test.ts`) : `.test adéquation ; O ; 1/4 ; 1/2 ; 1/4` (effectifs
    observés, une probabilité par classe), `.test adéquation ; L ; X` (les valeurs de L rangées dans
    celles de la loi retenue de X : tableau, uniforme, binomiale, géométrique, Poisson ; la dernière
    classe réunit les valeurs d'au-delà de la plus grande observée, « 4 et plus » ; classes de
    probabilité nulle et non observées retirées), `.test indépendance ; L ; M` (le tableau croisé de
    `.croiser`, `crossCounts`) ; calcul `goodnessOfFitTest` / `independenceTest` (L2a). Effectif
    attendu < 5 : le test se fait, l'avertissement en tête nomme les effectifs (Q-L2-4). Sous la
    réponse, le tableau observé / attendu / contributions, puis le dessin de χ²(ν) ; « Ouvrir la
    loi » écrit `.khideux K 2 P(K ⩾ 3,04)`. **Mosaïque** (PR L2f, Q-L2-7) : sous `.croiser L M`, le
    bouton « Mosaïque » ; sous `.test indépendance`, d'office après le dessin de χ²(ν). Une colonne
    par modalité de M, de largeur proportionnelle à son effectif, découpée selon les fréquences
    conditionnelles de L (`mosaic-scene.ts`). **s dans `.stats`** (PR L2b, Q-L2-8) : la ligne « Écart type σ ≈ …
    (division par n) » est suivie de « Écart type d'échantillon s ≈ … (division par n − 1) »
    (`withSampleDeviation`, `web-repl-engine.ts`) ; la vue Données et les blocs gardent σ seul
    (`formatSummary` inchangé) ; ce s est recalculé là de la variance (√(V × n/(n − 1))), pas
    par `sample.ts`. **Indicateurs de D8** (PR L3a, phase 0 du lot 3 § 1 et § 2 ;
    `withMoreIndicators`, `web-repl-engine.ts`) : dans `.stats`, « Mode : 15 (3 fois) » après la
    médiane (ex aequo nommés jusqu'à 5, « (effectif 8) » pour une série à effectifs, « aucune
    valeur ne revient »), « (méthode des deux moitiés, celle de certaines calculatrices : Q1 = … ;
    Q3 = …) » après Q3 quand ils diffèrent du programme, « Coefficient de variation ≈ 26,67 %
    (σ / moyenne) » en dernier (espace insécable avant %) ; dans `.ajustement` / `.linreg`, sans
    changement de variable, « Covariance cov(x ; y) = … (division par n) » après r. Le bloc
    ` ```nuage `, la vue Données et l'action « Ajustement affine » ne changent pas (Q-L3-3).
    **Nuage aux points qu'on déplace** (PR L3e, phase 0 du lot 3 § 6, Q-L3-5 (a)) : sans
    changement de variable et jusqu'à 50 points, le moteur rend les valeurs lues (`cloud`) et
    l'Atelier dessine le nuage sous la ligne (`atelier/scatter-drag.ts`, dessin de départ par le
    parseur du bloc ` ```nuage `, axes nommés comme les listes de `.ajustement L : M`). Un point
    glissé (souris, doigt, flèches du clavier) est aimanté à la précision des données, jamais plus
    fin qu'un dixième de graduation arrondi à une puissance de dix, et reste dans le cadre ; la
    droite (coupée au cadre), G et r se recalculent en fractions exactes (`bivariateFit`), mêmes
    textes que le bloc. Abscisses toutes égales : « Les abscisses sont toutes égales : pas de
    droite des moindres carrés. », les points restent. La ligne et les listes ne changent pas :
    « Revenir » remet les points, « Écrire » ajoute `.ajustement` avec les valeurs du dessin et les
    prévisions de la ligne. `pnpm math` garde le texte seul.
    **Carrés des écarts et droite à la main** (PR L3f, § 6, Q-L3-6 (a)) : deux boutons sous le
    dessin. « Carrés des écarts » dessine, pour chaque point, le carré dont le côté est l'écart
    vertical à la droite (à droite du point, à gauche s'il sortirait du cadre ; coupé au cadre) et
    écrit « Somme des carrés des écarts : S ≈ … », exacte en fractions. « Droite à la main » pose
    une droite horizontale à la hauteur de G, à deux poignées aux abscisses fixes (à un cinquième
    du cadre de chaque bord), qu'on monte ou descend, aimantées comme les points ; s'écrivent « Ta
    droite : y = … », sa somme, puis celle des moindres carrés « (la plus petite) » (« : ta droite
    est celle-ci » si elles sont égales). Les carrés dessinés sont alors ceux de la droite à la
    main. Abscisses toutes égales : ni carré ni somme des moindres carrés, la droite à la main
    garde les siens. « Écrire » n'écrit que les points.
    **Clavier du nuage** (décidé le 2026-12-08, PR L3f) : un seul arrêt de Tab pour tout le
    nuage ; flèches pour déplacer (Maj : dix crans), Tab / Maj + Tab d'un point à l'autre puis aux
    deux poignées, en boucle ; Échap rend la main (le Tab suivant sort, un second Échap remonte à
    la console) ; la zone lue (`aria-live`) dit le point, la droite, G et r une demi-seconde après
    le dernier cran (`SPOKEN_DELAY_MS`), le texte visible n'est pas relu à chaque cran.
    **Regrouper en classes** (PR L3b, phase 0 du lot 3 § 3, Q-L3-1 (a)) : `.classes`
    (`atelier/classes-command.ts`, syntaxe dans [atelier-syntaxe.md](atelier-syntaxe.md)) et
    l'action « Histogramme » de la carte d'une liste de nombres (vue Données,
    `components/atelier/ListHistogram.svelte`). Le dessin passe par le parseur du bloc
    ` ```histogramme ` ; au-delà de ses 20 classes, des classes de même largeur gardent leur dessin
    (le bloc est lu sur ses 20 premières, puis reçoit toutes les classes), et `boundTicks`
    (`stat-chart-scene.ts`) n'écrit qu'une étiquette de borne sur `stride` (11 au plus). Le bloc,
    à 20 classes au plus, ne change pas. Classes inégales au-delà de 20 : le tableau, et
    « Histogramme impossible : … » à la place du dessin.
    **Diagramme en points** (PR L3c, phase 0 du lot 3 § 4, Q-L3-4 (a)) : l'action « Diagramme en
    points » de la carte d'une liste de nombres (vue Données) dessine un point par individu, empilé
    au-dessus de sa valeur EXACTE (12,1 et 12,15 restent deux colonnes), sur un axe à pas rond
    (1, 2 ou 5 × 10ᵏ) ; moyenne (▲) et médiane du programme (△) sous l'axe, nommées dans une
    légende. Calcul dans `atelier/dot-plot.ts` (`dotPlotOf`, `listDotPlot`), dessin SVG propre
    dans `components/atelier/ListDotPlot.svelte` (aucun bloc de document). Au-delà de 100
    individus ou de 40 valeurs distinctes (`DOT_PLOT_LIMITS`) : refus, « Prends l'histogramme. »
    et un bouton « Voir l'histogramme ».
    **Théorème central limite** (PR L3g, phase 0 du lot 3 § 7, Q-L3-7 (a)) : `.échantillons X 1000
30` tire N échantillons de taille n de la **loi retenue** de X (`atelier/law-draw.ts`, mêmes
    lois et mêmes refus que `.confiance X` : Student, khi-deux, Fisher, gamma, bêta, somme refusés ; H(N ; K ; n) tirée par ses probabilités exactes ; `LawDraw` porte
    V(X)) ; « μ = E(X) = 2 » (ou « ≈ » au millième), σ, 2σ/√n et la phrase de `.échantillons L M N
n`, gardée. Sous l'histogramme des deux écritures (`atelier/sample-means.ts`,
    `components/atelier/SampleMeansView.svelte`) : « Courbe N(μ ; σ²/n) » ramène l'histogramme à
    une aire de 1 (axe « Densité », `withNormalCurve` de `simulation-scene.ts`) et superpose la
    densité normale, coupée au cadre (absente si σ = 0) ; un curseur n de 1 à 100 (jusqu'au n tapé
    s'il est plus grand) retire les N échantillons à la même graine, classes de μ ± k·σ/√n comme la
    ligne, la phrase « n = 7 : … » dessous ; « Revenir » remet le n tapé, « Écrire » ajoute la même
    commande au n du curseur. Au n tapé, le dessin est celui de la ligne (même tirage).
    **Centrer-réduire et tirer** (PR L3h, phase 0 du lot 3 § 8, Q-L3-8 (c), Q-L3-9 (a)) :
    `.centrer L` et `.tirer L 5` (`atelier/center-draw.ts`, syntaxe dans
    [atelier-syntaxe.md](atelier-syntaxe.md)) créent une liste. z = (x − x̄) / σ au millième, σ
    tiré de `sampleSummary` (s × √((n − 1)/n)), s avec `avec s` ; le tirage passe par
    `createRandomSource(graine)` : `shuffled` sans remise, `randomIndex` avec remise.

_Vérifié le 2026-12-08._

## Qui l'utilise

- **Atelier** : `src/lib/atelier/desk.svelte.ts` (indicateurs, `fitAffine`, `bivariateFit`,
  `randomVariable`), `src/lib/atelier/simulate.ts` (`.simuler`, `.fréquence`, `.échantillons`),
  `src/lib/atelier/sample-means.ts` (le curseur n et la courbe N(μ ; σ²/n) sous `.échantillons`, L3g),
  `src/lib/atelier/parse.ts` (`readListValue`), `src/lib/atelier/chart.ts`,
  `src/lib/atelier/compare.ts` (`.comparer`, de 2 à 5 séries : `summarizeList` pour le tableau et
  les cinq valeurs de chaque boîte, quartiles du programme, L3d), `src/lib/atelier/filter.ts`,
  `src/lib/mathAST/cli/core/law-commands.ts` (les commandes de lois, au REGISTRE depuis la PR
  C8b de `registre-reference`, 2026-12-03 : `lawCommand`, `lawEvent`, `lawQuantities` ; `E(X)`,
  `V(X)`, `σ(X)` et plusieurs questions séparées par « ; » tapées seules, `lawMoment` et
  `lawQueries`, V187 et V191, 2026-12-04 ; lois binomiale et géométrique (puis toutes : uniformes,
  normale, exponentielle, 2026-12-06, pour ranger `A = P(X ⩽ 1)` dans l'Atelier) : la scène rend la
  valeur sans arrondi de chaque ligne (`LawScene.indicatorValues` : fraction exacte et flottant,
  le flottant seul au-delà de 400 chiffres), que `lawQuantities` met dans `value` et `fraction`
  des grandeurs, K12a de la calculatrice, 2026-12-06 ; `.loi X v1 ; v2 : p1 ; p2`
  (`distribution`, la loi d'un tableau posée au bloc ```loi, même calcul `randomVariable`, ses
  E, V, σ aussi sans arrondi), K12b, 2026-12-06 ; `probabilités:` d'une loi donnée par un
  tableau (`parseTableQuery` au parseur, `TableQuery` ; `tableQueryLines` dans la scène : somme
  exacte des probabilités des valeurs voulues, bornes comparées en fractions, écrite comme E(X)
  par `exactWithDecimal` — `P(X ⩾ 2) = 1/2 = 0,5`, 0 hors du tableau ; ni « sachant que » ni
  valeur absolue ; refusée avec une probabilité « ? »), K12c, 2026-12-06 ;
  l'Atelier, `pnpm math` et la calculatrice passent par là) et `law-lines.ts`
  (`lawDeclarationOf`, `declaredLawLine` : `X ~ B(10 ; 0,5)` ou `X suit B(…)` lu comme sa commande,
  N(μ ; σ²) avec la variance, outil 117, 2026-12-07) et `law-calls.ts` (`lawCallsIn` :
  `binomiale(10 ; 0,5 ; 3)`, `binomialecumul(…)`, `géométrique(…)`, `géométriquecumul(…)`
  remplacés par leur valeur, prise à `lawEvent`, outil 118, 2026-12-07),
  `src/lib/components/atelier/DataView.svelte` (la grille :
  aperçu des listes par `summarizeList` ; une case ordinaire se lit par `readListValue`, via
  `plainValue` de `src/lib/atelier/formula.ts`).
  Les autres lecteurs de `readListValue` dans l'atelier : `grid.ts`, `grid-functions.ts`,
  `tabulate.ts`, `from-python.ts` ; les tests et intervalles : `test-command.ts`,
  `chi-squared-test.ts`, `confidence-command.ts`, `law-draw.ts`.
  Détails : [atelier.md](atelier.md).
- **Moteur web** : `src/lib/mathAST/cli/web/web-repl-engine.ts` (`.stats`, `.ajustement`,
  `.linreg`), par **chemins relatifs**.
- **ubumark** : `src/lib/ubumark/parser/stat-chart-parser.ts` (validation, plafonds),
  `src/lib/ubumark/utils/stat-chart-scene.ts` (presque tout : lois, seuils, simulations,
  classes), `src/lib/ubumark/utils/scatter-lines.ts` (lignes du ` ```nuage `),
  `src/lib/ubumark/utils/comparison-scene.ts`, `src/lib/ubumark/types/stat-chart.ts`.
  À l'écran, barres et boîtes à moustaches sont redessinées à la largeur disponible
  (`src/lib/ubumark/utils/stat-chart-fit.ts`, option `plotWidth` de la scène). `asSticks`
  (même fichier que la scène) fait de chaque barre un bâton fin centré au même endroit (3 px au moins ; deux séries ou des couches restent des barres) : seule
  la calculatrice s'en sert (prop `sticks` de `StatChart`, V241).
  Barres empilées (`couches:`, outil 114) : `spec.layers`, une scène à part
  (`buildStackedBarScene`, un morceau par couche non nulle), jamais à construire.
  Détails : [ubumark.md](ubumark.md).
- **Questions** : aucun import direct (`git grep` sur `src/lib/questions`, `src/lib/exercises`).
  Une question qui affiche un bloc statistique passe par ubumark ; un diagramme en barres à
  construire (`placer:`, `axe:` jusqu'à 100 au plus, `STAT_CHART_LIMITS.placeAxisMax`, ou
  `axe: à choisir` : l'élève choisit l'échelle, case en plus, données jusqu'à 1000 —
  [ubumark.md](ubumark.md)) aussi : le
  générateur lit ses barres par `parseStatChartContent` (`generator/build-answer.ts`), l'effectif
  attendu est celui que le parseur a compté. Au premier niveau de l'énoncé seulement : en retrait,
  cité ou ouvert sur la ligne d'un item (`- ```barres`), `findBarsToPlace` le marque imbriqué et le
  générateur le refuse (règle commune, `ubumark/parser/nested-line.ts`). En évaluation notée,
  l'effectif d'une barre à construire part masqué (`Natation = ?`, lu comme 0 ; [ubumark.md](ubumark.md),
  invariant 12). Une boîte à moustaches à construire (` ```boite-a-moustaches ` + `placer:`) de même :
  cinq cases par boîte, valeurs lues par `parseStatChartContent`, `findBoxPlotsToPlace`, énoncé
  masqué `Notes = ? ; ? ; ? ; ? ; ?`.
  Corrigé imprimé d'une série d'automatismes (V109) : le même bloc avec `solution: oui`, barres à
  construire dessinées en vert (`spec.solvedBars`, plus de `toPlace` : `findBarsToPlace` le saute),
  échelle à choisir remplacée par la juste (`adaptedScale`) — [ubumark.md](ubumark.md).

_Vérifié le 2026-12-08._

## Invariants

1. **Aucun import `#lib`** dans `src/lib/statistics/` : `mathAST` l'importe par chemin relatif
   et `pnpm math` le fait tourner sous `tsx`, sans alias.
2. **Une seule source** : un indicateur, une loi, un texte d'indicateurs ne se recalculent pas
   ailleurs ; l'atelier et les fiches montrent les mêmes nombres.
3. **Une saisie invalide n'est jamais une exception** : `Outcome` avec un message français
   situé (« La valeur n° 3… »), et `null` pour une absence (série vide). Exceptions (erreurs de
   programmation) : le constructeur de `Fraction` lève sur un dénominateur nul ; les modules
   post-bac (`hypothesis-tests.ts`, `confidence.ts`, `confidence-simulation.ts`, `sample.ts`,
   `tails.ts`, `probability-text.ts`) lèvent une `RangeError` sur un paramètre impossible que
   l'appelant a déjà refusé à l'élève.
4. **Plafonds partout** : `STATISTICS_LIMITS`, `BINOMIAL_MAX_N`, `GEOMETRIC_MAX_K`,
   `UNIFORM_MAX_VALUES`, `SIMULATION_LIMITS`, `MAX_WRITTEN_DENOMINATOR` — chaque calcul reste
   instantané dans un onglet. Les appelants peuvent fixer plus bas, jamais plus haut.
5. **Aléa injecté** : aucune fonction n'appelle `Math.random` ; la graine fait la
   reproductibilité.

_Vérifié le 2026-12-08._

## Comment étendre

- **Une loi de plus** : un fichier par loi, moments en `RandomVariableLaw` (pour
  `formatLawIndicators`), probabilités exactes si possible (`{ num, den }` puis `roundExact`),
  un plafond exporté ; un `LawSampler` par inversion si elle doit se simuler ; `findThreshold`
  si elle a un seuil. Puis la scène et le parseur ubumark (voir [ubumark.md](ubumark.md)).
- **Un indicateur de plus** : l'ajouter à `Summary` dans `summarizeWeighted` (`describe.ts`),
  puis à `formatSummary` — l'atelier et `.stats` le suivent.
  Sa valeur pleine : l'ajouter aussi à `ExactSummary` (`exact-summary.ts`), mêmes règles en
  fractions ; `exact-summary.test.ts` vérifie l'accord avec `describe` sur des séries tirées au sort.
- Tests d'abord, dans `src/lib/statistics/__tests__/`, avec un exemple chiffré du programme.

_Vérifié le 2026-12-08._

## Tests

`pnpm test:server src/lib/statistics/__tests__/` (21 fichiers) :

| Fichier                                         | Couvre                                                                                                                                                                               |
| ----------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `summary.test.ts`                               | quartiles du programme, effectifs, pourcentages, refus situés                                                                                                                        |
| `describe-and-fit.test.ts`                      | `describeList`, `fitAffine`                                                                                                                                                          |
| `classes.test.ts`                               | classes, interpolation, contiguïté                                                                                                                                                   |
| `grouping.test.ts`                              | regrouper une liste : pas, début, bornes, valeur sur une borne, dernière classe fermée, refus, largeur de départ                                                                     |
| `categories.test.ts`, `cross-table.test.ts`     | qualitatives, tableau croisé                                                                                                                                                         |
| `bivariate.test.ts`, `variable-change.test.ts`  | deux variables exactes, changements de variable                                                                                                                                      |
| `random-variable.test.ts`                       | loi finie, `Fraction`                                                                                                                                                                |
| `simulation.test.ts`, `simulation-laws.test.ts` | simulations, échantillonneurs par inversion                                                                                                                                          |
| `simulation-golden.test.ts`                     | non-régression « or » : tirages exacts figés pour une graine                                                                                                                         |
| `format.test.ts`                                | libellés, ordre, `=` / `≈`                                                                                                                                                           |
| `arrondi-unique.test.ts`                        | la règle d'arrondi unique de `rounding.ts`                                                                                                                                           |
| `exact-summary.test.ts`                         | `exactSummary` d'accord avec `describe` sur des séries tirées au sort                                                                                                                |
| `simulation-normale.test.ts`                    | tirage de la loi normale par inversion                                                                                                                                               |
| `lois-reference.test.ts`                        | Poisson, Student, χ², binomiale n > 1000, quantiles : face aux valeurs de référence, écart relatif 1e-10                                                                             |
| `lois-lot4.test.ts`                             | Fisher, gamma, bêta face aux valeurs de référence (1e-10) ; hypergéométrique exacte face aux fractions de Python ; liens Γ(1 ; λ) = E(λ), Γ(ν/2 ; 1/2) = χ²(ν), Bêta(1 ; 1) uniforme |
| `lois-bords.test.ts`                            | bords hors du fichier de référence : sous-normaux, quantiles hors des flottants, p proche de 1, bornes non entières                                                                  |
| `probabilites-extremes.test.ts`                 | écriture « ≈ 6,2 × 10⁻¹⁶ », « < 10⁻³⁰⁰ », « ≈ 1 (…) » ; événement et contraire par les queues ; `lawQuantities`                                                                      |
| `tests-reference.test.ts`                       | tests et intervalles face aux valeurs de référence (mpmath, SciPy), écart relatif 1e-10                                                                                              |
| `indicateurs-reference.test.ts`                 | mode, quartiles des deux moitiés, coefficient de variation, covariance, droite (exacte et flottante) face à R, écart relatif 1e-10                                                   |
| `tests-bords.test.ts`                           | refus, données dégénérées, conditions, cases attendues < 5, bornes ramenées dans [0 ; 1]                                                                                             |

Valeurs de référence : `tests/fixtures/lois/scipy-reference.json`, produit par
`scripts/lois/valeurs-de-reference.py` (mpmath à 50 chiffres et SciPy, dans un venv **hors du
projet** : `~/.venvs/scipy`) — mode d'emploi en tête du script ; `valeurs-de-reference.py fisher gamma`
ne recalcule que les lois nommées et reprend les autres du fichier (une seule exécution à la fois : deux
exécutions parallèles s'écrasent) ; pour les tests et les
intervalles : `tests/fixtures/lois/tests-reference.json`, produit par `scripts/lois/valeurs-tests.py`
(même venv ; il part des flottants que reçoit le code, pas de leur écriture décimale).

**Contre-vérification par R** (R de base, `brew install r`, aucun paquet ; Python sans
dépendance) :

- `scripts/lois/comparer-avec-r.py` rejoue avec R les deux fichiers ci-dessus (lois, tests,
  intervalles ; près de 3 000 valeurs) et rapporte les écarts sans rien écrire. mpmath reste la
  référence : pour un quantile continu en écart, le script tranche en appliquant la répartition
  de R aux deux valeurs (celle qui redonne p a raison). Mesuré le 2026-12-09 (R 4.6.2) : tout
  à moins de 1e-10, sauf 42 quantiles extrêmes de Fisher et de Student (p = 10⁻³⁰⁰, 10⁻¹⁰⁰,
  ν < 1, F(2·10⁶ ; 2·10⁶)), tous faux côté R (`qf(1e-300, 2, 10)` = 0 ; médiane de
  F(2·10⁶ ; 2·10⁶) à 0,99999967 au lieu de 1).
- Les indicateurs du lot 3 n'ont pas de référence mpmath : `tests/fixtures/lois/indicateurs-reference.json`
  est produit par R, `scripts/lois/valeurs-indicateurs.py`. R n'a pas la méthode des deux
  moitiés (`fivenum` garde la médiane dans chaque moitié quand n est impair) : elle y est écrite
  avec `median`. La droite de `lm` est juste à ~2 × 10⁻¹³ près, même sur des années (mesuré
  face aux fractions de Python) ; une référence nulle à l'arrondi près se compare en absolu.
- La somme S = X + Y n'a pas non plus de référence mpmath : `tests/fixtures/lois/somme-reference.json`
  est produit par R, `scripts/lois/valeurs-somme.py`, par convolution (toutes les paires pour deux
  lois finies, sommes de masses pour B + B et P + P, `integrate` pour N + N et χ² + χ²) ; le test,
  `src/lib/ubumark/__tests__/stat-chart/somme-reference.test.ts`, lit X et Y comme le bloc et
  vérifie que la loi nommée par `resolveLawSum` est bien la convolution. Les lois finies se
  comparent en logarithmes : en flottants ordinaires, R perdrait les 46 valeurs extrêmes de
  B(500 ; 0,3) + B(499 ; 0,5) (10⁻⁴¹¹), que nos fractions exactes gardent. Les valeurs d'un
  tableau (0,1 ; 1/3) sont mises sur un dénominateur commun avant d'être additionnées par R.

⚠️ **Binomiale exacte, géométrique, uniforme, densités (hors Φ, Φ⁻¹ et quantiles normal et
exponentiel, testés dans le module), seuils, somme de lois et cent intervalles** n'ont pas de test
dans le module : ils sont testés à travers les blocs (`src/lib/ubumark/__tests__/stat-chart/binomial.test.ts`,
`geometric.test.ts`, `geometric-threshold.test.ts`, `uniform.test.ts`, `density.test.ts`) et la
loi normale par `src/lib/atelier/__tests__/loi-normale.test.ts`. Les lois post-bac au bloc :
`src/lib/ubumark/__tests__/stat-chart/lois-post-bac.test.ts`, les quantiles :
`src/lib/ubumark/__tests__/stat-chart/quantiles.test.ts`, les approximations :
`src/lib/ubumark/__tests__/stat-chart/approximations.test.ts`, la fonction de répartition
dessinée : `src/lib/ubumark/__tests__/stat-chart/repartition.test.ts`, son curseur (F(x) de
chaque position, écrit comme `P(X ⩽ x)` tapé, par les queues de chaque loi — `cursorTailLaw`,
`stat-chart-scene.ts`) : `src/lib/ubumark/__tests__/stat-chart/curseur.test.ts` ; leurs commandes :
`src/lib/atelier/__tests__/lois-post-bac.test.ts`, le bouton « Répartition » :
`src/lib/atelier/__tests__/repartition-bouton.test.ts`, les poignées de l'aire (le geste, l'événement
réécrit, sa probabilité — `ubumark/utils/law-handles.ts`) : `src/lib/atelier/__tests__/poignees-aire.test.ts`,
la loi qui suit le curseur de ses paramètres (le cadre imposé `LawData.frame`, posé par le code
seulement : la densité refaite sur lui, le haut des bâtons qui ne descend pas pendant un glissé) :
`src/lib/atelier/__tests__/parametres-au-curseur.test.ts`, la somme de deux lois :
`src/lib/ubumark/__tests__/stat-chart/law-sums.test.ts` (et face à R :
`somme-reference.test.ts`), les cent intervalles :
`src/lib/atelier/__tests__/cent-intervalles.test.ts`.

_Vérifié le 2026-12-09._

## Décisions

Aucune ADR. Décisions de David consignées dans les journaux archivés :
[outils-statistiques](../archive/wip/outils-statistiques-progress.md) (quartiles du programme,
médiane jamais « Q2 », arrondis d'affichage Q13, vocabulaire, boîte à moustaches hors
périmètre — dessinée depuis par le bloc ` ```boite-a-moustaches `, chantier
[boite-a-moustaches](../archive/wip/boite-a-moustaches-progress.md), 2026-11-01), [v2](../archive/wip/outils-statistiques-v2-progress.md) (simulation à graine,
fractions de liste), [loi binomiale](../archive/wip/loi-binomiale-progress.md) (calcul exact,
intervalle Q140 (non vérifié le 2026-12-08), pas de liste créée par une loi — Q142),
[lois discrètes](../archive/wip/lois-discretes-progress.md),
[lois à densité](../archive/wip/lois-densite-progress.md),
[simulation des lois](../archive/wip/simulation-lois-progress.md),
[seuil géométrique](../archive/wip/seuil-geometrique-progress.md),
[nuage](../archive/wip/bloc-nuage-progress.md) et
[changement de variable](../archive/wip/nuage-changement-variable-progress.md) (coefficients
exacts, jamais les arrondis affichés). Variance de population : 2026-09-16.

Chantier [lois-post-bac](../archive/wip/lois-post-bac/lois-post-bac-progress.md) (2026-12-06 →
2026-12-09, #3708 → #3797 ; phases 0 des lots 1 à 4 dans le même dossier) :

- **σ et s** (D1) : l'écart type du programme (division par n) reste celui de l'Atelier ; s
  (division par n − 1) est donné en plus, comme sur les calculatrices.
- **Un test ne conclut jamais sur le monde réel** (D2) : sans seuil, la p-valeur et sa lecture ;
  avec un seuil donné, la règle de décision (« on rejette H₀ » / « on ne rejette pas H₀ », jamais
  « on accepte ») ; aucune phrase du type « donc le traitement est efficace ».
- **Quartiles** (D8) : ceux du programme font foi ; la méthode des deux moitiés est affichée en
  plus, nommée par la méthode et non par une marque.
- **Proportion aux conditions non remplies** : la p-valeur exacte (binomiale) décide seule ; celle
  de z reste écrite « (approximation peu fiable ici) ».
- **Références des tests** : mpmath à 50 chiffres, SciPy en départ ; R de base en contre-épreuve
  (2026-12-09 : tout d'accord à 1e-10 sauf 42 quantiles extrêmes, faux côté R).
- **On ne copie ni ne traduit aucun code** (R, SciPy, stdlib-js, jStat…), même sous licence
  permissive : on s'inspire et on réimplémente ([extern/repos.md](../../extern/repos.md)).
- **Hors champ** (D5) : modèles linéaires complets, séries temporelles, classification ; écartés
  (D6, D8) : courbe de densité lissée, matrice de corrélations, corrections pour tests multiples.
- **Plus tard** (listes D6 et D8 du journal) : ANOVA, test F, test sur la pente, tests sans
  hypothèse de normalité et tests de normalité, test exact de Fisher, McNemar, puissance et taille
  d'échantillon, taille d'effet, loi d'un couple, lois de Pascal, Weibull, log-normale, Cauchy,
  asymétrie et aplatissement, corrélation de rang, rééchantillonnage, test par permutation,
  Bayes, diagramme quantile-quantile, courbe des fréquences cumulées dans l'Atelier, loi
  construite en tirant les barres, jeux de données d'exemple.

_Vérifié le 2026-12-09._

## Écarts connus

Les écarts de cette zone sont au [registre des écarts](../ecarts/registre.md) : `pnpm ecarts`. Un écart s'écrit là-bas, jamais ici.

_Vérifié le 2026-12-08._

### À savoir (voulu)

- La binomiale n'a pas d'échantillonneur propre : la scène la tire comme loi finie, avec les
  probabilités exactes de `binomialDistribution`.

_Vérifié le 2026-12-08._

### Points non vérifiés

- **Trois ajustements affines** (`fitAffine`, `bivariateFit`, `decimalFit`) : la formule des
  moindres carrés est écrite trois fois ; `fitAffine` rend R², `bivariateFit` rend r.
- `exponentialProbability` et `normalProbability` prennent des `number`, leurs moments des
  `Fraction` : l'appelant convertit.
- `atMost` et `findThreshold` ne servent qu'à l'intérieur du module (`binomial.ts`, `geometric.ts`),
  bien qu'exportés ; `MAX_COMPUTED_VALUE` n'est plus exporté.

_Vérifié le 2026-12-08._
