---
rubrique: claude
couvre:
  - 'src/lib/mathAST/units/**'
  - src/lib/mathAST/parser/custom/unit-writing.ts
  - 'src/lib/questions/units/{feedback,keyboard-units,student-input}.ts'
verifie: 2026-12-08
---

# Écrire une grandeur avec son unité

> Référence de la notation d'une **grandeur** (un nombre et son unité) dans les énoncés, les corrigés, les questions et l'atelier. Chaque comportement ci-dessous a été confronté au code (revérifiée en entier le 2026-12-08, `verifie:`) ; les tests qui le verrouillent sont listés en fin de page.

## En une ligne

```
~3[m.s^-1]~      notation custom : l'unité entre crochets, collée au nombre
$3~\unit{m.s^-1}$  LaTeX : la commande \unit, précédée de ~
```

S'affiche « 3 m·s⁻¹ » : à l'écran, dans l'export `.tex` et dans le PDF. `kg/(m.s)` s'affiche « kg/(m·s) », parenthèses comprises.

_Vérifié le 2026-12-08._

---

## En clair

### Ce que ça fait

Cette doc dit comment écrire une **grandeur** (un nombre avec son unité : 3 cm, 90 km/h,
2 h 30 min) dans un énoncé, une correction, un modèle de question ou l'Atelier, pour que Chiphre
la comprenne : il peut alors la calculer, la convertir, l'afficher proprement à l'écran comme
dans le PDF, et corriger la réponse d'un élève qui la tape.

La règle de base : l'unité se met **entre crochets, collée au nombre**, `3[cm]`. Sans crochets,
`12 km` serait lu comme 12 fois k fois m. Une seule exception, l'Atelier, où taper « 5 km »
avec une espace suffit.

Exemple : dans un modèle, `{{eval:10[km]/1[h]}}` s'affiche « 10 km/h » ; `5[m]+3[s]` est refusé
avec « On ne peut pas ajouter une longueur et une durée. »

### Comment s'en servir

