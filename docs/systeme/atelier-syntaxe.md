---
rubrique: outils
couvre:
  - src/lib/atelier/commands.ts
  - src/lib/mathAST/cli/core/law-commands.ts
  - src/lib/mathAST/cli/core/variable-argument.ts
verifie: 2026-12-08
---

# Écrire une commande de l'Atelier

> **Référence en service** (validée le 2026-10-08, implémentée : `src/lib/atelier/commands.ts`, `src/lib/mathAST/cli/core/variable-argument.ts`, test `src/lib/atelier/__tests__/syntaxe-mots-cles.test.ts`). Revérifiée en entier le 2026-12-08 (`verifie:`). Vue d'ensemble de l'atelier : [atelier.md](atelier.md). **Décisions de David (2026-10-08)** : Q1 oui (variable devinée quand un seul choix), Q2 `en` ET `pour`, Q3 probabilités/statistiques inchangées.

## En clair

### Ce que ça fait

Dans la console de l'Atelier, une ligne qui commence par un point est une **commande** :
`.dériver`, `.résoudre`, `.limite`, `.stats`… Cette doc dit **comment on l'écrit** : où s'arrête
l'expression, comment on donne une borne, un point, une variable, un intervalle.

La difficulté de départ : dans une expression, **l'espace veut déjà dire « fois »** (`2 x` est
2 × x). Avant octobre 2026, les commandes se servaient aussi de l'espace pour séparer leurs
morceaux, et devaient deviner : `.évaluer x^2 x=3` se lisait comme l'équation x² · x = 3, et
`.intégrer x 3 a` pouvait être l'intégrale de x entre 3 et a, ou la primitive de 3ax.

La règle est maintenant : **l'expression s'arrête au premier mot-clé français**, et chaque morceau
qui suit est annoncé par son mot :

| Mot-clé                       | Sert à                            | Exemple                                          |
| ----------------------------- | --------------------------------- | ------------------------------------------------ |
| `pour`                        | choisir la variable               | `.dériver a t^2 pour t`                          |
| `de … à …`                    | donner des bornes                 | `.intégrer x de 3 à a`                           |
| `en`                          | donner un point ou une valeur     | `.évaluer x^2 en x=3` · `.limite 1/x en 0+`      |
| `dans`                        | donner un intervalle              | `.résoudre sin(x)=0 dans [0;2π]`                 |
| `avec`                        | poser une condition sur la lettre | `.simplifier x/x avec x ≠ 0`                     |
| `et`                          | séparer deux expressions          | `.équivalent (x+1)^2 et x^2+2x+1`                |
| `ordre`, `pas`, `sur`, `par`… | les autres réglages               | `.taylor e^x ordre 3 en 1` · `.diviser 17 par 5` |

Un mot-clé est un mot entier entouré d'espaces, jamais une lettre seule : il ne se confond pas
avec une variable `a` ou `t`. Après l'expression, les mots-clés se placent **dans n'importe quel
ordre** (`en 1 ordre 3` comme `ordre 3 en 1`), sauf `de` qui va avec `à`. Les **accents sont
facultatifs**, pour les commandes comme pour les mots-clés : `.integrer x de 0 a 1` se lit comme
`.intégrer x de 0 à 1`, et `de 0 a a` se lit sans peine « de 0 à a », car une borne est un seul
bloc sans espace.

**La variable se devine quand il n'y a qu'un choix** : une fonction de l'Atelier se dérive par
rapport à sa propre lettre (`f(t) = t²` → `.dériver f` dérive en t), une expression qui n'a
qu'une lettre se traite par rapport à elle, et x reste la variable quand il est là. `pour` n'est
exigé que s'il y a plusieurs lettres et pas de x : `.dériver a t^2` répond « Plusieurs lettres
(« a », « t ») : précise la variable, par exemple « .dériver … pour t ». ». Ni `e` (la constante
d'Euler) ni `i` (l'unité imaginaire) ne peuvent être une variable.

**La virgule est décimale**, partout : `1,5`. Quand il faut séparer plusieurs valeurs, c'est le
point-virgule : `.évaluer 2a+3b en a=1,5 ; b=2`, `L = 12 ; 15 ; 9`.

**Ce qui est mal écrit est refusé d'une phrase qui montre la bonne écriture** :

- l'ancienne écriture, quand elle est ambiguë : `.évaluer x^2 x=3` → « Pour remplacer x par 3,
  écris : .évaluer x^2 en x=3 » (sans ambiguïté, comme `.intégrer x^2 0 1`, elle passe encore) ;
- une fonction sans parenthèses : `ln x`, `sinx` ou `sin 2x` → « « sin 2x » : écris sin(2x) avec
  des parenthèses. » ;
- un intervalle à l'anglaise : `dans [-3,3]` → « Écris l'intervalle avec des crochets et « ; » :
  dans [0 ; 2π], pas « [-3,3] ». » ;
- deux valeurs séparées par une virgule : « Sépare les valeurs avec « ; » : .évaluer 2a+3b en
  a=1,5 ; b=2, par exemple. ».

Les **commandes de probabilités et de statistiques** (`.binomiale X 10 0,3`, `.stats L`,
`.simuler L M 100`…) n'ont pas changé : leurs morceaux sont des noms et des nombres, jamais des
expressions, donc l'espace n'y est pas ambigu. Une loi s'écrit aussi comme dans le cours :
`X ~ B(10 ; 0,5)`. Les tests et les intervalles de confiance du post-bac ont une écriture proche
de la phrase du cours : `.test p > 0,5 ; 58 sur 100 au seuil 5 %`, `.confiance p ; 58 sur 100`.

### Comment s'en servir

**L'élève** (et le prof, qui se sert de l'Atelier comme lui) :

1. Ouvrir la console et taper un point : la liste des commandes s'ouvre.
2. Taper le nom de la commande puis une espace : **sous le champ, un modèle** s'affiche, l'exemple
   de la commande, avec ses mots-clés quand elle en a (« Modèle : .intégrer x^2 de 0 à 1 »). Le
   suivre.
