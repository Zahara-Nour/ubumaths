---
rubrique: outils
couvre:
  - 'src/lib/calculator/**'
  - 'src/lib/components/calculator/**'
  - 'src/routes/(public)/calculatrice/**'
verifie: 2026-12-08
---

# La calculatrice

> Chantier [`calculatrice`](../archive/wip/calculatrice-progress.md) clos le 2026-12-06 (#3733) ;
> décisions (Q1…Q9) et phase 0 dans son journal archivé.
> À ne pas confondre avec les **guides calculatrices** ([guides-calculatrices.md](guides-calculatrices.md))
> ni avec le simulateur Upsilon (`/upsilon`). L'ancienne page NumWorks `(protected)/calculatrice` est
> retirée : la calculatrice a pris son adresse à l'ouverture (Q9).
> Revérifiée en entier le 2026-12-08 (`verifie:`).

## En clair

### Ce que ça fait

Chiphre a **sa propre calculatrice**, pensée pour l'élève : ce qu'on utilise en cours, rien
d'inutile, et une saisie où les maths s'écrivent comme dans un cahier (fractions, racines,
puissances), la même que dans l'Atelier. Elle vit à deux endroits :

- la page publique **« Calculatrice »** (lien dans la barre de gauche), ouverte à tous, sans compte,
  pour les devoirs à la maison ;
- **dans une question**, quand le prof l'a activée dans le modèle : un bouton « Calculatrice » sous
  l'énoncé.

Il y a **deux modèles, Collège et Lycée**, avec le même moteur. Ils ne diffèrent que par leurs
applications, leurs commandes et l'unité des angles. Les applications s'ouvrent depuis un accueil
à tuiles :

- **Collège** : Calculs, Fonctions, Statistiques, Hasard ;
- **Lycée** : Calculs, Fonctions, Suites, Statistiques, Probabilités, Résoudre.

**Calculs** : on tape une ligne, la calculatrice répond avec la **valeur exacte et la valeur
approchée** ensemble (`√34 ≈ 5,830952`, 7 chiffres), une seule valeur quand le résultat tombe
juste (`2 + 3 = 5`). `Ans` reprend la dernière réponse. Elle comprend aussi des **commandes en
mots** : factoriser, développer, simplifier dans les deux modèles ; `diviser 17 par 5`
(→ 17 = 5 × 3 + 2) et `décomposer 360` (→ 2³ × 3² × 5) au collège ; dériver, limite, domaine,
réciproque au lycée. « aide » les liste. Elle **retient des noms** : une valeur (`a = 5`), une
fonction (`f(x) = 2x + 3`), et au lycée une suite ; ils s'affichent dans une bande « Mémoire » au-dessus
de l'historique, et un toucher les insère dans la saisie. Elle convertit les unités
(`3 km en m` → 3 km = 3000 m). Les angles sont **en degrés au collège** ; au lycée elle **démarre en
radians** et l'élève bascule lui-même (RAD / DEG). Ce qu'elle n'a pas est refusé par une phrase
qui explique (« La médiane se calcule dans l'application Statistiques. », « Les points ne sont pas
dans cette calculatrice. »).

**Fonctions** : les courbes des fonctions définies, tracées avec le grapheur de l'Atelier.
Toucher la courbe y pose un point qui lit l'image (`f(−6) = 33`) ; « Ajuster » cadre la fenêtre ;
un onglet « Tableau » donne le tableau de valeurs. Au lycée, un menu **« Sur la courbe de f »** trouve
les zéros, le minimum ou le maximum, les antécédents de k, l'intersection de deux courbes, le
nombre dérivé avec la tangente, et l'intégrale avec l'aire coloriée ; chaque résultat est marqué
sur le dessin.

**Statistiques** : une grille « Valeur | Effectif » (la colonne Effectif vide = une simple liste de
valeurs). Le **Résumé** donne au collège l'effectif total, la moyenne, la médiane, le minimum, le
maximum et l'étendue ; au lycée, en plus, Q1, Q3, l'écart interquartile et l'écart type. Puis un
tableau des fréquences et des effectifs cumulés, un diagramme en bâtons, et au lycée une boîte à
moustaches. Au lycée encore, **« Deux variables »** : un nuage de points, la droite d'ajustement,
le point moyen, le coefficient r, et la **prévision** de y pour un x donné (ou l'inverse), marquée
« (interpolation) » ou « (extrapolation) ».

**Hasard** (collège) : tirer un entier entre deux bornes, lancer un dé ou une pièce ; **simuler**
jusqu'à 100 000 lancers (10, 100, 1 000, 10 000 tout faits, ou un nombre tapé) d'un dé, d'une pièce, de la somme de deux dés ou de tirages dans une urne
(avec remise). Le résultat est un tableau des effectifs et des fréquences, et la courbe de la
fréquence d'une issue au fil des lancers. **Jamais la probabilité théorique** : la trouver, c'est
l'exercice.

**Probabilités** (lycée) : une loi **binomiale** ou **géométrique**, puis une question
(`P(X ⩽ 4)`, `P(X = 5)`, `P(X ⩾ 3)`, `P(2 ⩽ X ⩽ 5)`) ou un **seuil** (le plus petit k tel que
P(X ⩽ k) ⩾ 0,95), avec l'espérance, la variance, l'écart type, le tableau de la loi et ses bâtons.
Une loi donnée **par un tableau** (valeurs et probabilités) donne aussi E, V et σ. Les touches n!
et « k parmi n » donnent des résultats exacts.

**Résoudre** (lycée) : une équation ou une inéquation, avec un intervalle si on veut
(`cos(x) = 1/2` sur [0 ; 2π]), ou un **système de deux équations à deux inconnues**. La réponse est
écrite comme au lycée (`S = {−1 ; 5/2}`). Sans solution exacte, la calculatrice cherche des valeurs
approchées entre −10 et 10 et le dit.

**Suites** (lycée) : jusqu'à trois suites u, v, w, définies par une formule ou par récurrence (avec
leur premier terme, u₀ ou u₁), puis le **tableau des termes**, le **nuage** des points, le **seuil**
(le premier n tel que u(n) < 0,01, par exemple) et la **somme** de termes. Ni limite ni sens de
variation donnés d'office : l'élève les conjecture avec le tableau.

**Le clavier** est celui de la calculatrice, jamais celui du téléphone : un pavé fixe (chiffres,
opérations, fraction, ×10ⁿ, `Ans`, ↵), le même partout, et au-dessus **jusqu'à 12 touches propres
à l'application** ouverte (3 en Statistiques), plus « Outils » qui range le reste par familles. Sur ordinateur, ces
12 touches restent sous la saisie avec en petit leur raccourci au clavier (`sqrt`, `^2`, `abs`) ;
« Pavé » ouvre le clavier entier.

**Rien ne part au serveur.** Sur la page publique, le navigateur de l'élève se souvient de tout
(application ouverte, 100 dernières lignes, noms, grilles, cases), un état pour Collège et un pour
Lycée ; seule l'unité des angles n'est pas gardée. Dans une question, chaque question a sa calculatrice neuve, oubliée ensuite. Le prof ne
voit jamais ce que l'élève a tapé.

<!-- capture: /calculatrice zone="section[aria-label=Calculatrice] > div.text-center" -->

![La calculatrice publique sur téléphone, à la première visite : « Quelle calculatrice ? », Collège ou Lycée](images/calculatrice-choix.webp)

### Comment s'en servir

**Le prof** — dans l'éditeur d'un modèle de question, sous le menu « Intention » : cocher
**« Calculatrice »**, choisir le **préréglage** (Lycée d'office si tous les niveaux du modèle sont
au lycée, sinon Collège ; le prof peut changer) et décocher les **applications** inutiles (toutes cochées au départ). Rien
d'autre à régler. Le bouton apparaît dans les aperçus du modèle (onglets Flash-card et Contrôle
blanc). La calculatrice ne vient que dans les modèles où elle sert : les questions travaillent
d'abord le calcul mental.

**L'élève, sur la page publique** :

1. La première fois, « Quelle calculatrice ? » : Collège ou Lycée (« Tu pourras changer
   ensuite. »).
2. Puis l'accueil à tuiles ; toucher une application l'ouvre. La calculatrice rouvre là où il l'a
   laissée.

**L'élève, dans une question** (Flash-cards, Saisie, révisions, évaluations) :

1. Le bouton **« Calculatrice »** sous l'énoncé, ou Ctrl + K. Avec une seule application cochée par
   le prof, elle s'ouvre directement dedans.
