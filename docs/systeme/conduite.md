---
couvre:
  - 'src/lib/conduite/**'
verifie: 2026-12-08
---

# La conduite d'une ligne (`src/lib/conduite/`)

> Revérifiée en entier le 2026-12-08 (`verifie:`).
> Chantier `conduite-commune` (2026-12-05). Décision : ADR
> [0048](../adr/0048-calcul-memoire-outils-trois-etages.md) (calcul, mémoire, outils), dont la
> conduite est le passage commun du troisième étage. Avant ce chantier, elle vivait dans
> `src/lib/atelier/calcul.ts`.

Ce qu'on tape dans un champ (définition, calcul ou commande) passe par **une seule conduite**, la
même pour l'Atelier, `pnpm math` et, depuis la phase B1 du chantier `calculatrice`, l'application
Calculs de la calculatrice, puis en B2 les cases de ses autres applications (les questions qu'elles
écrivent elles-mêmes vont au registre en direct, comme le graphe de l'Atelier). La même ligne y reçoit la même réponse : les contrôles (dérivée qui ne définit rien — `f'(x) = 3x`, avec la commande `.résoudre` quand f est une fonction de l'outil, V218 —,
points, constructions, grandeurs, objets en attente…), l'ordre où ils se font, la lecture des
définitions, le rangement, l'écriture de la réponse (virgule, degrés, valeur approchée).

## Les fichiers

- `line.ts` — `runInput(session, ligne, provenance)` rend un `CalcResult` (`vide`, `definition`,
  `calcul`, `commande`, `refus`) ; `runAction` (les boutons d'une carte, qui disent ce que dit la
  commande tapée) ; sous une hypothèse de signe (`avec x > 0`), la ligne calculée est celle où |u| est remplacé par u ou −u (`lineUnderSigns`, V151, 2026-12-07) ; `promote` (« Garder ») ; `runReciprocal` ; `previewInput` (ci-dessous).
  Elle s'appuie sur les modules de `src/lib/atelier/` (lecture, étapes, grille, listes), qui sont
  restés à leur place : aucun ne dépend de Svelte.
- `holder.ts` — `CalcHolder`, un type seul : ce que la conduite demande à l'outil (sa mémoire des
  objets, ranger, le réglage du domaine) et ce qu'il peut faire de plus (`screen`, `setPlotted`,
  `createDerivative`). Sans `screen`, `.relever`, `.réciproque` et les commandes de
  `SCREEN_COMMANDS` répondent « seulement dans l'Atelier » ; `.tabuler` rend le tableau du registre
  en texte (`tabulationText`).
- `bare-holder.ts` — `bareHolderOf(memory)` : l'outil sans écran, sur la mémoire nue. `pnpm math`
  et la calculatrice s'en servent.

Ce qui demande l'Atelier lui-même reste dans `src/lib/atelier/calcul.ts` : `CalcSession` (la
session dont l'outil est l'Atelier, avec sa grille et ses cartes) et `valueAnswerOf` (la réponse
montrée par la carte d'une mesure).

## La session (`LineSession`)

- `atelier` : l'outil (`CalcHolder`) ; `engine` : le registre.
- `seed` : la graine des simulations, fixée par les tests.
- `quiet` : la session calcule pour quelqu'un (la carte d'une mesure, l'essai d'une conversion) ;
  ses lignes ne changent ni le mode ni la dernière réponse de la mémoire.
- `quietAnswer` : la dernière réponse d'une ligne `quiet`, rendue à l'appelant qui la relit
  aussitôt (la conversion naturelle la pose dans le contexte de `.convertir`, `withPrevious`).
- `fullPrecision` : la ligne de calcul porte aussi la valeur à pleine précision du registre
  (`fullDecimal`, en LaTeX avec la virgule, `0{,}9166…`, comme à la porte du registre, et
  `fullDecimalExact` : valeur exacte ou arrondi), demandée par
  `fullPrecision: true` dans le contexte. La calculatrice écrit ses chiffres significatifs avec.
  Sans ce réglage (l'Atelier, `pnpm math`), la réponse ne change pas. Les lignes de calcul la
  portent ; parmi les commandes, seules les lignes de loi (`.binomiale`, `P(X ⩽ 3)` tapé seul,
  K12a de la calculatrice) portent les grandeurs rangées du registre (`quantities`, valeurs sans
  arrondi pour les lois binomiale et géométrique, et la loi d'un tableau, `.loi`, K12b), et
  `.résoudre` ses solutions rangées (`solutionQuantities`, K9a de la calculatrice ; d'un système
  2 × 2, K9b, le couple : `solution1` pour la première inconnue, `solution2` pour la seconde — la
  conduite n'y devine aucune lettre, le registre lit les deux inconnues). `.ajustement` (`linreg`) sans changement de variable reçoit du registre les valeurs lues
  (`cloud`) : à l'écran seulement, `cloudChart` pose sous la ligne le nuage aux points qu'on
  déplace (lois post-bac, PR L3e, `atelier/scatter-drag.ts`, 50 points au plus, axes nommés comme
  les listes de `.ajustement L : M`) ; `pnpm math` garde le texte. La
  table des commandes de données (`SIMULATIONS`) sert `.loi`, `.poisson`, `.student` et `.khideux`
  (lois post-bac, PR L1b), `.fisher`, `.gamma` et `.bêta` (PR L4b), `.hypergéométrique` (PR L4b-H), et `.approcher X par N` (PR L1d : la loi retenue de X réécrite avec sa
  ligne `approximation:`, retenue à sa place) par le même `lawLine` que les autres lois. Elle
  sert aussi `.test` (lois post-bac, PR L2b, `atelier/test-command.ts`), `.confiance` (PR L2g,
  `atelier/confidence-command.ts`), `.classes` (PR L3b, `atelier/classes-command.ts`, un
  histogramme sous le texte), `.centrer` et `.tirer` (PR L3h, `atelier/center-draw.ts`, une liste
  créée, écrite sous le texte sans écran) : du texte seul, hors de
  `SCREEN_COMMANDS`, donc la même réponse dans `pnpm math` ; `.confiance` reçoit la graine (cent
  intervalles tirés, PR L2h) et ajoute un dessin que seul l'Atelier montre. Une loi
  déclarée par l'écriture du cours (`X ~ B(10 ; 0,5)`, `X suit B(10 ; 0,5)`, outil 117,
  2026-12-07) est lue dans `computeInput` par `lawDeclarationOf` et passe par `runCommand` sous
  la forme de sa commande (`declaredLawLine`, `.binomiale X 10 0,5`) ; `X = B(10 ; 0,5)` y est
  refusé, sauf si B est une fonction de l'atelier. Juste avant, `binomiale(10 ; 0,5 ; 3)`,
  `binomialecumul(…)`, `géométrique(…)`, `géométriquecumul(…)` (outil 118) sont remplacés par
  leur valeur (`lawCallsIn`, `law-calls.ts`, par le même `lawEvent` que `P(X ⩽ 3)`) et la
  ligne repasse par `computeInput` : un nombre dans un calcul, sans X retenu. `S = X + Y`,
  X et Y des variables aléatoires retenues (PR L1e), est lu par `lawSumLine` avant la lecture des
  définitions : la loi de S retenue comme celle d'une commande de loi ; `S = X − Y`, `2X + 1`,
  `C = B + X` (B une valeur : « B est déjà une valeur, pas une variable aléatoire ») refusés ;
  une ligne sans variable aléatoire reste une définition. Avant elle, `lawValueLine` (2026-12-06,
  après #3724) range une question sur une loi retenue : `A = P(X ⩽ 3)`, `M = E(X)`, `D = V(X)`,
  `B = 1 − P(X ⩽ 2)` — chaque question calculée comme tapée seule (session `quiet`,
  `fullPrecision`), remplacée par sa valeur sans arrondi (la `fraction` de la grandeur si numérateur et
  dénominateur tiennent en 15 chiffres, sinon le flottant entier — B(100 ; 0,3) —, `storedFloat` pour « 10⁻³⁰⁵ »), puis la ligne réécrite relue comme une
  définition ; la note dit l'arrondi montré (« P(X ⩽ 1) ≈ 0,841, rangée sans arrondi »). Une
  fonction `P`, `E` ou `V` de l'élève reste la sienne ; le refus « X est déjà une variable aléatoire (…) » dit la loi retenue en
  français (`lawHeadSentence`). Une ligne qui cite une valeur approchée (une mesure d'angle) se dit
  « ≈ » : `fullDecimalExact` y vaut alors `false`. **Une loi qui suit un curseur** (PR L1h,
  2026-12-07) : `followedLawLine` dit si une ligne est une commande de loi qui cite des valeurs
  (`.normale Y m s` ; ni une loi aux nombres écrits, ni `.approcher`, Q-H-3) ; `followLaw` la
  refait avec les valeurs du moment, par `runInput` en session `quiet` sur un outil dont
  `rememberLaw` est retenu au lieu d'écrire : la loi, sa phrase, son dessin, « Avec m = 11, s = 4 :
  … » (vrai signe moins), ou le refus de la ligne tapée (`s` glissé à 0). Rien n'est écrit : le
  pupitre de l'Atelier s'en sert (`docs/systeme/atelier.md`).

- `.seuil` et `.somme` (K10b du chantier calculatrice) : le registre les sert (`threshold-sum.ts`) ;
  la conduite ne leur oppose pas le refus des récurrences (`recurrenceRefusalIn`), rend `.seuil` en
  commande (`n = 7`, les termes qui l'encadrent en note) et `.somme` en calcul (`fullDecimal`
  compris), comme `u(5)` tapé seul.

- `readContext` : le contexte de calcul tel que l'outil le lit, appliqué à chaque calcul du
  registre (`calculate`, `.tabuler`) et à chaque lecture qui remplace un nom par sa formule
  (`sessionContextOf` : `.intégrer f`, `.dériver f`, `.évaluer`, `.limite`…). La calculatrice en
  degrés y relit le corps de ses fonctions et ses valeurs en degrés (`inCalculatorUnit` de
  `calculator/calculs.ts`). Seuls les boutons d'une carte (`runAction`, Atelier seulement) lisent
  le contexte de la mémoire tel quel.

## L'aperçu (`previewInput`)

Ce que ferait une ligne, **sans rien ranger ni rien changer à la mémoire**. La calculatrice s'en
sert pour demander « Remplacer f ? » avant de ranger (décision 32 du chantier `calculatrice`).

- `{ kind: 'definition', plan }` : la ligne rangerait cette définition. `plan.existing` est l'objet
  qu'elle remplacerait (absent : elle crée). Un refus du rangement lui-même ne se lit qu'au vrai
  passage.
- `{ kind: 'ranger' }` : la ligne range autre chose (un point, une courbe, le premier terme d'une
  suite, une loi, une carte, la grille) ou touche l'écran : elle est à lancer pour de vrai.
- `{ kind: 'reponse', result }` : la ligne ne range rien ; `result` est la réponse du vrai passage.
  La dernière réponse n'est pas retenue : relancer la ligne par `runInput` pour la retenir. Une
  ligne qui change le mode (`.décimal`, `.exact`) donne `ranger`.

Une conversion (`3 km en m`) a sa vraie réponse à l'aperçu depuis l'écart L149 (2026-12-06) : la
grandeur calculée est relue par `.convertir` dans le contexte, sans passer par la mémoire. La
calculatrice relance la ligne par `runInput` quand l'aperçu dit `reponse`, pour que la mémoire
retienne la dernière réponse (`ans`, la ligne suivante).

Limite connue : sur l'Atelier, toute commande donne `ranger`, car la conduite lit `screen` avant de
trier les commandes. La calculatrice, sans écran, n'est pas concernée.

Comment c'est garanti : la ligne passe par la même conduite, sur un outil gardé (un `Proxy`). Les
méthodes qui rangent (`create`, `update`, `setSequence`, `setPlotted`, `createDerivative`,
`rememberLaw`, et celles de la mémoire : `HOLDER_WRITES`, `MEMORY_WRITES`), l'accès à `screen` et un
changement de mode arrêtent l'aperçu (`ranger`). La définition s'arrête juste avant `storeDefinition`, avec son plan.
Une nouvelle façon de ranger, ajoutée à l'outil ou à la mémoire, doit entrer dans ces listes.

Tests : `src/lib/conduite/__tests__/apercu.test.ts`, et la garde
`src/lib/conduite/__tests__/une-seule-conduite.test.ts` (l'Atelier et `pnpm math` passent par
`line.ts`, `runInput` n'est écrit qu'une fois).