3. `.aide` liste toutes les commandes par rubrique, chacune avec un exemple, et rappelle en bas
   les principaux mots-clés et que les accents sont facultatifs.
4. Une ligne refusée dit quoi corriger : la phrase contient l'écriture attendue.

Quelques écritures utiles :

- `.intégrer x^2` (primitive), `.intégrer sqrt(x) de 0 à 1/2` (intégrale) ;
- `.limite (x^2-1)/(x-1) en 1`, `.limite 1/x en 0+` (côté droit ; aussi `en 0 à droite`),
  `.limite e^(-x) en +inf` ;
- `.résoudre 2x+y=5 et x-y=1` (système de deux équations) ;
- `.tangente f en 1`, `.asymptotes (2x+1)/(x-1)`, `.réciproque x^2 sur [0;+∞[` ;
- `.tabuler f de -2 à 3 pas 0,5`, `.somme u de 0 à 10`, `.seuil u(n) < 0,01` ;
- `.diviser 17 par 5` → 17 = 5 × 3 + 2, `.décomposer 360` → 2³ × 3² × 5.

**Le prof** : rien à régler. Les historiques que l'élève télécharge avec `.exporter` restent
rejouables, même écrits avant le changement : ils passent par la même lecture.

**L'admin** : rien de propre à la syntaxe.

### Les décisions et pourquoi

- **Des mots-clés français plutôt que des séparateurs** (David, 2026-10-08) : l'espace et la
  virgule étaient déjà pris (multiplication, décimales) ; un mot comme `de … à` ou `en` se lit
  comme la phrase du cours.
- **`en` et `pour` pour `.évaluer`** (2026-10-08) : « en x = 3 » comme « pour x = 3 », les deux
  façons de le dire en classe.
- **La variable n'est demandée que si elle est ambiguë** (2026-10-08) : l'élève n'a pas à écrire
  `pour t` quand t est la seule lettre.
- **Probabilités et statistiques inchangées** (2026-10-08) : pas d'ambiguïté chez elles, donc
  rien à réapprendre.
- **Plus de devinette quand c'est ambigu** : l'ancienne écriture passe quand elle n'a qu'un sens ;
  sinon l'Atelier propose la nouvelle au lieu de choisir à la place de l'élève.
- **`e` et `i` ne sont jamais des variables** (2026-10-10 et 2026-10-11) : `.dériver x^2 pour e`
  répond « e est la constante d’Euler, pas une variable. ».
- **Une fonction s'écrit avec ses parenthèses** (2026-10-14, étendu le 2026-11-23 au clavier
  mathématique) : `ln x` ou `sin 2x` se lisaient de travers (`sin 2x` comme sin(2) × x) ; la
  ligne est maintenant refusée en montrant `sin(2x)`.
- **`.taylor` répond en valeur exacte, même longue** (David, 2026-12-26) : `.taylor e^x ordre 3 en 1`
  donne e + e(x−1) + e/2 (x−1)² + e/6 (x−1)³, et `tan(x)` en 1 s'écrit avec cos(1) et sin(1).
- **Le point, pas la virgule, à l'intérieur** (ADR 0046) : la virgule tapée est traduite en point à
  l'entrée ; l'élève ne voit jamais que la virgule.

### Ce qu'on pourrait améliorer

- **`pnpm math` écrit certaines réponses autrement que l'Atelier** (« Taylor series of… »,
  « Primitive: {1/3}x^3 »), alors qu'il doit répondre mot pour mot pareil (V326, relevé le
  2026-12-19).
- **L'autocomplétion** ne propose que les fonctions et les lettres grecques, pas les mots-clés :
  seul le modèle sous le champ les montre.
- **Une virgule entre deux valeurs** de `.évaluer` est refusée même quand il n'y a pas
  d'ambiguïté : il faut le point-virgule.

## Pourquoi cette syntaxe (avant le 2026-10-08)

Dans une expression, l'espace veut déjà dire « multiplié par ». Les commandes s'en servent aussi pour séparer leurs arguments, et doivent deviner où l'expression s'arrête :

| Saisie                         | Voulu            | Lu avant                      |
| ------------------------------ | ---------------- | ----------------------------- |
| `.évaluer x^2 x=3`             | x² en x = 3      | x²·x = 3 (équation x³ = 3)    |
| `.intégrer x 3 a`              | ∫₃ᵃ x dx         | ambigu avec ∫ 3ax dx          |
| `.intégrer sqrt(x) 0 1/2`      | ∫₀^½ √x dx       | refusé                        |
| `.équivalent (x+1)^2 x^2+2x+1` | deux expressions | (x+1)²·x² + 2x + 1 ?          |
| `.taylor e^x 3 1`              | ordre 3 en 1     | dépend de l'ordre des nombres |