2. **Sur grand écran** (ordinateur, tablette à l'horizontale), un panneau à droite ; la question se décale, rien n'est caché. Chaque ligne
   de l'historique se **copie dans la réponse**.
3. **Sur téléphone** (ou tablette à la verticale), la calculatrice prend tout l'écran ; « ▾ Question » (ou glisser vers le bas)
   la replie en une barre en bas de la question, qui montre la dernière saisie et la dernière
   valeur. Toucher la valeur la copie dans le champ réponse, en choisissant valeur exacte ou
   approchée ; toucher la saisie rouvre la calculatrice.
4. Pas de bouton au verso d'une carte, ni « En classe », ni dans les combats.

**Ni le parent ni l'admin** n'ont de réglage.

### Les décisions et pourquoi

Décidées avec David du 2026-12-01 au 2026-12-06 (chantier calculatrice) :

- **Une calculatrice à nous**, un « mini Atelier » inspiré de la NumWorks, limité à ce que les
  élèves utilisent en cours ; elle a remplacé l'ancienne page du simulateur NumWorks.
- **Elle ne calcule rien elle-même** : chaque ligne est répondue par le moteur de l'Atelier, qui
  donne donc la même réponse à la même ligne (2026-12-05). Elle refuse avant ce qu'elle n'a pas, et
  met en forme après.
- **Pas d'étapes** (pas de « Comment ? ») : dans une question, des étapes feraient l'exercice à la
  place de l'élève ; une calculatrice donne un résultat. Les étapes restent à l'Atelier.
- **Ce qui ferait l'exercice est écarté** : tableau de variations, limite ou sens de variation d'une
  suite donnés d'office, probabilité théorique à côté d'une simulation, discriminant. À ajouter
  seulement si un modèle réel le demande.
- **Le prof ne règle que le préréglage et les applications** : la calculatrice ne sert que dans les
  modèles plus complexes, et choisir des applications sert à **alléger l'écran**, pas à interdire.
  Pas de réglage touche par touche.
- **Lettres et fonctions aussi au collège** (David, 2026-12-02) : les fonctions sont au programme
  de 3e et le calcul littéral commence en 5e. Mais **pas de Résoudre au collège** (résoudre, c'est
  ce qu'on y apprend) et **pas de Hasard au lycée** (la simulation s'y fait en Python).
- **Un accueil à tuiles, pas d'onglets** (David : les onglets alourdissent l'écran).
- **Exacte et approchée ensemble**, sans bouton de bascule ; 7 chiffres, sans réglage. Exception :
  les probabilités d'une loi s'affichent en approchée, leur fraction exacte étant souvent
  illisible ; elle n'est proposée à la copie que lorsqu'elle est courte.
- **Copier un résultat dans la réponse est toujours permis** : la calculatrice a déjà fait le
  calcul, et recopier ajoute des erreurs. **Arrondir reste à l'élève** : `5,830952` collé quand on
  demande « au mm près » est faux.
- **Une seule touche « − »**, jamais de touche « opposé » (David : un non-sens mathématique, source
  d'erreurs sur d'autres calculatrices). **Ni touche « 2nde » ni appui long** : rien de caché,
  aucune touche qui change de sens. **↵ calcule** ; « = » est une touche ordinaire, pour écrire une
  équation.
- **Pas d'`Ans` implicite** : `+3` en début de ligne vaut 3, pas `Ans + 3`, sinon « + » et « − »
  se comporteraient différemment selon leur place.
- **Les angles** : toujours en degrés au collège ; au lycée, départ en radians et l'élève bascule
  lui-même. Le prof ne choisit pas l'unité (David, 2026-12-02).
