---
rubrique: contenus
couvre:
  - src/lib/utils/french-math.ts
  - src/lib/mathAST/decimal-comma.ts
  - src/lib/mathAST/digit-grouping.ts
verifie: 2026-12-21
---

# Écrire un nombre : les conventions du site

> **La** page de référence pour la virgule, le point, le « ; » et les espaces entre chiffres,
> partout sur le site. Les autres docs y renvoient au lieu de répéter les règles. Une règle qui
> change ici change par un ADR.

## En clair

### Ce que ça règle

Un nombre décimal s'écrit « 0,05 » en français et « 0.05 » en anglais. Mais la virgule sert aussi
à **séparer** (un couple, un ensemble, les arguments d'une fonction). Selon l'endroit, le site doit
donc savoir si une virgule est **décimale** ou **séparatrice**. Cette page dit, pour chaque endroit,
laquelle des deux on lit.

### La règle en une phrase

**Ce qu'un humain lit ou écrit est en français** : virgule décimale, « ; » pour séparer.
**Ce que le moteur calcule est dans la langue interne** : point décimal, virgule pour séparer.
Entre les deux, une traduction, toujours au même endroit.

### Les décisions et pourquoi

- **Langue interne au point** (ADR 0031, 2026-10-20) : dans un calcul, une virgule mal lue change
  la valeur sans bruit (`mod(16,4)` lu `mod(16.4)` : 153 tirages faux sur 1 050).
- **Une seule porte de traduction devant les commandes** (ADR 0046, 2026-11-29).
- **Dans une formule d'énoncé en français, une virgule entre deux chiffres est décimale**
  (ADR 0059, 2026-12-21, V345) : la convention française sépare par « ; » (`[0;1]`, `(1;6)`,
  `\{1;2;3\}`), et une formule d'énoncé est affichée, jamais calculée : une erreur de lecture
  donne au pire un affichage serré, jamais une valeur fausse.

## Où on lit quoi

| Endroit                                                      | Qui écrit | Virgule entre deux chiffres                                       | Séparateur | Où c'est fixé                                            |
| ------------------------------------------------------------ | --------- | ----------------------------------------------------------------- | ---------- | -------------------------------------------------------- |
| **Custom syntax** (`~…~`, variables et réponses des modèles) | auteur    | **séparatrice** ; décimal au point (`0.05`)                       | `,`        | ADR 0031                                                 |
| **Ligne tapée** (Atelier, calculatrice, `pnpm math`)         | humain    | **décimale**, traduite au point par la porte                      | `;`        | ADR 0046                                                 |
| **Saisie de l'élève** (case de réponse)                      | élève     | **décimale**, sauf si la réponse attendue est une liste/un couple | `;` ou `,` | `mathAST/decimal-comma.ts`, [questions.md](questions.md) |
| **Formule LaTeX `$…$` d'un énoncé, document en français**    | auteur    | **décimale**                                                      | `;`        | ADR 0059, `utils/french-math.ts`                         |
| **Formule LaTeX `$…$` d'un énoncé, document en anglais**     | auteur    | laissée telle quelle (`1,000` = mille)                            | `,`        | `utils/french-math.ts`                                   |
| **Chaînes du DSL de géométrie**                              | auteur    | ancienne lecture, à part                                          | —          | `legacyDecimalCommas`                                    |

Dans une formule `$…$`, la règle ne touche pas :

- une virgule suivie d'une espace (`f(1, 2)` : c'est ainsi que le moteur écrit ses arguments) ;
- une virgule entre lettres (`f(x,y)`, `u_{n,k}`) ;
- l'espace fine `\,` et la virgule déjà écrite `{,}` ;
- le texte `\text{…}` (`\text{les nombres 2,3 et 4}`) ; `\mathrm{…}` et `\operatorname{…}`, eux, sont
  traités comme le reste de la formule.