La virgule est le séparateur décimal (#880) ; `;` sert déjà à choisir la variable (#888). La virgule
est traduite en point avant d'entrer dans une commande : le registre ne lit que le point
([ADR 0046](../adr/0046-registre-en-langue-interne-une-porte-traduit.md)).

_Vérifié le 2026-12-08._

## Principe : des mots-clés français

L'expression s'arrête au **premier mot-clé**. Un mot-clé est un mot entier, entouré d'espaces, jamais une lettre seule (pas de conflit avec une variable `a`, `t`…).

### Commandes sur une expression

Une fonction usuelle sans parenthèses dans l'expression (`.évaluer ln x en x=1`) est refusée avant toute lecture, avec le fragment tapé : « « ln x » : écris ln(x) avec des parenthèses. » (`bareFunctionRefusal`, détail : [atelier.md](atelier.md)). Collée à son argument aussi : `lnx`, `sinx`, `cost`, `ln2x` → « « ln2x » : écris ln(2x) avec des parenthèses. » ; touche de fonction du clavier MathLive suivie d'un nombre puis d'un facteur (`\cos2\pi`, `\sin 2x`, lus π·cos(2), sin(2)·x avant E1, 2026-11-23) → « « cos 2π » : écris cos(…) avec des parenthèses. » (`LATEX_FUNCTION_NUMBER`, facteur en liste blanche : lettres, lettre grecque, `(`, `\left`, `\sqrt`, `\frac`) ; `\cos 2` seul, `\cos2\cdot x`, une relation (`\ln 2 \approx 0,69`), un espace ou un `\text` après le nombre restent lus ; `sinus`, `lnxy`, `sinh` ne sont pas visés.

| Commande                        | Nouvelle écriture                                            | Exemple                                                              |
| ------------------------------- | ------------------------------------------------------------ | -------------------------------------------------------------------- |
| dériver                         | `.dériver EXPR [pour VAR] [avec CONDITION \| dans ENSEMBLE]` | `.dériver f` · `.dériver a t^2 pour t` · `.dériver ln(x) avec x > 0` |
| intégrer (primitive)            | `.intégrer EXPR [pour VAR]`                                  | `.intégrer x^2`                                                      |
| intégrer (définie)              | `.intégrer EXPR de A à B [pour VAR]`                         | `.intégrer x de 3 à a` · `.intégrer sqrt(x) de 0 à 1/2`              |
| résoudre                        | `.résoudre ÉQUATION [pour VAR] [dans INTERVALLE]`            | `.résoudre sin(x)=0 dans [0;2\pi]`                                   |
| résoudre (système)              | `.résoudre ÉQ1 et ÉQ2` (ou `ÉQ1 ; ÉQ2`)                      | `.résoudre 2x+y=5 et x-y=1` → `S = {(2 ; 1)}`                        |
| évaluer                         | `.évaluer EXPR en VAR=VALEUR [; VAR=VALEUR…]`                | `.évaluer x^2 en x=3` · `.évaluer 2a+3b en a=1,5 ; b=2`              |
| équivalent                      | `.équivalent EXPR et EXPR`                                   | `.équivalent (x+1)^2 et x^2+2x+1`                                    |
| limite                          | `.limite EXPR en POINT[+\|-]`                                | `.limite (x^2-1)/(x-1) en 1` · `.limite 1/x en 0+`                   |
| taylor                          | `.taylor EXPR ordre N [en A] [pour VAR]`                     | `.taylor e^x ordre 3 en 1`                                           |
| variations                      | `.variations EXPR [pour VAR] [dans ENSEMBLE]`                | `.variations x^2 dans [0;+∞[`                                        |
| tangente (C10b-3)               | `.tangente EXPR en A [pour VAR]`                             | `.tangente f en 1` → `y = -2x` · `.tangente sqrt(x) en 0`            |
| asymptotes (C10b-4)             | `.asymptotes EXPR [pour VAR] [dans INTERVALLE]`              | `.asymptotes (2x+1)/(x-1)` · `.asymptotes tan(x) dans ]-5;5[`        |
| réciproque                      | `.réciproque FONCTION [sur INTERVALLE]`                      | `.réciproque f` · `.réciproque x^2 sur [0;+∞[`                       |
| tabuler (ordre fixe, lot 3)     | `.tabuler FONCTION [de A à B pas P]`                         | `.tabuler f de -2 à 3 pas 0,5` · `.tabuler f`                        |
| seuil (K10b)                    | `.seuil CONDITION SUR u(n)`                                  | `.seuil u(n) < 0,01` → `n = 7` · `.seuil v(n) > 50u(n)`              |
| somme (K10b)                    | `.somme SUITE de A à B`                                      | `.somme u de 0 à 10` · `.somme u(n) de 1 à a`                        |
| relever (ordre fixe, géométrie) | `.relever E1 ; E2 quand T va de A à B pas P [dans X ; Y]`    | `.relever AM ; S quand M va de 0 à 1 pas 0,05 dans X ; Y`            |
| domaine                         | `.domaine EXPR [pour VAR]`                                   | inchangé (un seul argument)                                          |
| simplifier / factoriser         | `.commande EXPR [avec CONDITION \| dans ENSEMBLE]`           | `.simplifier (x^2-1)/(x+1) avec x ≠ -1`                              |
| développer                      | `.développer EXPR [avec CONDITION \| dans ENSEMBLE]`         | `.développer (2x-1)(x+3)` · `.développer x(1/x-1) avec x ≠ 0`        |
| diviser (K6 de la calculatrice) | `.diviser A par B` (A, B : calculs qui valent un entier)     | `.diviser 17 par 5` → `17 = 5 × 3 + 2`                               |
| décomposer                      | `.décomposer N`                                              | `.décomposer 360` → `2³ × 3² × 5`                                    |

- `[…]` = facultatif. Ordre des mots-clés libre (`en 1 ordre 3` accepté).
- **`.tangente`** (PR C10b-3 de `registre-reference`, 2026-12-04) : l'équation réduite, exacte
  (`y = 4cos(4)x + …`) ; dérivée non calculable (`max(x, 0)` en 0) → pentes mesurées à
  gauche et à droite (|u| et ⌊u⌋ hors de leurs points anguleux ou de saut : tangente exacte, `abs(x) en -3` → `y = -x`) : égales, « Tangente approchée : y ≈ x - 2 » ; différentes, refus « Pas de
  tangente en 2 : la courbe fait un angle (pente -1 à gauche, 1 à droite). » ; pente infinie
  (`sqrt(x)`, `x^(2/3)` en 0) → « Tangente verticale en 0 : x = 0 ». Le point peut être une
  valeur exacte sans variable (V207, 2026-12-04) : `en π/4`, `en 2\pi/3`, `en -π/6`, `en e`,
  `en sqrt(2)`, `en ln(2)`, ou une valeur de l'Atelier (`en a`) → équation exacte ; `pi` en
  lettres reste refusé comme partout ; un point en degrés (`en 45°`), infini ou sans valeur réelle
  (`en 1/0`) est refusé. `.taylor` garde un point décimal ou fractionnaire. Calcul :
  `mathAST/analysis/tangent.ts`. La vue Graphe et le panneau de la courbe posent la même ligne.
- **`.asymptotes`** (PR C10b-4 de `registre-reference`, 2026-12-04) : une phrase par asymptote,
  verticales puis horizontales, obliques, courbes, avec leur côté (« Asymptote verticale : x = 0
  (à droite). », « Asymptote horizontale : y = 2 en -∞ et en +∞. ») ; « Aucune asymptote. » sinon
  (|x − 2| compris : une courbe qui se confond avec une droite n'a pas cette droite pour
  asymptote). Limite que le moteur ne sait pas calculer (arctan en +∞) : asymptote approchée,
  dite « (approchée) », `y ≈ 1,5708`. `dans` ne borne que les verticales ; sans `dans`, une
  infinité de verticales s'écrit en famille (`x = π/2 + kπ, k ∈ ℤ`). Lettre libre : refus « Le
  résultat dépend de a : donne-lui une valeur (a = 2) pour l'étudier. », dans l'Atelier et
  `pnpm math` comme au registre, de même pour `.tangente a x^2 en 1` (constaté le 2026-12-19 ;
  le 2026-12-08, ils répondaient « Je n'ai pas su lire cette expression… »). Calcul :
  `mathAST/analysis/asymptotes.ts`.
- **`.intégrer f de A à B`** sans primitive connue (`e^(-x^2)`), bornes numériques : valeur
  approchée `≈ 0,746824 (numérique)` (même approximation que l'aire de la vue Graphe ; PR C10b-3) ; avec une
  lettre libre, refus inchangé. Pôle entre les bornes : refus, le même mot pour mot partout.
- `; VAR` après un intervalle à la française (`dans [0 ; +∞[ ; t`) : lu malgré les crochets
  déséquilibrés (`splitVariableArgument`, PR C10b-3).
- **Les noms d'objets dans les parties** (PR C4 de `registre-reference`, 2026-12-02) : c'est le
  registre qui remplace les noms de l'appelant (`f`, `a`, `f(2x)`, `f'(x)`), partie par partie —
  l'expression, les bornes, la valeur après `en`, l'intervalle, la seconde expression
  (`mapCommandArguments`, `variable-argument.ts` ; `withContextArgument`,
  `mathAST/cli/core/context-arguments.ts`) — jamais la variable après `pour` ni la lettre après
  `en`. Une lettre nommée qui vaut déjà quelque chose est refusée : `.dériver a^2 pour a` et
  `.évaluer 2a en a=1` avec `a = 2` → « a vaut déjà 2… ».
- **`et`** (`.résoudre`, systèmes, K9b du chantier `calculatrice`, 2026-12-06) : deux équations du
  premier degré à deux inconnues, séparées par `et` ou par un `;` de premier niveau (le `;` ne
  sépare un système que si les deux morceaux ont chacun un signe de relation : `.résoudre 3 = 2t ; t`
  reste une équation en t). Les inconnues sont les deux lettres sans valeur, couple dans l'ordre
  alphabétique ; une variable tapée (`pour`, `; t`) est ignorée ; `dans` est refusé (« Pas
  d'intervalle pour un système. »). Détail : [mathast/README.md](mathast/README.md), « Systèmes de
  deux équations ».
- **`dans`** (`.résoudre`, `.variations`, lot 2 de l'intervalle, 2026-10-13) : un intervalle borné
  comme avant, ou tout ce que lit `parseStudentDomain` — borne infinie (`[0;+∞[`), réunion,
  `ℝ \ {0}` (`studyDomain`, `src/lib/mathAST/domain/study.ts`). L'ensemble d'une fonction de l'atelier
  définie sur un intervalle (`f(x) = x^2 sur [0;+∞[`) passe au moteur par ce mot. `.évaluer f en
x=…` et `.intégrer f de a à b` hors de cet ensemble sont refusés comme `f(5)`, et `.domaine f`
  le donne (« ensemble choisi », décisions a et b du 2026-10-13).
- **`avec` / `dans`** (`.simplifier`, `.factoriser`, `.développer`, et une expression tapée seule,
  tidy-conditions, 2026-10-26) : une hypothèse sur la lettre, qui permet les simplifications qui
  changent le domaine — `x/x avec x ≠ 0` → `1` ; `avec x > 0 et y ≠ 0` ; `dans ]0;+∞[ ∩ ]-∞;5]`
  (une seule lettre). `.dériver` les lit aussi (2026-11-29) : la dérivée dit la restriction de f
  qu'elle n'écrit plus (`.dériver ln(x)` → `1/x, pour x > 0`), l'hypothèse qui la garantit l'ôte
  (`.dériver ln(x) avec x > 0` → `1/x`). Détail : [atelier.md](atelier.md), « Le réglage, la note,
  `avec` / `dans` ».
- **`en`** (`.évaluer`) : la réponse est une formule, `f(3) = 9` ou la valeur seule ; une valeur
  décimale donne une réponse décimale, une valeur interdite un refus qui dit pourquoi (détail :
  [atelier.md](atelier.md), « `.évaluer` en détail », 2026-10-14). Plusieurs lettres (E6) : séparées
  par « ; » (`en a=1,5 ; b=2`) ; une virgule entre deux valeurs est refusée, même sans ambiguïté.
- **`sur`** (`.réciproque`, au registre depuis le 2026-11-30) : `.réciproque x^2 sur [0;+∞[`
  (ou `pour x >= 0`) ; la réponse dit la formule et ses deux ensembles, départ → arrivée
  (`√x, [0 ; +∞[ → [0 ; +∞[`), sans `f⁻¹` quand la fonction n'a pas été nommée (même calcul des
  deux côtés, `cli/core/reciprocal-answer.ts`) ; « sur » sans intervalle, une équation : refus.
  `avec x > 0` et `dans [0;+∞[` se lisent comme `sur` (V154) ; une condition sur une autre
  lettre que la variable est refusée.
- **`en`** (`.limite`, 2026-10-14) : un point (`en 1`, `en x=1` toléré, `en 0,5`), un côté
  (`en 0+`, `en 0^+`, `en 0 à droite` ; `-`, `à gauche`), ou l'infini (`+∞`, `+inf`, `-∞`, `-inf` ;
  `∞` ou `inf` seul = +∞). La réponse est une formule, `\lim\limits_{x\to 1}… = 2` (le registre, lui,
  rend la valeur seule, `2` : même calcul, `cli/core/limit-answer.ts`, 2026-11-30) ; une équation
  ou une inéquation est refusée (« On cherche la limite d'une expression, pas d'une équation. ») ;
  `avec` / `dans` fixent le côté (V153 : `en 0 avec x > 0` = `en 0+` ; une condition qui laisse
  les deux côtés donne la limite ordinaire, qui n'en laisse aucun ou porte sur une autre lettre
  est refusée) ; une fonction
  de l'atelier garde son nom (`.limite f en +∞` → `\lim f(x) = …` ; `f`, `f'` ou `f(<sa lettre>)` ;
  `f(t)`, `f(2x)` se calculent comme une expression ; si f a un ensemble choisi, `f(2x+1)` est étudiée là où 2x + 1 y est, une expression non affine (`f(x^2)`) est refusée), une suite s'écrit `u_n` et n'a de limite qu'en +∞ ; sans côté, deux limites
  latérales différentes → « Pas de limite en 0 : à gauche −∞, à droite +∞ », une fonction définie
  d'un seul côté écrit ce côté (`.limite ln(x) en 0` → `x\to 0^+`), et « pas de limite » dit sa
  raison (« … n'est pas définie au voisinage de -1 », « … oscille sans se rapprocher d'aucune
  valeur ») (détail :
  [atelier.md](atelier.md), « `.limite` en détail »).
- **`sur`** (`.réciproque`, lot 3 de la réciproque, 2026-10-13) : le mot de la définition d'une
  fonction sur un intervalle (`f(x) = x^2 sur [0;+∞[`), pas `dans`. Il est CROISÉ avec l'ensemble
  de la carte f (vide → refus). Sur une fonction de l'atelier, crée ou met à jour la carte `f⁻¹` ;
  sur une expression, la ligne seule. Sans « sur » : l'ensemble de f, sinon son domaine.
- **`f⁻¹`** (décision (1) de David, 2026-10-13) : `f^-1`, `f^{-1}`, `f^(-1)` ou `f⁻¹`, f une
  fonction de l'atelier, désigne sa réciproque, calculée à la volée (sans carte) : `f⁻¹(5)`,
  `.variations f⁻¹`, `.dériver f⁻¹`, `.résoudre f⁻¹(x)=2`, `g(x) = f⁻¹(x)`. L'inverse 1/f s'écrit
  `1/f(x)` ou `f(x)^-1` ; `x^-1`, `2^-1`, `a^-1` (a une valeur) sont des puissances.
- **`quand … va de … à … pas …`** (`.relever`, géométrie lot 2, PR 4, 2026-10-19) : ordre fixe,
  comme `.tabuler`. E1 et E2, séparées par le « ; » de premier niveau (celui de `aire(A ; M ; N ; P)`
  ne compte pas), sont des expressions de l'atelier, mesures comprises (`AM`, `aire(…)`, `S`,
  `f(t)`) ; T est une valeur à curseur ou un `point_sur` à position écrite ; A, B, P sont des
  nombres en un seul bloc, décimaux ou fractions (`-1,5`, `0.05`, `1/3`), `à` s'écrit aussi `a`,
  les mots-clés aussi en majuscule (`Quand`, `Pas`) ; T doit être un nom.
  Le pas est obligatoire (pas de pas par défaut : le refus donne un exemple complet). `dans X ; Y`,
  facultatif et en dernier, nomme les deux listes (décision de David du 2026-10-19). La commande lit des NOMS (ce qui varie, les
  points d'une mesure) : elle sort avec les commandes de données (`SIMULATIONS`, `conduite/line.ts`),
  avant la substitution des noms, donc hors de `COMMAND_KEYWORDS` / `COMMAND_LABELS` (lecture du
  moteur, que `.relever` n'emprunte pas — même choix que `.tabuler`). Détail :
  [atelier.md](atelier.md), « `.relever` en détail ».
- **Degrés** (2026-10-19) : l'argument d'une commande de calcul lit `60°`, `60^\circ` comme `60[°]`
  (`degrees.ts`), et un angle pris par un sin, cos, tan y devient un nombre de radians
  (`.évaluer cos(60°)*x en x=2` → 1). Les commandes de données gardent leurs modalités telles quelles.
- **Variable** : voir la question 1 ci-dessous.

_Vérifié le 2026-12-08._

### Commandes de probabilités et de statistiques

Leurs arguments sont des **noms d'objets et des nombres**, jamais des expressions : l'espace n'y est pas ambigu. **Inchangées** (`.binomiale X 10 0,3`, `.poisson X 3`, `.student T 10`, `.khideux K 4` — lois post-bac, PR L1b —, `.fisher F 3 20`, `.gamma G 2 3` (forme k, intensité λ), `.bêta Y 2 5` (ou `.beta`) — PR L4b —, `.hypergéométrique X 32 4 5` (ou `.hypergeometrique` ; N individus, K succès, n tirages sans remise ; déclaration `X ~ H(32 ; 4 ; 5)`) — PR L4b-H —, `.approcher X par N` — `N`, `P`, `B` (une loi hypergéométrique par B(n ; K/N), PR L4b-H) ou le nom d'une variable aléatoire déjà définie, PR L1d —, la somme `S = X + Y` de deux variables aléatoires déjà définies, écrite comme une définition — PR L1e —, `.simuler L M 100`, `.comparer L M` — jusqu'à 5 listes, `.comparer A B C D E`, PR L3d —, `.loi X 1 ; 2 : 0,5 ; 0,5` — valeurs puis probabilités séparées par « : », K12b de la calculatrice, puis les questions éventuelles, `; P(X ⩾ 2)`, K12c…). Seul l'argument « événement » (`P(X ⩽ 3)`, ou le quantile `P(X ⩽ ?) = 0,95` depuis la PR L1c) est une expression, déjà délimitée par `P(…)`. Une loi se déclare aussi par l'écriture du cours, `X ~ B(10 ; 0,5)` ou `X suit B(10 ; 0,5)` (la réponse de la console), lue comme sa commande (`lawDeclarationOf`, outil 117, 2026-12-07) ; `N(μ ; σ²)` y donne la variance ; `F ~ F(3 ; 20)`, `G ~ Γ(2 ; 3)` (`\Gamma` du clavier mathématique compris), `Y ~ Bêta(2 ; 5)` aussi (PR L4b) — jamais `B(2 ; 5)` pour la loi bêta : c'est la binomiale.

_Vérifié le 2026-12-08._

### Commandes sans argument

`.aide`, `.exact`, `.décimal`, `.valeurs`, `.fonctions`, `.exporter` se lancent d'une seule Entrée
(`runsAlone`). Depuis le retrait de `/cas` (2026-10-13) : `.valeurs` et `.fonctions` listent les
cartes du panneau, en français (fonctions : `f′` et `f⁻¹` comprises, ni suites ni listes), et
figurent dans `.aide` (rubrique « Réglages », décision de David du 2026-10-13) ; l'Atelier les
sert seul (`ATELIER_ONLY_COMMANDS`) depuis que `vars` et `fns` sont retirées du registre (PR C9b
de `registre-reference`, 2026-12-05) ;
`.exporter` télécharge l'historique en JSON, comme le bouton, et refuse un argument (détail :
[atelier.md](atelier.md#export-et-rejeu-de-lhistorique)).

_Vérifié le 2026-12-08._

## Transition

- L'ancienne écriture reste acceptée **quand elle est sans ambiguïté** (`.intégrer x^2 0 1`, `.taylor sin(x) 5 0`).
- Quand elle est ambiguë, l'atelier **ne devine plus** : il propose la nouvelle forme dans son message.
- `; t` reste accepté comme synonyme de `pour t`.
- Les historiques exportés en JSON restent rejouables : ils passent par la même lecture (l'export ubumark se lit, il ne se rejoue pas).
- L'aide de Calcul rappelle les mots-clés en pied (`help.ts`) ; sous le champ, le modèle de la commande en cours d'écriture est son exemple (`commandBeingWritten`), mots-clés compris. L'autocomplétion ne propose que fonctions et lettres grecques (`completion.ts`).

_Vérifié le 2026-12-08._

## Questions tranchées (2026-10-08)

1. **La variable est-elle nécessaire ?** (`.dériver f pour t`, `.résoudre sin(t)=0 pour t`)
   Décision : **non, quand il n'y a qu'un choix possible** :
   - une fonction de l'atelier se dérive par rapport à **sa propre lettre** (`f(t) = t²` → `.dériver f` dérive en t, #905) ;
   - une expression qui ne contient **qu'une seule lettre** (`sin(t)=0`) se résout ou se dérive par rapport à elle ;
   - `pour VAR` n'est exigé que s'il y a **plusieurs lettres et pas de x** (`a t^2` : a ou t ?) ; avec un x présent, x reste la variable par défaut (règle #888).
   - `e` n'est jamais une variable (constante d'Euler) : `; e` et `pour e` sont refusés avec « e est la constante d'Euler, pas une variable » (`chosenVariable`, `variable-argument.ts`, 2026-10-10) ; `e_1` reste une variable indicée. De même pour `i`, l'unité imaginaire (2026-10-11) : `; i` et `pour i` sont refusés avec « i est l'unité imaginaire, pas une variable » (`reservedLetterMessage`, `common/reserved-letters.ts`) ; `i_1` reste une variable indicée.
     Cela assouplit la règle « x par défaut » de #888.
2. Mot-clé pour `.évaluer` : `en` (« en x = 3 ») ET `pour` (« pour x = 3 »).
3. Probabilités / statistiques inchangées.

_Vérifié le 2026-12-08._

## Compléments

### Ordre libre des mots-clés

Après l'expression, les mots-clés se placent dans n'importe quel ordre ; seule contrainte : `de` va avec `à`.

- `.taylor e^x ordre 3 en 1` = `.taylor e^x en 1 ordre 3`
- `.intégrer a*t^2 de 0 à 1 pour t` = `.intégrer a*t^2 pour t de 0 à 1`
- `.résoudre sin(t)=0 pour t dans [0;2\pi]` = `.résoudre sin(t)=0 dans [0;2\pi] pour t`
- `.résoudre x^2=a dans [0;1]` (a sans valeur) : refusé, « Le résultat dépend de a : donne-lui une valeur (a = 2) pour l'étudier. » — on ne sait pas si la solution est dans l'intervalle (2026-11-29).
- Un intervalle mal écrit est refusé en citant la ligne tapée : `dans [-3,3]` → « Écris l'intervalle avec des crochets et « ; » : dans [0 ; 2π], pas « [-3,3] ». »

_Vérifié le 2026-12-08._

### Sans accents

Les **noms de commandes** s'écrivent déjà sans accent (`.deriver`, `.resoudre`, `.integrer`, `.evaluer`, `.equivalent`, `.geometrique`… : les accents sont retirés avant la recherche). Les **mots-clés** aussi :

- `à` s'écrit aussi `a` : `.integrer x de 0 a 1`. Pas de conflit avec une variable `a` : une borne est **un seul bloc sans espace** (`1/2`, `\pi`, `a`), donc `de 0 a a` se lit sans ambiguïté (de 0 à a), et `de a a b` aussi (de a à b).
- Autres mots-clés : déjà sans accent (`de`, `en`, `pour`, `ordre`, `dans`, `et`).

_Vérifié le 2026-12-08._

### `.ajustement` : la virgule est décimale

Les valeurs se séparent par `;` (la virgule est le séparateur décimal, `1,5`), comme `.stats` et `.évaluer` :

`.ajustement 1 ; 2 ; 3 ; 4 ; 5 ; 6 : 12 ; 15 ; 19 ; 22 ; 27 ; 30 en x = 8`

(l'ancienne écriture, valeurs séparées par des virgules, reste acceptée tant qu'elle est sans ambiguïté : aucune valeur décimale.)

_Vérifié le 2026-12-08._

### `.test` (lois post-bac, PR L2b à L2e)

L'élève écrit **l'hypothèse alternative H₁** avec son signe (Q-L2-1 du lot 2) : `≠` bilatéral, `>` ou `<` unilatéral ; H₀ s'en déduit, toujours « = ». Les données suivent après un `;` : `.test p > 0,5 ; 58 sur 100` (une proportion ; p₀ peut être une fraction, `1/6`), `.test p1 ≠ p2 ; 58 sur 100 ; 45 sur 110` (deux proportions), `.test μ ≠ 12 ; L ; σ = 1,2` ou `.test μ < 12 ; moyenne 11,6 ; n 30 ; σ = 1,2` (une moyenne, σ connu : test z), `.test μ ≠ 12 ; L` ou `.test μ < 12 ; moyenne 11,6 ; s 1,1 ; n 30` (une moyenne, σ inconnu : Student, T(n − 1) ; s et σ ensemble sont refusés), `.test μ1 ≠ μ2 ; L ; M` (deux moyennes : test de Welch par défaut, ν non entier écrit « ν ≈ 14,6 » ; `; variances égales` pour la variance commune, T(n₁ + n₂ − 2)), `.test μ1 ≠ μ2 ; L ; M ; apparié` (Student sur les différences d = L − M, ligne par ligne, écrites jusqu'à 20 ; lignes incomplètes écartées et dites). Le seuil est facultatif et s'écrit n'importe où : `au seuil 5 %`, `au seuil de 1 %`, `au seuil 0,05`, `au risque 5 %`. Sans symboles : `!=` et `<>` pour `≠`, `mu`, `sigma`, `p_1`, `p₁`. `⩾`, `>=`… sont refusés (H₀ est toujours « = »). Sans accents : `apparie`, `variances egales`.

Le khi-deux (PR L2e) s'écrit par un mot au lieu de H₁ : `.test adéquation ; L ; X` (les valeurs de la liste L rangées dans les valeurs de la loi retenue de X : tableau, uniforme, binomiale, géométrique, Poisson ; les valeurs au-delà de la plus grande observée sont réunies dans la dernière classe, « 4 et plus » ; une loi à densité est refusée), `.test adéquation ; O ; 1/4 ; 1/2 ; 1/4` (O les effectifs observés, une probabilité par classe, de somme 1 ; `25 %` se lit aussi), `.test indépendance ; L ; M` (deux listes de mots, le tableau croisé de `.croiser`, lignes incomplètes écartées et dites). Statistique χ² = Σ (O − E)²/E, loi χ²(k − 1) ou χ²((r − 1)(c − 1)), toujours la queue droite (le titre ne dit pas de côté). Un effectif attendu sous 5 : le test se fait, l'avertissement en tête nomme les effectifs (Q-L2-4). Sous la réponse, dans l'Atelier : le tableau observé / attendu / contributions (plus grande contribution en gras, astérisque sous 5), puis le dessin de χ²(ν). Sous `.croiser L M`, le bouton « Tester l'indépendance » écrit `.test indépendance ; L ; M` et la joue ; le bouton « Mosaïque » (PR L2f) montre ou replie le diagramme en mosaïque du tableau (une colonne par modalité de M, de largeur proportionnelle à son effectif, découpée selon les fréquences conditionnelles de L), dessiné d'office sous un test d'indépendance. Sans accents : `adequation`, `independance`.

_Vérifié le 2026-12-08._

### `.confiance` (lois post-bac, PR L2g)

Le paramètre, puis les données après un `;`, lues comme celles de `.test` : `.confiance p ; 58 sur 100` (une proportion : f ± z √(f(1 − f)/n), Q-L2-5 ; bornes ramenées dans [0 ; 1] avec la mention ; conditions n ⩾ 30, n f ⩾ 5, n(1 − f) ⩾ 5 rappelées, non remplies dites en tête ; f = 0 ou f = 1 refusés, l'intervalle serait un point), `.confiance μ ; L` ou `.confiance μ ; moyenne 11,6 ; s 1,1 ; n 30` (σ inconnu : x̄ ± t s/√n, t quantile de T(n − 1) écrit), `.confiance μ ; L ; σ = 1,2` (σ connu : x̄ ± z σ/√n). Le niveau est facultatif (95 % par défaut) et peut être n'importe quelle partie : `95 %`, `niveau 99 %`, `au niveau de 90 %`, `0,9` ; un nombre seul n'est un niveau qu'entre 0 et 1 (`12` reste une donnée, refusée). Les bornes s'écrivent arrondies vers l'extérieur, à deux chiffres significatifs de la marge, zéros gardés (`[12,10 ; 12,42]`). La lecture parle des intervalles (« 95 % des intervalles construits ainsi contiennent p »), jamais de la probabilité que p soit dedans. Texte seul, le même dans `pnpm math` (`atelier/confidence-command.ts`). Sans symboles : `mu`, `sigma`.

**Cent intervalles** (PR L2h, phase 0 § 6) : la vraie valeur écrite à la place des données tire des échantillons et dessine leurs intervalles l'un sous l'autre, la vraie valeur en trait vertical, ceux qui la manquent en rouge, plus épais (par-dessus, jamais sous 1,5 px). `.confiance p = 0,3 ; n 50 ; 95 % ; 100 fois` (aussi `p = 30 %`, `n = 50`) : échantillons de Bernoulli, f ± z √(f(1 − f)/n) ; refus si n ⩾ 30, n p ⩾ 5 ou n(1 − p) ⩾ 5 manque (conditions dites). `.confiance X ; n 50 ; 100 fois` : échantillons de la loi retenue de X (tableau, binomiale, géométrique, Poisson, uniforme, uniforme à densité, exponentielle, normale ; Student, khi-deux et somme refusés, `atelier/law-draw.ts`), intervalles de Student x̄ ± t s/√n, μ = E(X) écrit ; n ⩾ 30 sauf pour une loi normale. 100 intervalles sans `… fois`, de 10 à 1000 ; n ⩽ 1000 ; au-delà de 200, des traits fins sans espace. La réponse : en-tête avec la graine (comme `.échantillons`), la formule, la phrase « 94 intervalles sur 100 contiennent p = 0,3 (on en attend 95 % en moyenne). », reprise sous le dessin. Le bouton « Retirer » écrit la même ligne, jouée avec une autre graine (le tirage d'avant reste dans l'historique). `.confiance p ; n 50 ; 100 fois` (sans la vraie valeur) et `.confiance μ = 3 ; …` sont refusés avec la bonne écriture. Dessin dans l'Atelier seul ; `pnpm math` en a le texte.

_Vérifié le 2026-12-08._

### `.classes` (lois post-bac, PR L3b)

Regrouper une liste de nombres en classes : `.classes L pas 5` (largeur 5, la première classe au multiple de 5 au-dessous du minimum), `.classes L pas 5 de 0` (début écrit), `.classes L : 0 ; 5 ; 10 ; 20` (bornes écrites, classes inégales), `.classes L` (les classes de départ de l'histogramme de la carte : largeur 1, 2 ou 5 × 10ᵏ, au plus 12 classes). Nombres à la virgule décimale, `-10` ou `−10`. Réponse : « L regroupée en 8 classes de largeur 5, de 150 à 190 (40 valeurs) », puis une ligne par classe, « [150 ; 155[ : effectif 2 ; fréquence 0,05 » (au millième), « ; densité 0,4 » en plus quand les largeurs diffèrent ; la dernière classe s'écrit `[185 ; 190]` quand le maximum tombe sur sa borne. Dessous, dans l'Atelier, l'histogramme (hauteur = densité, en carreaux, dès que les largeurs diffèrent, comme le bloc). Refus : liste de mots, pas nul ou négatif, bornes non croissantes, valeurs hors des classes (« 3 valeurs sont hors des classes : 2, 25, 31. »), plus de 50 classes (« prends un pas plus grand »). Texte seul, le même dans `pnpm math` (`atelier/classes-command.ts`). Sous la carte d'une liste, l'action « Histogramme » dessine les classes de départ avec deux curseurs, largeur et début de la première classe, qui ne changent que le dessin ; « Écrire » pose la ligne `.classes L pas 2 de 10` correspondante dans la console.

_Vérifié le 2026-12-08._

### `.centrer` et `.tirer` (lois post-bac, PR L3h)

`.centrer L` crée la liste `Z` (le nom libre suivant si `Z` est pris) : z = (x − x̄) / σ, au millième ; `.centrer L avec s` divise par s (n − 1), `avec σ` dit le défaut. Réponse : « L centrée réduite → Z : z = (x − x̄) / σ, au millième », puis « moyenne x̄ = 5 ; écart type σ = 2 (division par n) » (`≈` quand la valeur ne tombe pas au millième). Une case vide de L reste vide dans Z (les deux listes restent appariées par ligne). Refus : liste de mots, écart type nul (« Toutes les valeurs de K sont égales… »), `avec s` sur une seule valeur.

`.tirer L 5` crée une liste de 5 individus tirés **sans remise** ; `.tirer L 5 avec remise` pour l'autre (`sans remise` dit le défaut). Réponse : « 5 individus tirés au hasard sans remise dans L (graine 42) → M ». Les entrées sont recopiées telles que tapées (`1/3`, les mots d'une liste qualitative). Refus : nombre absent, nul ou décimal ; plus que l'effectif sans remise (« L n'a que 8 individus : … ou écris .tirer L 10 avec remise. ») ; plus de 200 individus ; case vide ou illisible dans L (comme `.filtrer`).

Les deux servent aussi `pnpm math`, la liste créée écrite sous le texte (`Z = −1,5 ; …`) (`atelier/center-draw.ts`).

_Vérifié le 2026-12-08._

### `.échantillons` (théorème central limite, lois post-bac, PR L3g)

Deux écritures : `.échantillons L M 50 100` (valeurs L, probabilités M, N échantillons, taille n) et `.échantillons X 1000 30` (la loi retenue de X, tirée comme par `.confiance X` : Student, khi-deux, Fisher, gamma, bêta et somme refusés ; H(N ; K ; n) tirée par ses probabilités exactes, PR L4b-H ; une variable sans loi : « X n’a pas de loi : écris d’abord sa loi … »). Trois mots dont le premier n'est pas une liste : la loi retenue ; deux listes et un seul nombre : l'usage, qui dit les deux écritures. N et n de 1 à 1000. Sous l'histogramme, dans l'Atelier seul : « Courbe N(μ ; σ²/n) », le curseur n, « Revenir » et « Écrire » (qui ajoute la même commande au n du curseur) ; voir [statistiques.md](statistiques.md).

_Vérifié le 2026-12-08._

### `.filtrer`

`.filtrer L = fille et M = oui` garde son `et` logique : pas d'expression mathématique, donc pas de conflit avec le `et` de `.équivalent`.

_Vérifié le 2026-12-08._