- **`f(x) = …` quand f existe déjà : la calculatrice demande** (« Remplacer f » ou « Annuler », et
  « Résoudre » si l'application est là) au lieu de remplacer en silence : `f(x) = 0` peut être une
  équation, et l'élève perdrait sa fonction.
- **Téléphone : plein écran et barre repliée**, sans coque de calculatrice dessinée (David : quel
  intérêt d'une coque qui prend de la place ?). **Ordinateur : un panneau fixe à droite**, jamais
  une fenêtre par-dessus la question.
- **Les quartiles du programme de 2de**, comme partout dans Chiphre, pas ceux des calculatrices du
  commerce.
- **Aucune trace** sur le serveur : élèves mineurs (RGPD), droit de tâtonner sans être observé, et
  aucun besoin réel.
- **Le clavier du champ réponse ne change pas** (il reste celui des autres questions) : la copie
  évite déjà de retaper.
- **Le tracé est celui de l'Atelier, amélioré** pour les deux (zoom à deux doigts, « Ajuster ») :
  pas de second moteur de courbes.

### Ce qu'on pourrait améliorer

- La loi tapée dans Calculs (`binomiale X 10 0,3`, puis `P(X ⩽ 4)`) **n'est pas gardée** quand la
  page se recharge, alors que les noms le sont.
- Dans l'**aperçu du prof**, la page refait la carte au chargement : une calculatrice ouverte trop
  tôt est perdue (constaté le 2026-12-02, non revérifié).
- Laissés pour plus tard, à faire sur un cas réel : des classes de valeurs (`[10 ; 12[`), le
  diagramme circulaire et l'histogramme ; le changement de variable (z = ln y) en deux variables ;
  l'escalier d'une suite récurrente ; des suites d'ordre 2 ; Résoudre et les commandes du lycée au
  collège.
- Une piste : un bouton « Ouvrir dans l'Atelier » sur la page publique (jamais dans une question),
  pour voir les étapes.
- Si l'écart entre le clavier de la calculatrice et celui du champ réponse gêne des élèves, un
  chantier à part pour un même pavé partout.

## À quoi ça sert

Une calculatrice à nous : sur une page publique (devoirs à la maison) et dans un modèle de
question (K3). Un moteur, deux **préréglages**, Collège et Lycée, qui ne diffèrent que par leurs
applications, leurs commandes et l'unité des angles (`presets.ts`).

_Vérifié le 2026-12-08._

## Ce qui est là

- **Page** `/calculatrice`, publique, dans le plan du site (`sitemap-pages.ts`). Lien « Calculatrice » dans la barre de gauche et le tiroir mobile (`public-nav-items.ts`).
  Sous la calculatrice, une ligne mène au simulateur Upsilon (`/upsilon`), sorti de la barre de
  gauche ; elle est masquée sur écran bas (téléphone couché), où la calculatrice prend tout l'écran.
- **Coquille** (`Calculator.svelte`) : choix Collège / Lycée la première fois, accueil à tuiles ;
  une application pas encore construite serait marquée « Bientôt » (`READY_APPS`) : depuis Suites
  (K10a), toutes le sont.
- **Calculs** (`CalculsApp.svelte`, `calculs.ts`) : la saisie est le `NaturalField` de l'Atelier ;
  sa ligne LaTeX devient un texte par `calcTextOf`, puis passe par **la conduite de l'Atelier**
  (`#lib/conduite/line.ts`, [conduite.md](conduite.md), depuis B1) sur sa mémoire des noms
  (`bareHolderOf`, `fullPrecision: true`, `ungrouped: true`, `readContext` pour l'unité d'angle ;
  voir « Les noms » plus bas) : la même ligne y reçoit la même réponse que dans l'Atelier et
  `pnpm math` (ADR 0049, complément du 2026-12-05), aux chiffres non groupés : l'Atelier écrit
  `250 000`, la calculatrice reçoit `250000`, qu'elle relit (`Ans`, exacte / approchée) et ne
  groupe qu'au moment d'afficher (V354, voir « Affichage »). **La calculatrice ne calcule rien elle-même** : elle
  refuse avant ce qu'elle n'a pas et habille la réponse après.
  - Chaque ligne passe d'abord par l'aperçu (`previewInput`) : une ligne qui rangerait autre chose
    qu'une valeur, une fonction ou (avec Suites) une suite est refusée (« Cette ligne ne se garde pas dans cette
    calculatrice. ») ; sinon elle est relancée par `runInput` : l'aperçu ne retient pas la dernière
    réponse, que relit la ligne suivante (`ans`). Exception (K12a) : `binomiale` et `géométrique`
    (`LAW_COMMANDS`) passent pour de vrai, la conduite retient la loi et `P(X ⩽ 4)` tapé ensuite
    la relit (la loi n'est pas gardée avec l'état : elle se perd au rechargement (non vérifié le 2026-12-08)).
  - Ce que la conduite donne en plus de l'ancien appel direct : les unités dans un calcul, au
    collège comme au lycée (`3 km en m` → `3 km = 3000 m`, Q-B1) ; `f'(x) = 3x` tapé en texte →
    « f′ est la dérivée de f… » (dans le champ, `f^{\prime}` n'est pas encore lu : écart V218) ;
    les commandes qui rendent une égalité la rendent entière (`limite` → `lim… = +∞`, Q-B2) ;
    pas d'étapes « Comment ? » (Q-B3) ; une erreur du registre (`1/0`) reste un refus.
  - Refusés avant la conduite, avec la phrase de la calculatrice (Q-B4) : une fonction de la
    grille (`mediane(L)` → « La médiane se calcule dans l'application Statistiques. ») ; la
    géométrie (`milieu(A, B)`, une mesure, `(1 ; 2)`, `A(1 ; 2)` → « Les points ne sont pas dans
    cette calculatrice. ») ; un terme de suite (`u_3`) sans l'application Suites, sauf une valeur
    gardée sous ce nom ; avec Suites, un terme d'une suite qui n'existe pas (« « w » n'est pas
    définie : définis d'abord la suite… », `undefinedSequence`).
  - Refusés avant la conduite aussi : une opération en tête (`×3`, `÷2`, `%` ; pas d'`Ans`
    implicite), avec un refus qui cite l'opération tapée (« tape Ans × 3 ») ; `+` et `−` en tête
    sont des signes (`+7` → 7, David, 2026-12-06) ; les
    suites sans l'application Suites (`u(n) = …`, `u(n+1) = …`, `u_0 = 3` : « pas au collège » au
    collège, « pas dans cette calculatrice » dans une question qui ne coche pas Suites ; avec
    Suites, voir « Suites » plus bas), `u(0) = 3` ou `f(2) = 5` quand u ou f n'est pas une fonction gardée
    (« « f » n'est pas définie… » ; f gardée, c'est une comparaison jugée), les commandes
    hors préréglage, `log`, et au collège ln / exp / e / valeur absolue / racine n-ième, derrière une
    commande aussi (`simplifier ln(x)`). Après un
    refus, la ligne reste dans la saisie, à corriger ; le refus s'inscrit dans l'historique.
  - Commandes en mots (`PRESET_COMMANDS`) : factoriser, développer, simplifier dans les deux
    préréglages ; diviser, décomposer au collège seulement (K6, plus bas) ; dériver, limite,
    domaine, réciproque au lycée seulement. Les lettres d'un
    calcul passent aux deux (`3x + 2x` → `5x`, réponse du registre), sauf `e`, toujours le nombre
    d'Euler, refusé au collège.
  - `Ans` (aussi `ans`, `ANS`) : la dernière réponse de calcul, entre parenthèses ; la pleine
    précision quand l'exacte garde une fonction trigonométrique (elle serait relue dans l'unité du
    moment).
  - Un mot de quatre lettres ou plus que rien ne connaît (`arrondir 3,14`, `17 reste 5`,
    `bonjour + 1`) : « « arrondir » n'est pas dans cette calculatrice. Commandes : … », quand le
    registre le lirait en produit de lettres (`b j n o² r u`) ou le refuserait (`unknownWordOf`,
    `wordBroken`) ; `3 parmi 10` passe. Les refus du registre qui citent du LaTeX sont redits
    sans lui (`studentRefusal` : « « 80 » est écrit après une lettre… », pas de `\cdot`).
  - Lus avant la conduite (lot `calc-saisie`, 2026-12-07), hors commande en mots : les espaces de
    milliers (`1 000 000/4` → 250 000, `ungroupNumbers` ; au clavier, le champ ne met en fraction que
    le dernier groupe, `1\,000\,\frac{000}{4}`, et la fraction reprend tout le nombre,
    `THOUSANDS_BEFORE_FRACTION`, dans `calcTextOf`) ; « 20 % de 80 » → 16, « de » après un pourcentage lu ×
    (`PERCENT_OF`). Les espaces de milliers sont lus par
    `ungroupNumbers`, la même règle que la conduite, qui les lit aussi derrière une commande quand
    l'espace n'y sépare pas les arguments (V353, 2026-12-22 ;
    [ecriture-des-nombres.md](ecriture-des-nombres.md#ce-que-lélève-tape)).
  - Refusés avant la conduite (même lot) : `0^0` tapé → « 0⁰ n'est pas défini. »
    (`ZERO_POWER_ZERO` ; la conduite garde 0⁰ = 1 en interne, loi binomiale avec p = 0).
  - Une probabilité sans déclarer X (outil 118, David, 2026-12-07) : `binomiale(10 ; 0,5 ; 3)` =
    P(X = 3), `binomialecumul(10 ; 0,5 ; 3)` = P(X ⩽ 3), de même `géométrique(0,2 ; 3)` et
    `géométriquecumul(…)` (`lawCallsIn` de `law-calls.ts`, avant tout le reste). Chaque appel
    devient sa valeur entre parenthèses (décimal exact, sinon fraction : `(5120/19683)` pour
    p = 1/3 ; au-delà de 15 chiffres significatifs pour un décimal, ou de 30 chiffres pour le numérateur et le dénominateur de la fraction, le flottant à 15 chiffres, écrit `m*10^(e)` hors de 10⁻⁶ à 10⁶), puis la ligne se calcule comme un calcul : le nombre seul, dans `Ans`, et
    `1 − binomialecumul(…)` marche (Q118-1, Q118-4). k impossible → 0 ou 1, comme
    `P(X = 11)` (Q118-2), un k fractionnaire aussi (P(X ⩽ 7/2) = P(X ⩽ 3)) ; k manquant → « Il manque k : binomiale(10 ; 0,5 ; 3) donne
    P(X = 3). Pour poser la loi : X ~ B(10 ; 0,5). » (Q118-3) ; n ou p faux → le refus de la
    loi ; sans Probabilités, le refus des lois. Une loi X déjà posée n'est pas touchée.
  - Une loi déclarée par l'écriture du cours (outil 117, 2026-12-07) : `X ~ B(10 ; 0,5)`,
    `X ~ binomiale(10 ; 0,5)`, `X suit B(10 ; 0,5)`, `X ~ G(0,2)` deviennent la commande
    (`binomiale X 10 0,5`, `géométrique X 0,2`) avant tout le reste (`lawDeclarationOf`,
    `declaredLawLine` de `law-lines.ts`) ; une autre loi (`X ~ N(0 ; 1)`) : « Cette calculatrice a les lois
    binomiale et géométrique : X ~ B(10 ; 0,5) ou X ~ G(0,2). » ; sans Probabilités, le refus des
    lois. Le champ écrit « ~ » tapé en `\sim` (raccourci de `NaturalField`). `X = B(10 ; 0,5)` → « Écris X ~ B(10 ; 0,5) : « = » donne une valeur à X. »
  - Affichage : une réponse seule (`8`) a le style d'une exacte, l'approchée n'est grisée qu'à côté
    d'une exacte ; une virgule décimale tapée au clavier (`0,5`) s'affiche sans espace après elle
    (`calculatorMarkup`), dans le champ aussi : entre deux chiffres, elle devient `{,}` dès la
    frappe du chiffre suivant (`tidyDecimalCommas` de `NaturalField`, V236). Une réponse en texte
    (`tabuler f`, phrase et moments d'une loi) écrit le signe moins « − » au lieu du trait d'union
    du registre ; entre deux lettres, le trait d'union reste (`withMinusSigns`, V237).
    Les chiffres sont groupés par trois dès 5 chiffres, de chaque côté de la virgule
    ([ecriture-des-nombres.md](ecriture-des-nombres.md)), dans **toutes les applications** : la
    réponse, mais aussi la ligne tapée une fois validée et les cases de données (V354, David,
    2026-12-22). `calculatorMarkup` le fait pour les formules, `answerText` (avec le signe moins)
    pour les phrases. Le champ, `Ans`, une ligne reprise et la copie gardent `250000`.
  - Habillage (`significant.ts`) : exacte `=` / `≈` approchée à 7 chiffres significatifs, lue sur
    `fullDecimal` sans flottant ; notation scientifique à partir de 10¹⁰ et sous 10⁻⁴ ; en degrés,
    une exacte qui garde cos / sin / tan ou une réciproque n'est montrée qu'en approchée. Au
    lycée en DEG, une ligne qui n'est qu'un appel d'arccos, arcsin ou arctan répond avec « ° »
    (`arccos(0,5)` → 60°, `inDegrees`) ; au collège, où tout est en degrés, rien ; `Ans` garde le
    nombre.
  - « aide » (`helpLines`) : les commandes du préréglage, puis « Avec les applications : … »,
    celles que les applications présentes acceptent (`acceptedCommands`, applications d'une
    question comprises).
  - Les lignes d'une loi (`binomiale`, `P(X ⩽ 4)`, K12a) : la conduite rend les grandeurs du
    registre (`quantities`, avec `fullPrecision`) ; `dressLawLines` (`quantities.ts`) réécrit à
    7 chiffres chaque valeur que le dessin arrondit à 3 décimales (`P(X ⩽ 4) ≈ 0,8497317`,
    `P(X = 10) = 5,9049 × 10⁻⁶`, Q-K12-1 (a)). `P(X ⩽ 4)` sans loi : « X n'a pas de loi :
    définis-la d'abord, par exemple binomiale X 10 0,3. » (la phrase de la conduite citait
    `.normale`) ; l'usage d'une commande de loi perd son point (« binomiale X 10 0,3 »).
    `C(10 ; 3)` au lycée : « Pour une combinaison, écris 3 parmi 10. » (au lieu de « Les
    points… ») ; n!, `3 parmi 10` et `\binom{10}{3}` calculent, exacts.
- **Les cases des autres applications** (B2, Q-B2-1) : une valeur tapée dans une case (k, a, b de
  Fonctions, une borne de Tableau, une case de la grille de Statistiques) passe elle aussi par la
  conduite, par son aperçu (`readValue` de `calculs.ts` : rien n'est rangé). Un point, une
  construction, un terme de suite, une définition, une commande, une grandeur n'y sont pas des
  nombres (« k doit être un nombre. ») ; une erreur de calcul garde sa phrase (« Division par
  zéro »). Les **questions que l'application écrit elle-même** (`.tangent f(x) en a`,
  `.integrate`, `.variations`, `.tabulate`, la ligne des statistiques, la relecture d'une
  coordonnée exacte) vont au registre en direct, comme le graphe et le tableau de l'Atelier
  (`grapheur/registry-questions.ts`, `atelier/tabulate.ts`) : elles lisent ses champs rangés
  (`points`, `tabulation`, `quantities`), que la conduite ne rend pas.
- **État** (`storage.ts`) : dans le `localStorage` (`chiphre-calculatrice`), un état par
  préréglage (application ouverte, 100 lignes, `Ans`, les noms, les cases de Hasard, de
  Statistiques, de Probabilités et, au lycée, de Statistiques à deux variables et de Résoudre) ; relu par Zod ligne par ligne,
  chaque formule passée par `isSafeLatex` (elle est rendue en `{@html}`). Rien ne part au serveur.

_Vérifié le 2026-12-08._

## Les noms (K7)

Au collège comme au lycée (décision 13 révisée). La calculatrice a **sa** mémoire des objets
(ADR 0048) : la classe commune `ObjectMemory`, rangée par la conduite (depuis B1 ; avant, par
le geste commun appelé en direct). Une ligne est d'abord lue par `readDefinitionLine` (après
`withCallNotation` : `u_{n+1} = …` se lit `u(n+1) = …`) ; une définition passe les refus de la
calculatrice (`keepRefusal`), puis l'aperçu de la conduite (son `plan` dit si elle remplace :
`confirmOf`), puis `runInput` la range ; pas prête, elle est retirée (`undoUnready`). La
relecture du navigateur (`restoreNames`) appelle encore le geste commun en direct.

- **Gardés** : des valeurs (`a = 5`, `a_1 = 2`), des fonctions (`f(x) = 2x + 3`, `f(t) = …`) et,
  quand l'application Suites est là (K10a, `keepRefusal(…, sequences)`), des suites.
  La ligne s'écrit dans l'historique avec « Gardé dans la mémoire. » (ou « Remplacé… ») ; `Ans`
  ne change pas. Un nom changé change ceux qui le citent (la mémoire recalcule).
- **Refusés** : les suites sans l'application Suites, les listes, l'ensemble après « sur », les morceaux, les points
  (avant les listes : `A = (0;0)` est un point), les grandeurs ; `x = 3`, `f(x, y) = …` et les
  autres refus de la conduite, mot pour mot ; plus de
  `MAX_NAMES` (30) noms.
- **Un nom qui en cite un inconnu** (`b = c + 1`, Q-K7-4) : refusé (« « c » n'a pas de valeur :
  définis d'abord c. »), rien n'est gardé ; un nom redéfini ainsi reprend sa définition d'avant.
- **`f(x) = …` sur une f gardée** (décision 32) : `runCalculsLine` rend `confirm` ; l'écran
  demande sous la saisie (« f est déjà définie : … », « Remplacer f » / « Annuler »), sans fenêtre.
  « Remplacer f » rejoue la ligne avec `replace: true` ; la question ne vaut que pour la ligne
  du champ : corrigée, elle se ferme (revue de K7). Une valeur se remplace sans demander ; la
  même formule retapée ne demande rien. Une suite aussi (K10-N5, `sequenceChanged`) : relation,
  mode ou premier terme changés, comparés écrits comme le champ les montre (`fieldLatexOf`). « Résoudre » (K9-N4) s'y ajoute quand l'application est
  là : la ligne devient `résoudre f(x) = 0`, f reste.
- **Degrés** (Q-K7-1) : en DEG, le corps de chaque fonction gardée, et chaque valeur gardée, est
  relu par `inAngleUnit` (la lecture du registre), sa lettre comptée comme un nombre :
  `h(x) = cos(x)`, `h(60)` → 1/2 ; `a = sin(30)`, `a` → 1/2 ;
  `k(x) = arccos(x)`, `k(1/2)` → 60. Fait dans le contexte que la calculatrice donne
  (`contextOf`, et `readContext` de la session de la conduite, appliqué à chaque calcul du
  registre et à chaque remplacement d'un nom par sa formule : `intégrer f`, `dériver f`,
  `tabuler f`), donc pour les calculs comme pour les commandes ; l'Atelier, qui ne donne pas
  d'`angleUnit`, ne change pas.
- **Bande « Mémoire »** (Q-K7-2, `CalculsApp.svelte`) : au-dessus de l'historique, chaque nom
  avec sa définition (`nameChipsOf`, `fieldLatexOf`) ; le toucher l'insère (`f(▢)` pour une
  fonction), ✕ l'efface avec ce qui le cite (`removeWithDependents`). « Tout effacer » ne touche
  pas aux noms.
- **Gardés** (Q-K7-3) : page publique, dans l'état du préréglage, en lignes de texte
  (`savedNamesOf`, qui ne garde pas une ligne de plus de 500 caractères : la borne de Zod
  ferait tomber toutes les autres) relues par le même geste (`restoreNames`) — une ligne forgée, trop longue ou
  refusée tombe, trop imbriquée aussi (`SecurityError` du parseur rattrapée : sinon la
  calculatrice ne s'ouvrait plus), puis ce qui n'est pas prêt. Une ligne tapée trop imbriquée
  est refusée (« Cette ligne ne se lit pas. ») au lieu de lever. Dans une question : le temps de la question, comme
  l'historique (une mémoire par panneau).

_Vérifié le 2026-12-08._

## Le clavier (K2)

- **Jamais le clavier de MathLive** sur la saisie : `NaturalField` reçoit `mathliveKeyboard={false}`
  (`mathVirtualKeyboardPolicy = 'manual'`, icône ⌨ cachée) ; le clavier du téléphone ne s'ouvre pas
  non plus (MathLive écoute un élément `inputmode="none"`). Les touches passent par
  `NaturalField.press(action)`, qui insère comme une frappe (un opérateur finit le mot et sort d'un
  dénominateur simple). Les touches ne prennent pas le focus (`pointerdown` empêché).
- **Exposant au clavier de l'ordinateur** (V357, `leaveNumberExponent`,
  `src/lib/atelier/leave-exponent.ts`) : un nombre
  reste en haut en entier, signe et virgule compris (`2^20`, `2^-3`, `2^0,5`) ; ce qui suit redescend
  seul (`2^20+1` → 2²⁰ + 1, `x^2+1` → x² + 1). Un exposant avec une lettre (`x^n+1`) ou rempli aux
  touches dessinées (▢^▢) se quitte par →. `smartSuperscript` de MathLive est coupé : il sortait
  après un seul chiffre (« 2²0 »).
- **Contenu** (`keyboard.ts`) : pavé fixe 4 × 6 (`fixedPad` : 7 8 9 ( ) ⌫ · 4 5 6 × ÷ ▢/▢ · 1 2 3
  - − x · 0 , ×10ⁿ Ans ↵), la touche de l'application en accent (`x` au lycée ; « ÷ reste » au
    collège, qui apporte le modèle `diviser ▢ par ▢`, x restant dans « Outils › Lettres » ; ⇥ dans Statistiques, `n` dans Suites) ; bloc de 12 touches par préréglage en Calculs, propre à l'application en Statistiques (3 touches de grille), Résoudre et Suites (`appBlock`) ; « Outils » par familles (liste à hauteur fixe sur téléphone, au plus `min(21rem, 40dvh)` sur ordinateur, qui défile dedans sans recouvrir la saisie, V229)
    (`toolFamilies` : commandes acceptées, comparer, trigonométrie, puissances et racines,
    probabilités au lycée — n! et `k parmi n`, modèle à trous `\binom{▢}{▢}`, Q-K12-3 (a), puis
    « ~ » (`\sim`) quand les lois sont là (`binomiale` acceptée, outil 117) —,
    lettres).
    Ni appui long, ni « 2nde ».
- **Selon l'appareil** (`CalculsApp.svelte`, `matchMedia`) : au doigt (`pointer: coarse`), le
  clavier entier sous la saisie, ⌄ le cache, « Clavier » le rend, RAD / DEG et « Tout effacer »
  dans sa barre fine ; tablette à l'horizontale (≥ 768 px), saisie à gauche et clavier à droite,
  sans refaire le champ (la saisie survit à la rotation). À la souris : les 12 touches sous la
  saisie avec leur raccourci en petit (`sqrt`, `^2`, `abs`…), « Pavé » ouvre le clavier entier.
- **Téléphone couché** (`pointer: coarse`, paysage, moins de 600 px de haut) : le clavier entier
  est plus haut que l'écran, il est donc **replié au départ** (saisie et historique seuls) ;
  « Clavier » l'ouvre **à la place de l'historique** (caché, son défilement gardé), la saisie
  reste visible au-dessus. Toucher la saisie ne l'ouvre pas : la saisie remontait sous le doigt
  et le même toucher tapait la touche arrivée là. **Entrée replie le clavier** : la réponse (ou le refus)
  se voit dans l'historique, « Clavier » le rouvre pour le calcul suivant. Disposition `wide` de `CalculatorKeyboard` : barre
  fine et 12 touches à gauche (RAD / DEG et « Tout effacer » sur leur propre rangée), pavé à
  droite, quatre rangées de 44 px. Le téléphone qui se couche replie le clavier, celui qui se
  redresse le rend ; la saisie survit. Tient dans 320 px de haut (iPhone SE, panneau d'une
  question compris).
- **Raccourcis** : chaque raccourci affiché donne la touche (test de composant) ; `abs`, absent de
  MathLive, est ajouté au seul champ de la calculatrice (`CALCULATOR_SHORTCUTS`, prop
  `extraShortcuts` de `NaturalField`).
- Entrée répétée sur une ligne refusée ne la remet pas dans l'historique (`isRepeatedRefusal`) ;
  ↑ après un refus rend la ligne d'avant, pas celle déjà affichée (`recall` de `NaturalField`).

_Vérifié le 2026-12-08._

## Dans une question (K3)

- **Réglage du prof** : `options.calculator = { preset, apps }` du modèle (colonne jsonb
  `options`, recopiée par l'instance). Le prof règle le préréglage et les applications, rien
  d'autre (`CalculatorOptionEditor.svelte`, sous le menu « Intention » dans l'éditeur ; Lycée
  proposé d'office si tous les niveaux du modèle sont au lycée (Collège sinon, le prof change), toutes les applications cochées au départ ;
  celles pas encore construites se cochent, marquées « (bientôt) »).
- **Validation** (`question.ts`) : `calculatorOptionSchema`, strict, branché dans `optionsSchema`
  (API) et la version stricte des modèles : préréglage parmi deux, applications du préréglage,
  au moins une, sans doublon. À la lecture, `readCalculatorOption` est indulgente : application
  inconnue ou retirée ignorée, valeur fausse → pas de calculatrice, la question s'affiche.
  L'élève ne voit que les applications construites (`questionApps`) ; aucune → pas de bouton.
- **Où le bouton apparaît** : prop `showCalculator` de `FlashCard` et `QuestionCard`, passée par
  les formes où l'élève répond — Flash-cards, Saisie, révision (SRS), évaluation
  (`TestInteractive` ; l'évaluation notée ne reçoit que la question publique : `toPublicQuestion`
  y recopie le réglage relu par `readCalculatorOption`, préréglage et applications seuls,
  `toDisplayInstance` le rend aux `options`) — et par les aperçus du prof (onglets Flash-card et Contrôle blanc,
  aperçu de l'éditeur). Jamais au verso (`hidden` quand la carte est retournée), ni dans les
  vignettes du catalogue, « En classe » ou les combats. Carte de cours dans `QuestionCard` : pas
  de bouton (son verso est dans la même carte).
- **Composants** : `QuestionCalculator.svelte` (léger : bouton, Ctrl + K, insertion) charge
  `QuestionCalculatorPanel.svelte` à la première ouverture, rendu par portail dans `body` (une
  carte retournable est transformée : `position: fixed` y serait relatif à la carte).
  - ≥ 1024 px : panneau de 24 rem à droite ; la page se décale (`body.calculatrice-panneau`,
    jamais par-dessus) ; chaque ligne de l'historique se copie (prop `lineActions` de
    `CalculsApp`, au survol, la dernière toujours).
  - Sinon : plein écran ; « ▾ Question », glisser vers le bas ou Échap → barre repliée en bas
    (`body.calculatrice-barre`) : dernière saisie à gauche (la toucher rouvre), dernière valeur
    à droite (la toucher copie ; deux valeurs → « Valeur exacte » / « Valeur approchée », ou
    « Écriture décimale » quand c'est `=`).
  - **En séance plein écran** (`/automaths/test`), la série est un calque fixe
    (`.series-fullscreen`, z-50) que les marges du `body` ne bougent pas : le calque s'arrête au
    bord du panneau (`right: 24rem`) ou garde la place de la barre en bas ; la barre est en z-50,
    par-dessus lui (E121 ; `e2e/verifs/calc-plein-ecran.spec.ts`).
  - Une calculatrice **neuve par question**, rien dans le navigateur ; fermée ou repliée, elle
    reste montée (la saisie en cours survit).
- **Copie** (`copyChoices`) : dans le dernier champ réponse touché de la carte, sinon le premier ;
  case à trous sans curseur → la première case vide ; `insert` de MathLive puis un `input`. Sans
  champ réponse (carte de cours), pas de copie. Une réponse en texte, un refus, l'aide : rien.
- **Ctrl + K** : la dernière calculatrice montée dont le bouton se voit (l'aperçu garde ses
  onglets cachés montés).
- **Boutons flottants** marqués `data-sous-calculatrice` (compagnon) : masqués
  tant qu'elle est ouverte (`body.calculatrice-ouverte`) ; « Signaler » du serveur de dev
  (`data-au-dessus-de-la-barre`) remonte au-dessus de la barre.

_Vérifié le 2026-12-08._

## Division euclidienne et facteurs premiers (K6, collège)

Deux commandes du registre, sans mémoire (`divide.command.ts`, `decompose.command.ts`, calcul
dans `mathAST/eval/integer-arithmetic.ts`), aussi dans l'Atelier (rubrique « calculer »). Au
lycée de la calculatrice : refusées (décision 13).

- `diviser 17 par 5` → `17 = 5 × 3 + 2`, note « quotient 3, reste 2 » ; `décomposer 360` →
  `2³ × 3² × 5` ; un nombre premier se rend lui-même avec « 17 est un nombre premier. » ;
  `décomposer 1` → la phrase « 1 n'a pas de facteur premier. ». `Ans` ne change pas.
- **Argument** (Q-K6-3) : tout calcul qui vaut un entier (`12 × 30`, `Ans`, `a` gardé) ;
  `integer-argument.ts` calcule d'abord la valeur approchée, puis l'exacte (l'exacte de
  `2^(10^9)` gèlerait). Les noms de part et d'autre de « par » : `dividedArgument`
  (`context-arguments.ts`). Borne 10¹² comprise (un million de diviseurs essayés au plus).
- Refus d'une phrase : diviser par 0, nombre non entier ou négatif, au-delà de 10¹², forme sans
  « par ».

_Vérifié le 2026-12-08._

## Hasard (K4, collège)

- **Où** : `hasard.ts` (tirages, simulation, refus), `HasardApp.svelte` (écran). Le tirage reste
  à la calculatrice : rien ne passe par le registre (décision 17). `simuler` tapé dans Calculs
  au collège renvoie vers l'application (« Les simulations se font dans l'application Hasard. ») ;
  le registre ne simule qu'avec des listes nommées.
- **Tirer au hasard** : un entier entre a et b, bornes comprises (au plus 10⁹ en valeur absolue) ;
  « Lancer un dé », « Lancer une pièce ». Les huit derniers tirages restent à l'écran, le plus
  récent en gros, avec leur origine (« dé », « entre 1 et 6 »).
- **Simuler** : un dé, une pièce, la somme de deux dés (issues 2 à 12), une urne (8 couleurs au
  plus, 0 à 1000 boules chacune, **tirages avec remise**). Répétitions : 10, 100, 1000, 10 000
  ou tapées, de 1 à 100 000 (au-delà, refus qui dit la borne ; 10 000 en ≈ 50 ms, non vérifié le 2026-12-08). Résultat :
  tableau issue / effectif / fréquence (exacte jusqu'à quatre décimales, sinon `≈` arrondie ;
  une issue sortie mais trop rarement pour l'arrondi : `< 0,0001`, jamais `≈ 0`), ligne Total ; toucher une issue fait suivre sa fréquence au fil des répétitions
  (`buildRunningFrequencyScene` de `ubumark/utils/simulation-scene.ts`, 500 points au plus,
  cadre de 0 à 1, dessiné par `StatChart`).
- ⚠️ **Aucune probabilité théorique** : ni dans le tableau, ni sur le graphique (la scène
  « selon n » a une droite de référence **facultative**, absente ici).
- **Réglages** (expérience, n, urne, a et b) gardés **tels que tapés** : page publique dans le
  `localStorage` (champ `hasard` de l'état du préréglage, textes bornés à 20 caractères, relus
  par Zod, abîmés → ceux de départ) ; question : le temps qu'on y est. Les tirages et la dernière
  simulation ne sont pas gardés.
- **Lecteur d'écran** : deux zones `aria-live` courtes et cachées, le dernier tirage seul
  (relu même s'il est égal au précédent) et une phrase « Simulation faite : … » ; le tableau et la
  liste des tirages ne sont pas annoncés en bloc.
- Refus d'une phrase (K4-E1) : bornes non entières, a > b, n nul ou non entier, urne vide, couleur
  sans nom, deux couleurs du même nom, nombre de boules non entier.

_Vérifié le 2026-12-08._

## Fonctions (K8)

- **Où** : `fonctions.ts` (liste, outils, habillage), `FonctionsApp.svelte` (écran) ; branchée dans
  la coquille et dans le panneau d'une question (`QuestionCalculatorPanel`, copie Q-K8-5).
- **Liste** (Q-K8-1 (a)) : les fonctions de la mémoire des noms, celles de Calculs
  (`curveFunctionsOf`) ; tracées par le grapheur (un `GrapheurStore` à l'application) avec leur
  corps du contexte de calcul (`contextOf`, noms remplacés, lu en degrés en DEG : K8-N4). Œil =
  courbe cachée (non gardé d'une visite à l'autre) ; toucher une fonction la choisit ; « + Fonction »
  ouvre la case `g(x) = ▢` (première lettre libre de f, g, h, k, m, p…), « Modifier » la même case
  pour f. La ligne `g(x) = …` passe par `runCalculsLine` : mêmes refus, même « Remplacer f ? ».
- **Courbe** : `GraphSVG` avec `analysisMarks={false}` (aucune marque d'office, Q-K8-4 et K8-L3) ;
  la fonction choisie porte le point glissant de l'Atelier (`reading`), qui lit l'image (K8-N2),
  posé seulement quand on touche la courbe et retiré quand on touche ailleurs (`readingOnTouch`),
  avec une seule étiquette au point, `f(−6) = 33` (David, 2026-12-06) ;
  « Ajuster » au premier tracé ; boutons ± / maison / Ajuster, RAD / DEG au lycée.
- **« Sur la courbe »** (lycée) : zéros, minimum / maximum, antécédents de k, intersection,
  nombre dérivé et tangente, intégrale, sur la fonction choisie. Les cases (k ; a ; a puis b) se
  tapent l'une après l'autre dans la saisie (le `NaturalField` et le clavier de la calculatrice).
  `runCurveTool` tape au registre la ligne d'un élève, **avec le contexte de la calculatrice lu
  en radians** (en DEG, les corps y sont déjà convertis ; `.solve` ne range aucun point pour une
  réponse en degrés) : `.solve f(x) = 0 | k | g(x) dans ]a ; b[` (fenêtre arrondie vers
  l'extérieur, `outwardBounds`), `.variations f(x) dans …`, `.tangent f(x) en a`,
  `.integrate f(x) de a à b`. Une case (k, a, b) est d'abord lue par le registre dans l'unité
  choisie (valeur exacte pour le titre, valeur pour le dessin ; en DEG, une case trigonométrique
  passe par sa valeur).
- **Résultat** : points rangés de la réponse, seuls ceux de la fenêtre (Q-K8-3 (a)), **12 au
  plus** (« Trop de points : resserre la fenêtre. », K8-L1) ; aucun → « Aucun zéro / extremum /
  antécédent de k / point d'intersection dans la fenêtre. » (K8-L2, aussi depuis
  `EQUATION_UNSOLVED` et `VARIATIONS_UNSUPPORTED`) ; les autres refus du registre, mot pour mot
  (K8-E1). Extremum (Q-K8-6) : « maximum » ou « maximum local » d'après l'étude de f sur tout
  son ensemble (`.variations f(x)` sans `dans`) ; à défaut, « maximum sur la fenêtre » ou
  « maximum local » d'après la fenêtre. L'intégrale tient sur une ligne, sans titre au-dessus :
  `∫₀² f(x) dx = 8/3 ≈ 2,666667` (V239). Chaque coordonnée est habillée comme Calculs (décision 14) : l'exacte et son
  approchée à 7 chiffres, que le registre donne en relisant l'écriture exacte (`fullDecimal`) ;
  l'approchée seule quand l'exacte manque. Marques sur le dessin (`overlay`), droite y = k,
  tangente et aire par le grapheur (`tangentAt`, `integral` de la fonction).
- **Copie** (Q-K8-5) : dans une question, chaque ligne propose exacte / approchée (l'extremum :
  sa valeur ; l'intersection : le couple).
- **Tableau de valeurs** (collège et lycée ; phase 0 « Tableau de valeurs », Q-TV-1 (a) et
  Q-TV-2 (a)) : deux onglets, « Courbe » et « Tableau ». `tableau.ts` (`runTable`) pose
  `.tabulate f de A à B pas S` au registre, une fois par fonction dont l'œil est ouvert (une
  colonne chacune, toutes aux bornes de la première), avec le contexte de « Sur la courbe »
  (`questionContext`, radians sur les corps convertis : en DEG, sin 30 = 1/2). Cases Début / Fin /
  Pas tapées dans la saisie ; vides = bornes du registre (−5, 5, pas 1, ou l'intervalle fermé de
  f) ; une borne seule tapée prend l'autre au registre. Chaque image : l'exacte (`latex` de la
  case), puis l'approchée du registre (4 décimales) ; une fraction, que le registre laisse sans
  arrondi (Q-C8c-1), reçoit son écriture décimale par division posée (`= −0,2`) ou arrondie à
  4 décimales (`≈ −0,3333`) ; en DEG, une exacte qui garde un sinus ne se montre qu'en approchée
  (Q8). Sans valeur : « — » et la raison du registre ; pas qui ne tombe pas juste : la note du
  registre ; refus (200 lignes, pas nul, fin avant le début, lettre sans valeur) : la phrase du
  registre, au-dessus du dernier tableau sans refus, qui reste affiché. Une case ne porte qu'un
  nombre (« Fin : écris un seul nombre. » pour `1 pas 2`) ; « Par défaut » rend la borne du
  registre (une case vide ne se valide pas). Approchée trop petite pour 4 décimales : notation
  scientifique. L'image choisie pour la copie est retenue par fonction et abscisse. Coût : celui
  du registre, 10 à 85 ms pour 200 lignes d'une fonction courante, ~3 s pour `e^x cos x` (mesures non vérifiées le 2026-12-08). Dans une question, une image touchée propose exacte / approchée (TV-N3). Pas de
  colonne f′ (décision 15). Le tableau des termes d'une suite : application Suites, plus bas.

_Vérifié le 2026-12-08._

## Statistiques à une variable (K11a)

- **Où** : `statistiques.ts` (grille, ligne posée, habillage, graphiques), `StatistiquesApp.svelte`
  (écran) ; branchée dans la coquille et dans le panneau d'une question. Deux variables (point
  moyen, ajustement) : section suivante.
- **Données** : une grille « Valeur | Effectif » ; la colonne Effectif entièrement vide = une liste
  simple (chaque ligne compte 1), sinon chaque valeur demande son effectif. La case choisie
  s'écrit dans la saisie de la calculatrice (`NaturalField`, clavier de la calculatrice :
  décimaux, fractions, √, π). Touches (décision 27) : bloc « Ligne suivante », « Case → »,
  « Effacer la ligne » (`appBlock(preset, 'statistiques')`), ⇥ à la place de la touche de
  l'application dans le pavé (`fixedPad(preset, 'statistiques')`), action `{ kind: 'grid' }` que
  `CalculatorGrid` traite elle-même (`press`) sans la passer au champ. ↵ (décision 28) et Entrée : le Résumé. Au clavier de l'ordinateur :
  Tab = Case →, Maj + Entrée = Ligne suivante (pris avant le champ, `onkeydowncapture`). Avant
  chaque changement de case, la saisie est écrite dans sa case (`commitField`) : Tab frappé
  juste après un chiffre arrive avant l'`input` du champ. Au doigt, ⌄ cache le clavier pour voir
  la grille. 200 lignes au plus (`MAX_ROWS`).
- **Ligne posée** (`statsLineOf`) : `.stats v1 ; v2 ; … [: e1 ; e2 ; …]`, les lignes vides sautées ;
  une case qui n'est pas un nombre écrit (lettre, `;`, case à trous vide) est marquée et choisie,
  « Écris un nombre. » (K11a-E1), trop imbriquée aussi (`SecurityError` du parseur rattrapée,
  L150) ; aucune donnée : « Entre au moins une valeur. » ; les autres
  refus du registre mot pour mot (effectif négatif, total nul).
- **Résumé** (décision 16) : collège = effectif total, moyenne, médiane, minimum, maximum,
  étendue ; lycée = en plus Q1, Q3, écart interquartile, écart type (ni variance ni déciles,
  décision 10). **Écriture** (Q-K11-1 (a), exception à la décision 14) : la décimale seule,
  7 chiffres significatifs, `=` si elle tombe juste, `≈` sinon (`Moyenne ≈ 11,85714`). Les
  chiffres viennent de la fraction du registre (`fraction` des `quantities`, C8a bis), par une
  division posée sans flottant ; sans fraction (écart type d'une variance non carrée), du
  flottant, toujours `≈`. Chaque ligne se copie dans une question (`=` : « Valeur exacte »,
  `≈` : « Valeur approchée »).
- **Tableau** (Q-K11-2 (a)) : valeur / effectif / fréquence en % / effectif cumulé, rangé par
  valeur, valeurs égales réunies : `frequencyRows` du registre, même écriture.
- **Grille** : `CalculatorGrid.svelte`, partagée avec la loi d'un tableau de Probabilités (sortie
  de `StatistiquesApp.svelte` à K12b) : colonnes, nombre de lignes, bouton du calcul, case marquée
  et refus donnés par l'application ; touches de grille du clavier (`app="statistiques"`).
- **Graphiques** : diagramme en bâtons (bloc « barres » fabriqué, `parseStatChartContent`, dessiné
  par `StatChart` avec `sticks` : des bâtons fins, `asSticks`, V241 ; les barres des exercices ne
  changent pas), pas au-delà de 40 valeurs différentes (`MAX_BARS`) ; boîte à moustaches au
  lycée (bloc « boite-a-moustaches » avec les cinq nombres du registre, rien de recalculé).
- **Gardée** : page publique, champ `statistiques` de l'état du préréglage (cases telles que
  tapées, 200 caractères au plus, liste blanche `isSafeLatex` : elles sont rendues en `{@html}` ;
  abîmée → grille vide) ; question : le temps de la question.
- **`stats` tapé dans Calculs** (décision 22) : accepté dès que Statistiques est là, réponse du
  registre mot pour mot (variance et déciles compris, non vérifié le 2026-12-08 : ce que le registre
  répond relève de [statistiques.md](statistiques.md)). `ajustement` : lycée seulement.

_Vérifié le 2026-12-08._

## Statistiques à deux variables (K11b, lycée)

- **Où** : `deux-variables.ts` (grille, ligne posée, habillage, nuage), `StatistiquesDeuxVariables.svelte`
  (écran) ; au lycée seulement (décision 11), deux boutons « Une variable » / « Deux variables »
  en haut de `StatistiquesApp.svelte` (K11b-N1). Au collège, des réglages restés ouverts ne
  s'ouvrent pas.
- **Données** : la grille de K11a (`CalculatorGrid`), colonnes « x | y » (`value` = x, `count` =
  y), mêmes touches, 100 lignes au plus (`MAX_PAIRS`, la limite du registre et du bloc
  « nuage »). ↵ : le Résumé.
- **Ligne posée** (`fitLineOf`) : `.linreg x1 ; x2 : y1 ; y2` (nom interne de `.ajustement`) ;
  lignes vides sautées ; une ligne à moitié remplie marque sa case vide (« Il manque y sur cette
  ligne. ») ; case non numérique : « Écris un nombre. » ; moins de deux points : « Entre au moins
  deux points. » ; abscisses toutes égales : la phrase du registre.
- **Résumé** (K11b-N3, Q-K11b-2 (a)) : la droite (`y ≈ 3,685714x + 7,933333`, `=` quand a et b
  tombent juste, `1x` et `+ 0` effacés : `equationOf`), puis a, b, abscisse et ordonnée de G, r
  (absent si les y sont tous égaux), écrits comme le Résumé à une variable (`shownQuantity`, 7
  chiffres). Chaque ligne et l'équation (`y=…`, sans `≈`) se copient dans une question.
- **Prévoir** (K11b-N4, Q-K11b-1 (b)) : « x connu » ou « y connu », puis une case (bouton qui
  s'écrit dans la saisie, comme les cases de Probabilités) ; la prévision part avec la droite
  (`.linreg … ; x = 8`) et revient rangée (`predictions`, V188) : `y ≈ 37,41905
(extrapolation)`, copiable ; pente nulle : la phrase du registre (« tout x convient ») ; case
  illisible : « Écris un nombre. », le Résumé reste.
- **Nuage** : bloc « nuage » fabriqué (`chartOf` : points, `ajustement: affine`, `indicateurs:
point moyen`, `prévoir:` de la case) ; le bloc calcule sa droite avec les mêmes fonctions que le
  registre (`ubumark/utils/scatter-lines.ts`). Une case calculée (`sqrt(2)`) passe par `readValue`
  pour son nombre ; un nombre que le bloc n'écrit pas : pas de dessin, une phrase.
- **Gardée** : champ `deuxVariables` de l'état du préréglage Lycée (`open`, `rows`, `axis`,
  `given` ; cases en liste blanche `isSafeLatex`, abîmé → « Une variable », grille vide), à part
  de la grille à une variable ; question : le temps de la question.
- Pas d'écran pour le changement de variable (`z = ln(y)`, décision 16 : sur modèle réel).

_Vérifié le 2026-12-08._

## Probabilités (K12a et K12b, lycée)

- **Où** : `probabilites.ts` (cases, ligne posée, habillage), `ProbabilitesApp.svelte` (écran) ;
  branchée dans la coquille et dans le panneau d'une question.
- **Cases** (décision 19) : Binomiale (n, p) ou Géométrique (p), puis « Question » (`P(X ⩽ 4)`,
  `P(X = 5)`, `P(X ⩾ 3)`, `P(2 ⩽ X ⩽ 5)`, quatre modèles à trous au-dessus de la saisie) et
  « Seuil » (0,95 → `seuil P(X ⩽ k) ⩾ 0,95`). Les cases sont des boutons, comme Début / Fin / Pas
  de Fonctions : toucher l'une l'écrit dans la saisie (`NaturalField`, clavier de la calculatrice),
  ↵ la valide (n validée ouvre p si p est vide, et p validée ouvre n si n est vide) ; « Vider la case » efface une question ou un seuil.
  La variable est toujours X.
- **Ligne posée** (`runLaw`) : `.binomial X n p ; seuil … ; P(…)` (ou `.geometric X p ; …`), au
  registre en direct comme les autres questions d'une application (Q-B2-1 (a)) ; n, p et le seuil
  passent par `readValue` (fraction, pourcentage, nom de Calculs : `q` gardé vaut 0,25). Un « ; »
  dans une case est refusé (il glisserait une option de plus). Refus du registre mot pour mot, la
  case en cause marquée (retrouvée en relançant la loi seule, puis avec la question) ; n et p
  vides : rien à montrer.
- **Écran** : la phrase (`X suit B(10 ; 0,3)`), E, V, σ, la réponse et le seuil réécrits à
  7 chiffres (`dressLawLines`), puis le tableau et les bâtons du registre (`StatChart`, scène du
  registre sans ses lignes arrondies). Le tableau garde les 3 décimales du dessin ; son titre
  (`Loi de X : B(20 ; 0,3)`) tient sur une ligne, quitte à élargir le tableau (V238). Dans une
  question, la réponse (valeur approchée ou exacte) et k se copient. Une valeur qui ne tombe pas
  juste copie aussi sa fraction quand elle est courte (K12c, dénominateur de 6 chiffres au plus,
  `MAX_COPIED_DENOMINATOR`) : E = 5/3 → « exacte » (`\frac{5}{3}`) et « approchée » (1,666667) ;
  au-delà (B(10 ; 0,3)) ou σ irrationnel, l'approchée seule ; une décimale exacte, un bouton.
- **Tableau** (K12b, Q-K12-2 (a)) : la grille Valeur | Probabilité (`CalculatorGrid`, 12 lignes
  au plus comme le bloc « loi », `MAX_TABLE_ROWS`) ; « Calculer » (↵) pose
  `.distribution X v1 ; v2 : p1 ; p2` au registre (`runTableLaw`) : la phrase, puis E, V, σ,
  exactes quand elles le sont (`E(X) = 21/10 = 2,1`), sinon à 7 chiffres, chacune copiable dans
  une question. Une case « Question » sous la réponse (K12c, mêmes modèles à trous) : la toucher
  remplace la grille par la saisie ; la question part avec la loi
  (`.distribution X … : … ; P(X ⩾ 2)`), le bloc calcule la somme exacte
  (`P(X ⩾ 2) = 1/2 = 0,5`), copiable ; une loi déjà calculée suit la question validée ou vidée.
  Question refusée (mal écrite, `P(X > 1 | X > 0)`) : la case Question marquée, la phrase dite
  sans le préfixe « probabilités : » du bloc (de même pour la binomiale). Une case qui n'est pas un nombre écrit (`cellText` de Statistiques : ni lettre,
  ni « ; », ni « : ») ou une valeur sans sa probabilité est marquée ; somme ≠ 1, valeur en
  double… : la phrase du registre mot pour mot. Une case modifiée efface le résultat.
- **`binomiale`, `géométrique`, `loi` tapés dans Calculs** (décision 22) : acceptés dès que
  Probabilités est là ; la loi est retenue (`P(X ⩽ 4)`, `E(X)` tapés ensuite), pas gardée au
  rechargement. `P(X ⩽ a)` après `loi` : la somme exacte du bloc (K12c,
  `P(X ⩽ 2) = 7/10 = 0,7`, à 7 chiffres quand elle ne tombe pas juste).
- **Gardée** : champ `probabilites` de l'état (cases telles que tapées, 200 caractères, liste
  blanche `isSafeLatex` ; abîmées → cases vides ; la grille du tableau dans `rows`, abîmée →
  grille vide, les cases restent) ; question : le temps de la question.