**David** (en écrivant un énoncé, une fiche, une valeur de l'Atelier) :

- met l'unité entre crochets après le nombre ; dans l'Atelier, une espace suffit ;
- écrit le singulier sans s'inquiéter : `6[semaine]` s'affiche « 6 semaines » ;
- lit le message quand une écriture est refusée : il dit presque toujours comment la réécrire
  (par exemple `kg/(m.s)` au lieu de `kg/m.s`).

**Claude** (en écrivant des modèles de questions) :

- suit les mêmes règles, et vérifie l'affichage écran et PDF d'une grandeur neuve ;
- dans un blanc qui attend une unité, laisse l'élève taper comme il le fait au clavier
  (« 5 km », « 90 km/h ») : la correction le comprend, et le clavier virtuel propose les unités
  de la grandeur attendue.

L'élève, lui, n'a rien à apprendre : il tape le nombre puis l'unité.

### Les décisions et pourquoi

- **Une unité se déclare, elle ne se devine pas** : deviner ferait de chaque lettre collée à un
  nombre une unité possible (`5m` : 5 mètres ou 5 fois m ?).
- **Pas d'espace dans une unité** (2026-09-24) : `m s` devenait `ms`, la milliseconde, sans un
  mot d'erreur. Il faut écrire `m.s^-1`. Pour la même raison, un élève qui tape « 5 m s » obtient
  5 millisecondes et un message, jamais une réinterprétation silencieuse.
- **`kg/m.s` est refusé** : l'usage le lit kg/(m·s), l'ancienne règle le lisait autrement.
  Plutôt que choisir en silence, Chiphre demande les parenthèses.
- **`3[m]^2` est refusé** : on y lisait 9 m² quand l'auteur voulait presque toujours 3 m².
- **L'unité porte sur tout le nombre qui la précède** (2026-10-20) : `1/2[m]` est un demi-mètre,
  plus « 1 divisé par 2 mètres ».
- **Toute espace entre deux chiffres est ignorée** (David, 2026-10-20) : `12 500[m]` vaut
  12 500 m, mais `2 1/2` vaut 21/2, jamais un nombre mixte.
- **Le signe fait partie de la température** (David, 2026-10-20) : −20 °C − 5 °C est un écart ;
  additionner deux températures est refusé.
- **Dans l'Atelier, « 5 km » est une grandeur** (David, 2026-10-11) : c'est l'écriture naturelle
  d'un élève ou d'un prof qui explore ; collé (`5km`), c'est un produit, et une aide le signale.
- **« Ko » accepté pour le kilo-octet** (2026-10-18) : c'est l'écriture courante des élèves.
- **Un nom d'unité écrit en entier s'accorde** (2026-12-01) : « 3 ans », « 1 an » ; les symboles
  (`h`, `min`) ne bougent jamais.
- **L'écriture interne est traduite juste avant l'affichage** : ni l'écran ni le PDF ne
  connaissent la commande d'unité de LaTeX ; le PDF a sa propre traduction, sinon `km/h` y
  deviendrait une fraction.

### Ce qu'on pourrait améliorer

- **La page de démonstration du champ de saisie** (`/dev/champ-math`) affiche les unités à sa
  façon (fond vert, autre police), pas comme le reste du site.
- **`3[s^(-1)]` n'est pas refusé** alors que l'exposant entre parenthèses l'est partout
  ailleurs : il est lu comme un calcul (3 fois s puissance −1), sans message.
- **« année » ne s'écrit pas en unité** : la lettre accentuée est refusée ; il faut écrire `an`.
- **Deux crochets qui se suivent (`[[`) ouvrent toujours une matrice** : il faut une espace
  entre eux pour un crochet de calcul dans un autre.

## 1. Où écrire l'unité

| Contexte              | Écriture                 | Remarque                                                                                          |
| --------------------- | ------------------------ | ------------------------------------------------------------------------------------------------- |
| Notation custom `~…~` | `~2[cm]~`, `~(2+3)[cm]~` | Crochets **juste après** le nombre ou la parenthèse. Une espace avant `[` est tolérée (`2 [cm]`). |
| LaTeX `$…$`           | `$2~\unit{cm}$`          | `~`, `\,`, une espace ou rien : `3\,\unit{cm}` et `3\unit{cm}` se lisent pareil.                  |

Une unité **se déclare**, elle ne se devine pas : `~12 km~` sans crochets est le produit `12·k·m`, pas une grandeur.

**L'unité multiplie tout le terme qui la précède** (lecture-grandeurs, PR 4, 2026-10-20) : `1/2[m]` = (1/2) m
(avant : 1/(2 m) = 0,5 m⁻¹), `2*3[m]` = (2×3) m, `-5[m]` = (−5) m, `10^3/2[m]` = 500 m, `3x[m]` = (3x) m,
`π[m]` = π m. Le terme s'arrête :

- au `+`/`-` d'addition : `2+3[m]` = 2 + (3 m) ;
- à une grandeur déjà formée : `6[m]/2[s]` = (6 m)/(2 s) ;
- à des parenthèses ou des accolades : `1/(2[s])`, `2/{7[km]}` restent des quotients par une grandeur
  (`braceWrap` substitue ainsi les valeurs des tirages).

Après une grandeur, le terme qui porte l'unité doit être **un** nombre : `6[m]/2*3[s]`, `6[m]*2/3[s]` sont
refusés (`AMBIGUOUS_TERM`) — écrire `6[m]/(2*3[s])` ou `(6[m]/2)*3[s]`. Les deux parseurs maison (Pratt, RD)
partagent la règle : `src/lib/mathAST/parser/custom/unit-term.ts`. `toCustom` met les accolades qu'il faut
pour se relire à l'identique (`x:/{2[m]}`, `{6[m]}/2*{3[s]}`).

Espaces entre chiffres ignorés : `12 500[m]` = 12500 m, `0.000 01` = 0,00001 — sauf en exposant ou en
indice (`x^2 3` reste refusé, `MISSING_OPERATOR`). ⚠️ Toute espace entre deux chiffres, pas seulement
entre milliers (David, 2026-10-20) : `2 1/2` vaut 21/2 (jamais un nombre mixte), `√2 3` vaut √23.

**Exception : l'atelier** (lot C des grandeurs, décisions de David du 2026-10-11) — dans un calcul
ou une valeur de l'atelier, **« un nombre, une espace, une unité » est une grandeur** : `5 km`,
`12 km + 300 m`, `90 km/h`, `1/2 m` = (1/2) m, `2 h 30 min` (deux grandeurs collées s'ajoutent, et
la réponse garde l'écriture en h et min). L'unité porte sur tout le terme de nombres qui la précède (`10^3 m`,
`(1+2) m`, `2π m`) ; une lettre, même une valeur du panneau, reste de l'algèbre (`x m`, `m g`) :
`2πr[m]` impose l'unité. Collé (`5m`) ou avec `*`, c'est un produit ; une aide le
dit quand les lettres collées forment une unité (`5km`). Jamais dans une définition de fonction ni
dans une commande. Lecteur : `src/lib/atelier/natural-quantities.ts` ; cartes : l'espace tapée
arrive `\,` (`mathModeSpace`).

⚠️ `[cm]` seul, sans nombre, est **refusé** (« A unit needs a number before it (write 1[cm]) »,
`MISSING_NUMBER_BEFORE_UNIT`, depuis le 2026-10-20 ; avant, crochet de calcul c × m). Un contenu qui n'est pas
une unité connue (`[x]`, `[x-1]`) reste un crochet de calcul. En LaTeX, `\unit{cm}` seul devient « 1 cm ».

### Crochet d'unité ou crochet de calcul ?

Depuis le 2026-09-24, `[…]` sert aussi de crochet de calcul. La règle ne change rien à une unité :

| Position                         | Contenu                                                             | Lu comme                                 | Exemples                                                |
| -------------------------------- | ------------------------------------------------------------------- | ---------------------------------------- | ------------------------------------------------------- |
| Début d'expression               | une unité connue seule                                              | **refus** (`MISSING_NUMBER_BEFORE_UNIT`) | `[m]`, `2+[km/h]`                                       |
| Début d'expression               | tout le reste                                                       | crochet de calcul                        | `[x-1]^2`, `2+[x-1]`, `[x]`                             |
| Après un nombre, une lettre, `)` | un calcul : `+`, `=`, `<`, `>`, ou un `-` qui n'est pas un exposant | crochet de calcul (multiplié)            | `2[x+1]`, `2[(x+2)^2-4]+3`                              |
| Après un nombre, une lettre, `)` | tout le reste                                                       | **unité** (erreur si elle n'existe pas)  | `3[cm]`, `3[m.s^-1]`, `3[kg/(m.s)]` ; `3[kms]` → erreur |

Une faute de frappe dans une unité reste donc une erreur, jamais un produit silencieux. Affichage : `\left[ … \right]` (écran, PDF), relu par le parseur LaTeX. Limite : `[[` ouvre toujours une matrice — écrire `[ [x-1]^2+1]` avec une espace.

_Vérifié le 2026-12-08._

## 2. L'écriture de l'unité

### Symboles

Lettres et caractères `€ $ ° μ Ω`, en respectant la **casse** : `2[CM]` est refusé.

| Famille     | Symboles reconnus (extrait)                      |
| ----------- | ------------------------------------------------ |
| Longueur    | `mm` `cm` `m` `km` `μm`                          |
| Masse       | `mg` `g` `kg` `t`                                |
| Volume      | `mL` `cL` `dL` `L` `cm^3` `dm^3` `m^3`           |
| Aire        | `m^2` `a` `ha`                                   |
| Durée       | `ms` `s` `min` `h` `j` `jour` `an`               |
| Température | `°C` `°F`                                        |
| Angle       | `°` `rad`                                        |
| Monnaie     | `€` `$`                                          |
| Information | `o` `ko` `Mo` `Go` `To` `Kio` `Mio` `bit` `Mbit` |
| Physique    | `N` `J` `W` `kWh` `Pa` `Hz` `Ω` `mol`            |

Information (2026-10-13) : multiples décimaux `ko` = 1 000 o et binaires `Kio` = 1 024 o, le bit
vaut 1/8 d'octet ; aucun sous-multiple (`mo` n'est pas une unité). `Ko`, l'écriture courante des
élèves, est accepté pour le `ko` (2026-10-18) ; la réponse garde l'écriture tapée. Liste complète :
`src/lib/mathAST/units/definitions.ts`. `%` n'est **pas** une unité.

Euro dans un `{{eval:…}}` (2026-11-26) : un prix à une décimale s'écrit avec deux (`(37/10)[€]` →
3,70 €), un prix entier reste entier (12 €) ; un réglage `;aN`, `;pN`, `;dN` l'emporte. Détail et
autres arrondis : [ubumark.md](../systeme/ubumark.md) (« Décimales et arrondis »).

### Opérateurs

| Écriture            | Sens     | Affichage                        |
| ------------------- | -------- | -------------------------------- |
| `.` `*` `·` `⋅` `×` | produit  | `·` (point médian)               |
| `/`                 | quotient | `/` (barre, jamais une fraction) |

Entre les crochets de la notation custom, `·` et `⋅` sont relus comme `.` (`3[m·s^-1]` = `3[m.s^-1]` ; `toCustom` réécrit `3[m.s^-1]`), `×` comme `*` ; avant le 2026-10-20 ils y étaient refusés (« Expected ']' after unit »). Hors des crochets, `×`, `·` et `⋅` sont le `*` du produit (`2×3`, `2[m]·3[m]`). Le parseur LaTeX, lui, les refuse : `\times` ou `\cdot`.

⛔ **Un produit après un `/` doit être entre parenthèses.** `kg/m.s` est **refusé** comme ambigu (« Ambiguous unit "kg/m.s": write kg/(m.s) … ») : l'usage le lit kg/(m·s), l'ancienne règle le lisait kg·m⁻¹·s. Écrire :

| Pour     | Écrire                          |
| -------- | ------------------------------- |
| kg/(m·s) | `kg/(m.s)` ou `kg.m^-1.s^-1`    |
| J/(kg·K) | `J/(kg.K)`                      |
| kg·s/m   | `kg.s/m` (produit AVANT le `/`) |

Les parenthèses ne servent qu'au dénominateur, sans imbrication ; après `)`, seul un autre `/` peut suivre. `kg/m/s` reste admis (chaque `/` porte sur un symbole : kg·m⁻¹·s⁻¹). Le formateur d'unités écrit les parenthèses lui-même (`g/(m.s)`) : ce qu'il produit se relit.

### Exposants

Les deux formes sont acceptées et équivalentes :

| Écriture          | Accolades                                        |
| ----------------- | ------------------------------------------------ |
| `m^2`, `s^-1`     | sans                                             |
| `m^{2}`, `s^{-1}` | avec, comme ailleurs dans la notation (`x^{-2}`) |

Refusés : `m2` (exposant sans `^`), `s^(-1)` (parenthèses), `m^{-}` et `m^{}` (exposant vide), `m^{2` (accolade non refermée).

⚠️ Exception mesurée le 2026-10-10 : en notation custom, `3[s^(-1)]` n'est **pas** refusé — le `-` y suit une parenthèse, le crochet est lu comme un crochet de calcul (produit 3·s⁻¹ de la variable `s`). `\unit{s^(-1)}` est bien refusé.

⛔ **Pas d'exposant après le crochet.** `3[m]^2` est refusé : on y lisait (3 m)², soit 9 m², quand l'auteur voulait presque toujours 3 m². Écrire `3[m^2]` pour 3 m², `(3[m])^2` pour (3 m)². En LaTeX : `3~\unit{m^2}`, ou `\left(3~\unit{m}\right)^2`. Une grandeur élevée à une puissance par le code (tidy, calcul) est toujours écrite avec ses parenthèses.

### Espaces

⛔ **Pas d'espace à l'intérieur de l'unité.** `3[m s^-1]` est une erreur (« Space inside a unit »). Avant le 2026-09-24, l'espace disparaissait et `m s` devenait `ms`, **la milliseconde** : 1000 s⁻¹ au lieu de m·s⁻¹, sans aucun message. Écrire `m.s^-1`.

Admis : une espace **autour** de l'unité (`3[ km/h ]`) et, en LaTeX, celle qui termine une commande (`\unit{m\cdot s^-1}`). `\unit{m\,s}` est refusé comme `m s`.

### Espacements LaTeX

Le parseur LaTeX **ignore** les commandes d'espacement, qui n'ont aucun sens mathématique : `~`, `\,`, `\:`, `\;`, `\>`, `\ `, `\!`, `\quad`, `\qquad` (et `\enspace`, `\thinspace`, `\medspace`, `\thickspace`, `\negthinspace`). `2\,x` se lit `2x`, `3~x` aussi.

### Températures

`°C` et `°F` ne se composent pas : `°C` seul, sans exposant (`3[°C/s]` est refusé).

Le signe fait partie de la température (décisions de David du 2026-10-20) : `-20[°C]` est −20 °C, donc
`-20[°C]-5[°C]` est un écart (−25 K) et `-20[°C]+30[°C]` une somme de deux températures, refusée ;
`-(20[°C])+30[°C]` reste l'écart de 10 K. Une température dont la valeur est un **produit sans parenthèses**
(`2*20[°C]`) ne se calcule pas (« ne se multiplie pas ») et reste opaque dans `tidy` et `normalize`
(`isMultipliedTemperature`, `src/lib/mathAST/units/conversion.ts`) ; `(2*20)[°C]` = 40 °C, `1/2[°C]` = 1/2 °C.

_Vérifié le 2026-12-08._

## Calculer avec des grandeurs

**Un seul calculateur** : `tidy` (`unitChoice: 'written'`, une unité **tapée** : celle où la valeur
a le moins de chiffres, à égalité la plus petite ; règle détaillée dans
[grandeurs.md](../systeme/grandeurs.md#calculer--tidy-une-unité-tapée), 2026-11-02). Il sert
`{{eval}}` (`evaluateQuantity`, `src/lib/mathAST/eval/evaluate-with-modifiers.ts`) et, depuis le
2026-10-11, Calcul (`src/lib/mathAST/cli/quantities.ts` ; phase 0
`docs/archive/wip/grandeurs-phase0.md`, lot A). L'ancien `evaluateWithUnits` est retiré : il écrivait l'unité
sans son coefficient (`10[km]/1[h]` → « 10 m/s »).

| Calcul              | Réponse                                                                  |
| ------------------- | ------------------------------------------------------------------------ |
| `10[km]/1[h]`       | `10 km/h`                                                                |
| `3[h]+20[min]`      | `3 h 20 min` (`{{eval}}` : `200[min]`, ou `{3[h]}{20[min]}` avec `;hms`) |
| `5[km]+3[m]`        | `5003 m` (4 chiffres partout : la plus petite unité)                     |
| `3[h]/1[min]`       | `180` (même dimension : un nombre)                                       |
| `10[km]/3`          | `10/3 km` (exact)                                                        |
| `9.81[m/s^2]*2[kg]` | `19.62 m.kg/s^2 = 19.62 N` (Calcul : l'unité dérivée nommée suit)        |
| `5[m]+3[s]`         | « On ne peut pas ajouter une longueur et une durée. »                    |

Calcul ajoute l'unité dérivée nommée à côté (`3[kW]*2[h]` → `6 kW.h = 21600000 J`) ; ce que `tidy` ne réduit pas (racine, valeur absolue, fonction d'un angle,
comparaison) passe par un repli exact, unités ramenées à leurs unités de base
(`sqrt(9[km^2])` → `3 km`, `sin(30[°])` → `1/2`).

`.convertir` (Calcul) exprime la dernière grandeur dans l'unité donnée, exactement :
`12.3 km = 12300 m`. La réponse est un arbre qui garde son unité, affiché par `displayUnitsInLatex`
comme un énoncé.

_Vérifié le 2026-12-08._

## 3. Comment c'est affiché

Le générateur LaTeX de mathAST écrit une grandeur `3~\unit{m.s^-1}`. C'est la forme **interne** : le parseur LaTeX sait la relire. Mais `\unit` vient de l'extension siunitx, qu'aucun des trois moteurs ne connaît. L'écriture est donc traduite **juste avant l'affichage** par `src/lib/mathAST/units/display.ts` :

| Sortie                            | Fonction                                                     | `m.s^{-1}` devient                      | `km/h` devient                 |
| --------------------------------- | ------------------------------------------------------------ | --------------------------------------- | ------------------------------ |
| Écran (MathLive) et export `.tex` | `displayUnitsInLatex` (appelée par `expressionToLatex`)      | `\mathrm{m}\cdot\mathrm{s}^{-1}`        | `\mathrm{km}/\mathrm{h}`       |
| PDF (Typst)                       | `unitWritingToTypst` (appelée par `convertLatexToTypstMath`) | `upright("m") dot.op upright("s")^(-1)` | `upright("km")"/"upright("h")` |

Règles communes : symboles en romain, espace avant l'unité, exposant entier (le `1` de `s^-1` monte avec le `−`), barre jamais transformée en fraction.

**Pluriel** (outil 110, 2026-12-01) : un nom écrit en entier s'accorde avec le nombre seul qui le précède, au moment où mathAST écrit `\unit{…}` (`agreeUnitWriting`, `units/plural.ts`). `6[semaine]` s'affiche « 6 semaines », `3[an]` « 3 ans », `1[ans]` « 1 an », `1.5[an]` « 1,5 an » (pluriel dès 2) ; de même `jour`, `heure`, `minute`, `seconde` écrits en entier. Jamais les symboles (`j`, `h`, `min`, `s`) ; `mois` est invariable ; `x[an]`, `5/2[an]` gardent l'écriture de l'auteur. L'auteur peut donc écrire le singulier partout. `année` ne s'écrit pas en unité (lettre accentuée refusée par le parseur).

- ⚠️ **Ne jamais traduire avant Typst** : le PDF reçoit le LaTeX brut (`expressionToRawLatex`). En Typst, une barre nue fait une fraction : `\mathrm{km}/\mathrm{h}` y deviendrait km sur h.
- ⚠️ **Ne jamais relire la forme traduite** : `\mathrm{m}\cdot\mathrm{s}^{-1}` se relit comme un produit de variables, plus comme une grandeur.

_Vérifié le 2026-12-08._

## 3 bis. Ce que l'élève tape (réponses)

L'élève ne tape jamais `\unit` : dans un blanc **à unité** (`blank.unit.expected`), la correction lit ce que MathLive produit vraiment (mesuré au vrai clavier, 2026-09-24) et le ramène à `valeur\unit{écriture}` — `normalizeStudentQuantity` (`src/lib/questions/units/student-input.ts`) :

| L'élève tape        | MathLive rend                            | Lu                                            |
| ------------------- | ---------------------------------------- | --------------------------------------------- |
| `5 km`              | `5\operatorname{\mathrm{km}}`            | 5 km                                          |
| `90 km/h`           | `\frac{90\operatorname{\mathrm{km}}}{h}` | 90 km/h                                       |
| `20 °C`             | `20\degree C`                            | 20 °C                                         |
| `5 min`             | `5\min`                                  | 5 min                                         |
| `2,5 km`            | `2{,}5\operatorname{\mathrm{km}}`        | 2,5 km                                        |
| `12 500 m` (espace) | `12\,500\,m`                             | 12 500 m                                      |
| `5 m s` ou `5 ms`   | `5ms`                                    | 5 **ms** (milliseconde — jamais réinterprété) |

- Dans un blanc **sans** unité, rien ne change : `5km` reste le produit 5·k·m.
- Une grandeur incompatible est refusée avec un message (« Cette unité ne mesure pas la bonne grandeur… ») : c'est le garde-fou de `m s` / `ms`. Messages : `src/lib/questions/units/feedback.ts`.
- **Clavier virtuel** : onglet « Unités » (touches de la grandeur attendue, `src/lib/questions/units/keyboard-units.ts`) ; une touche insère la forme affichée (`\mathrm{km}`), relue par la même normalisation — pas de macro `\unit`. Les touches se déduisent de la réponse attendue, aussi écrite en syntaxe maison (`66[min]`, `28[mm]`, durée `{1[h]}{6[min]}` : `houseQuantityToLatex`), donc une durée propose `s`, `min`, `h`. Un attendu qui écrit des jours ou des semaines (`{2[j]}{5[h]}`) ajoute `j` et `semaine` ; des mois ou des années (`{3[an]}{5[mois]}`), `mois` et `an` (`longDurationKeys`, outil 69, 2026-11-30). Durées composées en jours, semaines, mois, années : [grandeurs.md](../systeme/grandeurs.md).
- **Nombre mal écrit devant l'unité** (`36, mm`, `,036 m`) : le nombre est relu (`malformedNumberQuantity`, lecture seule) pour juger la valeur. Valeur juste → message de forme (`bad_form`) ; valeur fausse → faux, comme la même saisie bien écrite ; unité illisible (`36, xyz`) → « Unité inconnue ».
- La correction lit les unités avec la même règle que ce document (`parseUnitExpression` délègue à mathAST) ; exposants Unicode (`m²`) admis en réponse.

_Vérifié le 2026-12-08._

## 4. Défauts connus, non corrigés

- La page `/dev/champ-math` déclare sa propre macro `\unit` (fond vert, police sans empattement), pour son champ de saisie uniquement. Elle ne suit pas les règles d'affichage ci-dessus.

_Vérifié le 2026-12-08._

## 5. Code et tests

| Rôle                                                    | Fichier                                                             |
| ------------------------------------------------------- | ------------------------------------------------------------------- |
| Lecture de l'écriture (symboles, opérateurs, exposants) | `src/lib/mathAST/units/parser.ts`                                   |
| Crochet d'unité des parseurs custom (Pratt et RD)       | `src/lib/mathAST/parser/custom/unit-writing.ts`                     |
| `\unit{…}` des parseurs LaTeX (Pratt et RD)             | `parseUnitString()` dans `src/lib/mathAST/parser/latex/parser-*.ts` |
| Affichage (écran, `.tex`, PDF)                          | `src/lib/mathAST/units/display.ts`                                  |

Tests :

- `src/lib/mathAST/parser/custom/__tests__/unit-writing-braces-spaces.test.ts` : accolades, espaces, dans les 4 parseurs ;
- `src/lib/mathAST/units/__tests__/display.test.ts` : traduction, et rendu MathLive réel via `mathlive/ssr` ;
- `src/lib/ubumark/generators/__tests__/unit-rendering.test.ts` : de l'énoncé ubumark aux trois sorties ;
- `src/lib/mathAST/parser/custom/__tests__/unit-pieges.test.ts` : portée du `/`, exposant après une unité, espacements LaTeX ;
- `src/lib/mathAST/parser/custom/__tests__/unite-terme.test.ts` : l'unité multiplie le terme, refus E7 et `[m]`, espaces entre chiffres, `π`, températures, rendu inchangé.
- `src/lib/mathAST/parser/custom/__tests__/multiplication-symbols.test.ts` : `×`, `·`, `⋅` lus `*`, et `·`/`⋅` lus `.` dans une unité.

_Vérifié le 2026-12-08._