Elle touche, à tort, un indice de matrice `a_{1,2}` (s'écrit `a_{1;2}` ou `a_{12}`) et une liste
écrite à la virgule `\{1,2,3\}` (s'écrit `\{1;2;3\}`) : l'affichage est serré, la valeur n'est
jamais en jeu.

## Ce que voit le lecteur

Quelle que soit l'écriture de l'auteur (`0.05`, `0,05`, `0{,}05`), l'affichage est le même :

| Langue du document | Écran et PDF | LaTeX donné à MathLive / Typst |
| ------------------ | ------------ | ------------------------------ |
| français           | 0,05         | `0{,}05`                       |
| anglais            | 0.05         | `0.05`                         |

- **Toujours `{,}`, jamais une virgule nue**, dans ce qu'on donne à MathLive : une virgule nue est
  une ponctuation, LaTeX met une espace après (« 0, 05 ») ; `{,}` est un caractère ordinaire.
  `toLocaleDecimal` fait la conversion juste avant l'affichage, à l'écran
  (`components/markdown/utils/math-utils.ts`) comme au PDF (`ubumark/generators/typst-generator.ts`).
- **Le champ de formule de l'éditeur** (`extensions/math-extension.ts`) montre lui aussi `{,}`
  (`bareDecimalCommasToLatex`) ; le texte enregistré n'est réécrit que si l'auteur modifie la
  formule.
- **Espaces fines par groupes de trois dès 5 chiffres**, chaque côté de la virgule compté à part
  (BIPM) : `1024`, `30\,000`, `0{,}123\,45`. Dès 4 chiffres pour un modèle réglé « Espaces dès
  4 chiffres » (règle de l'école). Une seule fonction : `mathAST/digit-grouping.ts`.
- **Unités** : voir [notation-unites.md](../pratiques/notation-unites.md).

## Ce que répondent les outils

Une **réponse** de l'Atelier ou de `pnpm math` suit les mêmes règles que les formules des énoncés
(V341, David, 2026-12-22) : `12345*10` → 123 450, `0,123456+1000` → 1000,123 456, `1234*1` → 1234. L'écriture passe par **deux fonctions**, parce qu'elles ne lisent pas la même chose :

| Ce qui est écrit                   | Une virgule entre deux chiffres              | Fonction                                                    |
| ---------------------------------- | -------------------------------------------- | ----------------------------------------------------------- |
| formule d'un énoncé (auteur)       | décimale (ADR 0059)                          | `toLocaleDecimal` (`utils/french-math.ts`)                  |
| réponse d'un outil (moteur, point) | séparatrice : `(1.5, 2)` devient `(1,5 ; 2)` | `displayLatex`, `displayText` (`cli/core/decimal-comma.ts`) |

Les deux groupent par `digit-grouping.ts` : la règle est écrite une fois. `displayLatex` sépare
par `\,`, `displayText` par l'espace fine insécable (U+202F) : « 123 450 » ne se coupe pas en fin
de ligne.

Le groupement se fait **avant** le passage à la virgule, sur l'écriture du moteur, où le point est
décimal et la virgule séparatrice : `root(2,12345)` reste deux arguments (`root(2,12 345)`). Un
texte de commande déjà en français (`p ≈ 0,00055`) garde sa virgule décimale (`0,000 55`), sauf
derrière une parenthèse ou une virgule (un argument). Un exposant ou un indice (`x^12345`,
`u_{12345}`) n'est pas groupé : ce n'est pas une quantité.

Restent **sans** espaces, parce qu'on les relit ou les réédite :

- `decimalCommaLatex` / `decimalCommaText` : la virgule seule, pour ce que l'élève réédite (champ
  d'une définition, formule d'une case) ;
- la valeur à pleine précision (`fullDecimal`), relue par la calculatrice ;
- **ce que la calculatrice relit** : sa session est `ungrouped` (`Ans`, comparaison de l'exact et de
  l'approché, copie dans une réponse). Elle groupe **à l'affichage** (V354, David, 2026-12-22),
  ligne tapée et cases de données comprises : `calculatorMarkup` pour une formule, `answerText`
  pour une phrase (`src/lib/calculator/markup.ts`) ;
- **la réponse copiée** (« Copier ») : `123450`, qui se colle aussi dans un tableur ou en Python
  (V353, David, 2026-12-22) ; une ligne sans formule (`.stats`) se copie elle aussi aux chiffres collés.

La carte d'une valeur (`valueAnswerOf`) écrit ses lignes en texte avec l'espace fine insécable, sans
`\,`.

## Ce que l'élève tape

Dans une ligne de l'Atelier, de la calculatrice (Calculs) ou de `pnpm math`, un nombre **groupé** se lit comme
un seul nombre (V353, David, 2026-12-22) : `123 450 + 1` → 123 451, `0,123 456 + 1` → 1,123 456.
La règle est `ungroupNumbers` (`digit-grouping.ts`), appelée à l'entrée de la conduite
(`runInput`) :

- un à trois chiffres, puis des groupes d'exactement trois ; après la virgule, des groupes de
  trois depuis la virgule, à partir de cinq chiffres (`0,123 45`) ;
- espace simple, insécable, fine (celle des réponses affichées) ou `\,` ;
- `2 345` se lit donc 2345, pas 2 × 345 ; `2 3`, `12 34`, `1 2345`, `x^2 345` restent refusés.

Exceptions (`withoutDigitGroups`, `src/lib/conduite/line.ts`) : les commandes où l'espace sépare
les arguments (`.binomiale X 10 500`, `.simuler`, `.tirer`…) ou qui lisent des modalités
(`.filtrer`) ; `.intégrer` et `.taylor` tapées sans leurs mots (`.intégrer x 1 100` va
de 1 à 100, mais `.intégrer x de 0 à 1 000` lit 1000) ; une définition garde l'écriture tapée (`a = 123 450`), sauf une liste
(`L = 1 000 ; 2 000`), rangée sans espace. Le champ mathématique ne met en fraction que le dernier
groupe de `1 000 000/4` : `calcTextOf` remet le nombre entier au numérateur.

## Pour l'auteur d'un énoncé

- Écrire les décimaux comme on veut : `0,05`, `0{,}05` ou `0.05`.
- Séparer par « ; » : `[0;1]`, `A(2;3)`, `\{1;2;3\}`, `(1;6)`.
- Dans la custom syntax (`~…~`), le point seulement : `~0.05x^2~`.

## Code

- `scripts/inventaire-virgules-enonces.ts` — relève, en lecture seule, les formules à virgule nue
  de la base (listes probables à part).
- `scripts/reecrire-listes-virgule-enonces.ts` — réécrit au « ; » les listes de la prod relevées
  le 2026-12-21 (simulation par défaut ; à lancer avant le `deploy:prod` qui livre l'ADR 0059).
- `src/lib/utils/french-math.ts` — `toLocaleDecimal` : virgule nue entre chiffres → `{,}` (français),
  point → `{,}` (français) ou `.` (anglais), groupement.
- `src/lib/mathAST/decimal-comma.ts` — lecture de la virgule nue dans la saisie de l'élève et dans
  les formules des modèles.
- `src/lib/mathAST/digit-grouping.ts` — le groupement par trois.
- `src/lib/mathAST/cli/core/decimal-comma.ts` — `displayLatex`, `displayText`, `displayStep` : la
  réponse d'un outil, virgule et chiffres groupés (V341).
- Tests : `src/lib/atelier/__tests__/groupement-chiffres.test.ts` (réponses, copie, `.simuler`).
- Tests : `src/lib/utils/__tests__/french-math.test.ts` (« virgule nue entre deux chiffres »).