- **Valeurs sans arrondi** : le registre les rend depuis K12a (`LawScene.indicatorValues`,
  [statistiques.md](statistiques.md)) ; `shownQuantity` (`quantities.ts`, sorti de
  `statistiques.ts`) écrit la fraction par une division posée, le flottant à défaut (fraction
  au-delà de 400 chiffres, écart type irrationnel).

_Vérifié le 2026-12-08._

## Résoudre (K9a, K9b, lycée)

- **Où** : `resoudre.ts` (ce que la calculatrice fait autour du registre), `ResoudreApp.svelte`
  (écran) ; branchée dans la coquille et dans le panneau d'une question. Décision 20, phase 0 de
  K9 validée le 2026-12-06 ; systèmes 2 × 2 en K9b (phase 0 validée le même jour), résolus par
  le registre.
- **Une seule voie** : l'application envoie la ligne de Calculs `résoudre <équation> dans
[de ; à]` (`solveLineOf`) à `runCalculsLine` ; la commande tapée dans Calculs prend le même
  chemin. Réponse du registre mot pour mot (`S = …`, `S ≈ …`).
- **Avant le registre** (`prepareSolveLine`) : pas de signe, deux signes, deux inconnues x et y
  dans une seule équation (« ajoute une deuxième équation »), une autre lettre sans valeur (paramètre, décision 20 :
  « « a » n'a pas de valeur : définis d'abord a ») — lettres lues par `astOf` + `getVariables`,
  sans les noms de la calculatrice ni e, π, i ; une équation avec sin, cos, tan en DEG → « passe
  en RAD » (K9-N3) ; « sur » se lit « dans ».
- **Systèmes (K9b)** : la ligne se coupe aux « et », puis aux « ; » de premier niveau
  (`equationsOf`, Q-K9b-1) ; chaque équation passe les refus d'une équation seule
  (`equationRefusal`). Plus de deux équations, ou x, y et z → « Cette calculatrice résout les
  systèmes de deux équations à deux inconnues. » ; x, y et une autre lettre sans valeur → le
  refus du paramètre ; un intervalle → « Pas d'intervalle pour un système. » ; une inéquation →
  « Les systèmes d'inéquations ne sont pas dans cette calculatrice. ». Le registre reçoit
  `.résoudre ÉQ1 et ÉQ2` et refuse lui-même le reste (pas du premier degré, une seule
  inconnue). Pas de recherche entre −10 et 10 (`system`).
- **Après** (`solveOutcome`) : le registre ne trouve pas de solution exacte et rien ne borne →
  la même ligne `dans [-10;10]`, et la phrase « Valeurs cherchées entre −10 et 10… » (Q-K9-2) ;
  plus de 20 solutions → refus (K9-L3). L'approchée sous une équation : d'après les solutions
  rangées du registre (`quantities`, passées par la conduite en `fullPrecision`), 7 chiffres,
  `=` si toutes tombent juste, rien pour des entiers ni sous `S ≈` (`solutionsApprox`, Q-K9-4).
- **Écran** : les résolutions s'empilent (Q-K9-6), toucher l'une la remet dans la saisie avec ses
  bornes ou sa deuxième équation (`requestOf`) ; « + une équation » (Q-K9b-2) ouvre la deuxième
  équation d'un système : la saisie en prend une, l'autre attend sur un bouton à toucher, les
  cases « de » / « à » disparaissent, « − une équation » revient à une seule ; la première vide,
  « + une équation » la laisse à écrire, et ↵ sur la deuxième dit « Tape la première équation. »
  et y ramène la saisie (V234) ; ↵ sur la première, la deuxième vide, ouvre la deuxième ; la ligne envoyée : `résoudre ÉQ1 et ÉQ2` ; dans
  l'historique, les deux équations l'une sous l'autre, avec une accolade (`\begin{cases}`, V240) ; cases « de » / « à » (boutons qui s'écrivent dans la saisie, comme
  Probabilités ; « de » validée ouvre « à » ; l'équation en cours attend), bornes comprises, les
  deux ou aucune ; RAD / DEG ; bloc de 12 touches (= < > ≤ ≥ √ x² ln eˣ cos π Outils), sin, tan,
  |x|, e, ▢^▢ dans Outils (famille « Résoudre »). Dans une question, chaque réponse se copie.
- **Gardée** : champ `resoudre` de l'état (lycée seulement ; 50 résolutions ; bornes 200
  caractères, liste blanche, forgée → vidée) ; question : le temps de la question.

_Vérifié le 2026-12-08._

## Suites (K10a et K10b, lycée)

- **Où** : `suites.ts` (cases d'une suite, tableau, nuage), `SuitesApp.svelte` (écran) ;
  branchée dans la coquille et dans le panneau d'une question (`apps` transmis). Décision 18,
  phase 0 de K10 validée le 2026-12-06 ; seuil et somme en K10b (`.seuil`, `.somme` du registre).
- **Une seule mémoire** (Q-K10-2 (a)) : les suites sont des objets de la mémoire des noms
  (`sequencesOf`), tapées dans Calculs ou définies dans Suites. Dans Calculs (lycée, Suites
  présente : `hasApp('suites', …)`), `u(n+1) = 0,5u(n) + 3 avec u(0) = 3`, `u_{n+1} = 2u_n avec
u_0 = 3`, `v(n) = 2n + 1` sont gardées ; `u(5)`, `u_5`, `u(2) + v(3)` calculés par la conduite,
  exacte et approchée ; `tabuler u`, `évaluer v en n=3` acceptés ; `seuil u(n) < 0,01` et
  `somme u de 0 à 10` aussi (K10b, `APP_COMMANDS` : Suites seulement) ; `u(0) = 5` seul change le
  premier terme (« Premier terme changé. », `firstTermLine`). Un terme sans écriture exacte
  (`√(u(n) + 2)`) : l'approchée seule à 7 chiffres, `Ans` en pleine précision (`approximateOnly`
  de `outcomeOf`). Bande « Mémoire » : `u(n+1) = … ; u(0) = 3`, toucher insère `u(▢)` ; gardées
  dans le navigateur en lignes `u(n+1) = … avec u(0) = 3` (`savedNamesOf`).
- **Refus** : récurrence sans premier terme (Q-K10-3, `firstTermMissing` : « Donne le premier
  terme : w(n+1) = 2w(n) avec w(0) = 3. » ; l'Atelier posait u(0) = 0 en silence), ordre 2
  (`p(n+2) = …` passe à la conduite, `SHIFTED_RANK`, qui répond qu'elle ne lit que l'ordre 1),
  rang décalé, départ autre que 0 ou 1, lettre réservée, nom pris : les phrases du registre. Une
  valeur ne cite pas une récurrente (`a = u(2)` refusé, règle du registre). **Limite**
  (Q-K10-4 (b)) : `limite v` d'une explicite reste (c'est `limite 2x + 1`) ; une récurrente →
  « La limite d'une suite récurrente se conjecture avec le tableau des termes. »
  (`RECURRENCE_LIMIT`).
- **Écran** : les suites en haut (couleur, œil, « Modifier ») ; « + Suite » prend u, v ou w libre,
  trois suites au plus (`nextSequenceName`, `MAX_SEQUENCES`). Définir : « Par récurrence »
  (premier terme u₀ ou u₁) ou « Par formule », puis la saisie demande la relation, puis le
  premier terme ; une relation tapée avec son premier terme (`2u(n) avec u(0) = 2`, touche
  « avec » ou en lettres) est rangée sans le redemander (`withFirstTerm`, V230) ; la ligne de Calculs (`definitionLatex`) passe par `runCalculsLine`
  (`defineSequence`), d'où les mêmes refus et « Remplacer u ? ». Onglets « Tableau » et « Nuage ».
  Tableau des termes : `runSequenceTable`, pas 1, une colonne par suite dont l'œil est ouvert ;
  Début vide = le plus grand des premiers rangs que le registre tabule (`1/n` part de 1), Fin
  vide = Début + 10 ; un rang tapé doit être un entier (« Début : un rang entier… ») ; les cases
  sont celles de `runTable` (`tableau.ts`, qui accepte une récurrente du contexte), un terme sans
  écriture exacte en `≈ 1,4142`, un terme trop grand en « — » et sa raison. Nuage : les cases du
  tableau (`cloudsOf`, aucun second calcul) en points sur le grapheur (`overlay`, axe `n`),
  cadrés à chaque tableau (`cloudViewport`), « Ajuster ». Au survol d'un point (au doigt : au
  toucher, jusqu'au point suivant), une bulle : « n = 3 ; u(3) = 7 », le terme écrit comme dans
  le tableau (`termOf`, V242). Pas de limite ni de sens de variation
  automatiques (décision 18). Dans une question, un terme touché propose exacte / approchée.
- **Seuil et somme** (K10b, Q-K10-5 (a), Q-K10-6 (a)) : sous le tableau, la case Seuil (une
  condition sur u(n), tapée dans la saisie ; `runThreshold` passe la ligne `seuil …` de Calculs) répond
  `n = 7` et dessous les termes qui l'encadrent (la `note` du registre : « u(6) = 0,015625 et
  u(7) = 0,0078125. ») ; la case Somme (une suite au choix, rangs De / À ; `runSum`, ligne `somme …`)
  répond comme un calcul — De vide = premier rang de la suite, À vide = De + 10 (`sumDefaults`).
  Dans Calculs, `somme` est répondue comme un calcul (exacte, approchée à 7 chiffres, `Ans` la garde :
  `asCommand` faux) ; `seuil` comme une commande, sa note dessous ; les refus du registre perdent
  le point de `.seuil` / `.somme` (`SEQUENCE_USAGE`). Le calcul est celui du registre
  (`cli/core/threshold-sum.ts`, voir [mathast/README.md](mathast/README.md)).
- **Clavier** : bloc de 12 touches (Q-K10-8 : u(n) v(n) w(n) avec √ x² ▢^▢ ln eˣ π < Outils),
  touche de l'application `n` au pavé fixe (`RANK_KEY`).
- **Pas gardé** : l'œil, les cases Début / Fin, Seuil, Somme et l'onglet (comme Fonctions) ; les suites, oui,
  avec les noms.

_Vérifié le 2026-12-08._

## Pièges

- `main li` et `main p` ont leur taille de texte imposée (`app.css`, `!important`) : une
  taille propre va sur un `span` ou un `div` (dernier tirage de Hasard).

- Une écriture hors de la liste blanche de `isSafeLatex` (`\unit{…}`, `\placeholder{}`) fait
  tomber sa ligne du stockage à la relecture (une case de grille ou de Probabilités tolère, elle,
  un trou `\placeholder{}` vide : `EMPTY_HOLE`).
- L'unité des angles n'est pas gardée : le lycée rouvre toujours en radians, le collège en
  degrés (`startingAngleUnit`, décision 23).
- Aperçu du prof : la page regénère son instance au chargement, ce qui refait la carte ; une
  calculatrice ouverte avant est perdue (sonde Playwright trop rapide, 2026-12-02 ; non vérifié le 2026-12-08).

_Vérifié le 2026-12-08._
