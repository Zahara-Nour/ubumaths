---
rubrique: outils
couvre:
  - src/lib/mathAST/cli/quantities.ts
  - src/lib/mathAST/units/plural.ts
  - src/lib/atelier/natural-quantities.ts
  - 'src/lib/questions/units/{validator,quantity-comparison,feedback,parser,operations,composite-duration,types,student-calculation}.ts'
verifie: 2026-12-08
---

# Les grandeurs : lire, calculer, écrire

> Une **grandeur** est un nombre muni d'une unité (`CONTEXT.md`). Cette page est le **contrat
> unique** des grandeurs : avant d'écrire du code qui lit, calcule ou écrit une grandeur, on
> passe par les pièces ci-dessous, jamais par une nouvelle à côté. Écrire une grandeur dans un
> énoncé (la notation pour l'auteur) : [notation-unites.md](../pratiques/notation-unites.md).
> Décision : [ADR 0026](../adr/0026-grandeurs-un-contrat-et-l-espace.md). Revérifiée en entier le
> 2026-12-08 (`verifie:`). Vérifié le 2026-10-21 (fin du chantier correction-cases-unite, #1543 → #1574,
> [journal archivé](../archive/wip/correction-cases-unite-progress.md)) ; unité du résultat (une
> unité tapée, durées en h-min-s) le 2026-11-03 (chantier registre-reference).

## En clair

### Ce que ça fait

Une **grandeur**, c'est un nombre avec son unité : 5 km, 2 h 30 min, 90 km/h, 3,5 cm². Chiphre en
rencontre à trois endroits :

- dans les **énoncés et les corrigés** que le prof écrit (« Un train roule à 90 km/h pendant
  2 h 30 min ») ;
- dans l'**Atelier** et la **calculatrice**, où l'élève tape lui-même des calculs avec des unités ;
- dans les **cases à unité** des questions, où l'élève répond « 225 km ».

Cette doc dit comment Chiphre lit une grandeur, calcule avec et l'écrit, de la même façon partout.

**Lire.** Dans l'Atelier et la calculatrice, la règle est celle de l'écriture officielle : **un
nombre, une espace, une unité**. `5 km` est 5 kilomètres ; `5km` collé est le produit 5 × k × m,
avec l'aide « Pour une grandeur, écris 5 km (avec une espace). ». L'espace compte parce que dix-neuf
unités tiennent en une lettre (m, g, t, s, h, a, L…), que l'algèbre emploie aussi. L'unité porte sur
tout le nombre qui la précède (`10^3 m` = 1000 m, `1/2 m` = un demi-mètre), jamais sur une lettre :
avec une valeur `m = 70`, `m g` reste de l'algèbre, pas 70 grammes. Les durées s'écrivent comme on
les dit : `2 h 30 min`. Les énoncés du prof suivent une notation plus stricte, sans aucune ambiguïté
(page [Notation des unités](../pratiques/notation-unites.md)).

**Calculer.** Le résultat s'écrit dans une des unités **tapées**, celle qui demande le moins de
chiffres :

- `12 km + 500 m` → 12,5 km ; `1 m + 1 km` → 1001 m ;
- `10 km / 1 h` → 10 km/h ; `7 mm × 5 cm` → 3,5 cm² ;
- une durée où l'on a tapé au moins deux unités parmi h, min et s s'écrit en heures, minutes,
  secondes : `2 h + 30 min` → 2 h 30 min, `3 h - 1 h 30 min` → 1 h 30 min.

Chiphre ne change jamais d'unité de lui-même : une conversion se demande (`3 km en m` → 3 km =
3000 m, ou `.convertir km` après un calcul). Les calculs sont exacts, sans arrondi caché. Ce qui n'a
pas de sens est refusé d'une phrase : « On ne peut pas ajouter une longueur et une durée. » Dans
l'Atelier, une valeur mal dimensionnée est en erreur dès qu'on la définit.

**Écrire.** L'unité s'affiche comme l'auteur l'a écrite, accordée : « 6 semaines », « 1 an »,
« 2,5 ans » ; jamais de « s » aux symboles (h, min, j), et « mois » ne change pas.

<!-- capture: /atelier?a=0eyJ2ZXJzaW9uIjo0LCJvYmplY3RzIjpbeyJuYW1lIjoidiIsImtpbmQiOiJ2YWx1ZSIsImRlZmluaXRpb24iOiI5MFxcdW5pdHtrbS9ofSJ9LHsibmFtZSI6InQiLCJraW5kIjoidmFsdWUiLCJkZWZpbml0aW9uIjoiMlxcdW5pdHtofTMwXFx1bml0e21pbn0ifSx7Im5hbWUiOiJiIiwia2luZCI6InZhbHVlIiwiZGVmaW5pdGlvbiI6IjNcXHVuaXR7bWlufSsyXFx1bml0e2ttfSJ9XX0 format=ordi zone="aside.panneau .liste" -->

![Trois valeurs dans l'Atelier : v = 90 km/h et t = 2 h 30 min, lues comme des grandeurs ; b = 3 min + 2 km, en erreur : « On ne peut pas ajouter une durée et une longueur. »](images/grandeurs-atelier.webp)

**Corriger une case à unité.** La réponse de l'élève est juste si elle vaut l'attendu, dans
n'importe quelle unité de la même grandeur : pour 1,5 km, « 1500 m » est juste, sauf si le prof a
**imposé l'unité**. L'élève n'a pas besoin de l'espace (`5km` comme `5 km`) ; il peut écrire un
calcul (`2 × 3 m`), mais un calcul non effectué est à améliorer. La comparaison est exacte :
0,333333 m n'est pas un tiers de mètre.

- Une durée se répond comme on veut : pour 2 h 58 min, « 2 h 58 min » ou « 178 min ».
- Jours, semaines, mois, années : « 3 ans et 5 mois », « 2 Jours 5 Heures » sont lus sans
  remarque ; « 1 j 29 h » est à améliorer (« Écris plutôt 2 j 5 h. ») ; « 1 mois 3 j » est refusé :
  un mois n'a pas toujours le même nombre de jours.
- Quand la case juge les zéros en trop, « 3,70 m » est à améliorer, mais une somme en euros écrite
  avec ses centimes (« 3,70 € ») est juste.
- Une réponse fausse ne reçoit un message sur l'unité que si l'unité est en cause : « N’oublie pas
  l’unité. », « Cette unité ne mesure pas la bonne grandeur. ». Une valeur fausse reçoit le message
  général de la case.

### Comment s'en servir

**Le prof** :

1. Dans un énoncé, écrire la grandeur dans la notation des unités (`~5[km]~`) : elle s'affiche
   « 5 km », à l'écran comme dans le PDF.
2. Dans l'éditeur d'un modèle de question, cocher **« Unité requise »** : la case attend une
   grandeur et accepte d'office toutes les unités de la bonne grandeur. Pour exiger une unité, la
   remplir dans **« Unité imposée »** (par exemple `m`) : l'attendu est alors réécrit dans cette
   unité.
3. Rien à régler pour les durées, les euros ou les majuscules : la correction s'en charge.

**L'élève** :

- Dans l'Atelier ou la calculatrice : taper `90 km/h * 2 h 30 min`, `3 km en m`, ou un calcul puis
  `.convertir m`. Pour un produit voulu, coller les lettres (`5m`).
- Dans une question : répondre avec l'unité ; le clavier propose les touches d'unité utiles à la
  question.

**L'admin** : rien de propre aux grandeurs.

### Les décisions et pourquoi

- **Un seul circuit : lire, calculer, écrire** (ADR 0026, 2026-10-11). Jusqu'en octobre 2026, trois
  lecteurs, trois calculateurs et quatre écritures des grandeurs coexistaient ; chaque correction
  n'en réparait qu'un. Le symptôme : `10 km / 1 h` répondait « 10 m/s », la valeur juste et
  l'unité fausse. Désormais, une seule pièce par étape.
- **C'est l'espace qui fait l'unité** (2026-10-11), comme la règle typographique officielle.
  Écarté : « la lecture qui a un sens l'emporte », qui aurait lu `2a + 3a` comme 5 ares sans rien
  dire ; et « crochets seulement », sans ambiguïté mais pas naturel.
- **Des nombres seulement devant une unité** (2026-10-18). David : « l'utilisation des unités est
  censée se faire uniquement avec des grandeurs numériques ».
- **L'unité tapée, pas l'unité « scolaire »** (2026-11-02, cas validés un à un le 2026-11-03) :
  l'élève retrouve l'unité qu'il a tapée ; Chiphre ne transforme pas 1500 m en 1,5 km sans qu'on
  le demande.
- **Une durée collée à × ou ÷ est refusée** : `2 * 1 h 30 min` pourrait vouloir dire 3 h ou
  2 h 30 min ; la phrase de refus propose les deux écritures.
- **Unité imposée : l'attendu est réécrit** (2026-11-03), sinon la règle de l'unité tapée rendait
  la bonne réponse impossible.
- **Mois et jours ne se mêlent pas ; majuscules et « et » acceptés** (2026-11-30).
- **Correction exacte, sans valeurs approchées** (chantier de la correction des cases à unité, clos
  le 2026-10-21). Un garde-fou fige le verdict d'environ 1 700 réponses types sur les 25 modèles
  publiés à case à unité.
- **Les messages d'unité ont été validés par David** : on ne les reformule pas sans lui.

### Ce qu'on pourrait améliorer

- Dans l'Atelier, l'action **« Convertir »** d'une valeur à unité reste grisée (« Cette action
  arrive dans un prochain lot. »), alors que la commande `.convertir` marche.
- La correction des cases à unité reste un **calculateur à part**, rapproché du calcul de l'Atelier
  mais distinct. Une tolérance ou un arrondi demandés s'y jugent encore en valeurs approchées (aucun
  modèle publié n'en demandait en octobre 2026).
- Un calcul à deux unités dans une case à unité imposée (`3 h + 30 min`, minutes imposées) reçoit le
  message d'unité imposée au lieu d'être jugé.
- Le garde-fou de la correction repose sur les vraies questions, pas sur de vraies réponses :
  Chiphre ne garde pas les réponses d'entraînement des élèves.

## Pourquoi un contrat

Jusqu'en octobre 2026, il y avait trois lecteurs, trois calculateurs et quatre écritures des
grandeurs, et chaque correction n'en réparait qu'un (117 commits « unités / grandeurs » de mai à
octobre, non vérifié le 2026-12-08). Le symptôme le plus visible : Calcul et `/cas` répondaient `10[km]/1[h]` → « 10 m/s »,
`90[km/h]*2[h]` → « 180 m » — la valeur était juste, l'étiquette fausse (le coefficient de km/h
était perdu à l'écriture). Analyse et décisions de David : `docs/archive/wip/grandeurs-analyse.md`
(2026-10-11) ; correctifs : lots A (#1099), B (#1101), C (#1106), D (ménage, 2026-10-13).

_Vérifié le 2026-12-08._

## Le circuit

**Une grandeur se lit en arbre (nœud `unit`), se calcule par `tidy`, s'écrit depuis l'arbre.**

```
écriture ──lire──▶ arbre avec nœud `unit` ──tidy (une unité tapée)──▶ arbre ──toLatex──▶ 5~\unit{km} ──displayUnitsInLatex──▶ 5~\mathrm{km}
```

### Lire — la seule étape qui dépend du contexte

| Contexte                                      | Règle                                                                                                                                       | Où                                                                                                                        |
| --------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------- |
| Énoncés, `{{eval}}`, données                  | stricte : `5[km]` (`~…~`), `5~\unit{km}` (LaTeX) — l'auteur doit être sans ambiguïté ; l'unité multiplie tout le terme (`1/2[m]` = (1/2) m) | parseur maison (`parser/custom`, `unit-writing.ts`, `unit-term.ts`), parseur LaTeX                                        |
| Atelier : calculs et valeurs                  | **« un nombre, une espace, une unité »** (`5 km`, `10^3 m`) ; collé (`5m`) ou `*` = produit ; crochets toujours acceptés                    | `readNaturalQuantities` (`atelier/natural-quantities.ts`)                                                                 |
| Atelier : champ MathLive d'une carte (valeur) | la même règle, sur le LaTeX du champ (`2\,h\,30\,\min`, `\frac{1}{2}\,m`)                                                                   | `definitionFromField` (`atelier/mathfield.ts`)                                                                            |
| Atelier : définitions de fonctions, commandes | jamais d'unité naturelle (`.résoudre 2 a = 4` ne lit pas des ares)                                                                          | —                                                                                                                         |
| Atelier : le degré, partout                   | `60°`, `a°`, `(30+30)°` = `[°]` ; `60^\circ`, `60\degree` (MathLive) = `\unit{°}` ; `°` seul refusé                                         | `withDegreeUnits`, `strayDegreeRefusal` (`mathAST/cli/core/degrees.ts`)                                                   |
| Case à unité d'une question                   | tout ce qui suit le nombre est l'unité (`5km`, `5 km`, MathLive) ; sinon un calcul lu en arbre (`2×3 m` = (2×3) m, `3m+2m`)                 | `normalizeStudentQuantity` (`questions/units/student-input.ts`), puis `readStudentCalculation` (`student-calculation.ts`) |
| Case à unité : durée composée                 | « 2 h 15 min », « 1 h 5 min 30 s », « 2 j 5 h », « 6 semaines 3 j », « 3 ans 5 mois »                                                       | `questions/units/composite-duration.ts`                                                                                   |

Règles de la lecture naturelle (décisions de David du 2026-10-11) :

- 19 unités tiennent en une lettre (m, g, t, q, L, l, s, h, j, a, o, K, N, J, W, V, A, C, F) : c'est
  **l'espace** qui fait l'unité, comme la règle typographique officielle (SI) ;
- un nom du panneau suivi d'une espace reste lu comme unité (`5 m` avec une valeur `m` = 5 mètres),
  avec une note : « m est aussi un nom du panneau : pour 5 × m, écris 5m. » ;
- l'unité porte sur la fraction de nombres qui la précède : `1/2 m` = (1/2) m ;
- au-delà d'un nombre, l'unité porte sur **tout le terme de nombres** qui la précède (décision de
  David du 2026-10-18) : `10^3 m` = 1000 m, `2,5*10^3 m`, `3*10^8 m/s`, `(1+2) m`, `sqrt(2) m`,
  `2π m`, `10/2^3 m` = (10/2³) m, `2^10 o` = 1024 o. Le terme s'arrête à un `+`, un `-` (pas celui
  d'un exposant : `10^-3 m`), un `=`, un `;`, une parenthèse ouvrante, ou une espace sans opérateur
  à côté. **Des nombres seulement** — « l'utilisation des unités est censée se faire uniquement avec
  des grandeurs numériques » (David) : une lettre, même une valeur du panneau, reste de l'algèbre
  (`x m`, `2πr m`, et surtout `m g` avec `m = 70`, qui ne doit pas répondre 70 grammes) ;
  `2πr[m]` impose l'unité. Lecteur : `quantitiesAfterTerms` ; le champ de la carte ne l'applique
  pas (`afterTerms: false`), il a ses propres lectures. Une ligne avec `π` lue en LaTeX refuse les
  crochets : Calcul la relit, en repli, avec `\unit{m}` (`latexUnitsWithPi`, `atelier/parse.ts`) ;
- une grandeur déjà lue clôt le terme de la suivante : `2 m*3 m` = (2 m) × (3 m) = 6 m², `6 m/2 s`
  = 3 m/s, comme mathAST lit `2\unit{m}\times3\unit{m}` (2026-10-20 ; avant, le second `m` restait
  une lettre et la ligne était refusée) ;
- une durée composée reste juxtaposée, `2 h 30 min` → `2[h] 30[min]`, que le parseur lit comme UN
  bloc (lecture-grandeurs, PR 5 ; [mathast/README.md](mathast/README.md)) : `3 h - 1 h 30 min` =
  1 h 30 min ; collée à `*` ou `/` (`2 * 1 h 30 min`, `2*1 h 30 min`, `1 h 30 min / 2`), elle est
  refusée — « Durée composée collée à × ou ÷ : écris 2*(1 h 30 min) pour 3 h, ou 2*1 h + 30 min pour
  2 h 30 min » ; `2*(1 h 30 min)` = 3 h. D'autres grandeurs juxtaposées s'ajoutent toujours :
  `2 m 30 cm` → `(2[m]+30[cm])` = 2,3 m ;
- `5km` collé reste un produit, avec une note « Pour une grandeur, écris 5 km (avec une espace). »
  (unité de deux lettres au moins : `5m` reste un produit sans note ; et pas de note si toutes ses
  lettres sont des valeurs du panneau : produit voulu) ;
- un refus de dimension où une lettre seule a été lue comme unité (`3 t + 2`) explique la lecture
  (`singleLetterHint`) ;
- une unité suivie d'une lettre (`3 a b`) ou d'une parenthèse (`2 h(3)`) reste de l'algèbre ;
- une grandeur dont une lettre seule a été lue comme unité, combinée à une lettre libre, est
  refusée : « Une grandeur ne se combine pas avec une lettre. » (`naturalReadingRefusal`,
  `conduite/line.ts` : `2 m + x`) ; une autre grandeur reste écrite telle quelle (`2 km + x` →
  `2[km]+x`).
- une **valeur** mal dimensionnée est en erreur dès sa définition, avec le refus de Calcul
  (`b = 3[min] + 2[km]`, ou `d = r + 2[m]` avec `r = 3[s]`) ; ce qui la cite aussi, et elle se
  répare quand la valeur citée change (`#quantityChecks`, `object-memory.ts`, 2026-10-18 — avant,
  elle était « ok » et le refus attendait qu'on la cite). Le jugement porte sur l'arbre substitué,
  pas sur son texte : `toCustom` écrit `3[m]*π/2` en `\pi:/2`, que rien ne relit (2026-10-19) ;
- au **rejeu** d'un historique exporté avant cette lecture, une ligne réussie dans le fichier et
  refusée parce qu'une lettre y est lue comme unité (`5 s + 1`) est refaite avec son ancien sens,
  comme le dit l'aide : `5s + 1` (`withSingleLettersGlued`, `CalcDesk.replay`). Une ligne valide
  dans les deux lectures (`2 h + 5 s`) se rejoue avec la nouvelle.

Dans la carte, MathLive écrit l'espace tapée `\,` et « min » toujours en opérateur `\min` :
`definitionFromField` les ramène au texte de Calcul avant `readNaturalQuantities`, et ne garde la
lecture que si la saisie n'est QU'une grandeur (`\min\left(2,3\right)` reste la fonction). Une durée
composée est rangée juxtaposée (`2\unit{h}30\unit{min}` ; avant la PR 5, `(2[h]+30[min])`, encore
relu) et revient dans le champ écrite `2 h 30 min`, sans `+` (`fieldLatexOf`) : elle se relit après retouche (restes du lot C, 2026-10-13), seule ou prise dans
un calcul (`(1 h + 30 min) × 2`, dont le × reste un × après retouche). Le champ écrit la virgule de l'élève (`2{,}5 km`, pas `2.5`) ; une unité qu'il montre (`\operatorname{\mathrm{m}}`) se relit en unité, même après une puissance (`10^3 m`).

_Vérifié le 2026-12-08._

### Calculer — `tidy`, une unité tapée

Un seul calculateur : **`tidy`** (`unitChoice: 'written'`, le défaut depuis le 2026-11-02), en
rationnels exacts (`mathAST/units/exact.ts`). **Une seule règle de l'unité du résultat**, la même
pour `tidy` (donc `simplify` et le registre), `{{eval}}` et l'Atelier (David, 2026-11-02, cas
validés un à un le 2026-11-03) :

- le résultat s'écrit dans une des unités **tapées** dans le calcul, celle où la valeur s'écrit
  avec le **moins de chiffres** (zéros compris : `0,001` = 4, `5000` = 4) ; à égalité, la plus
  petite unité : `12[km]+500[m]` → 12,5 km, `2000[m]+3[km]` → 5 km (les deux ordres),
  `1[m]+1[km]` → 1001 m, `12000[m]` → 12000 m (jamais de conversion non demandée : `.convertir`) ;
- produit ou quotient : une unité tapée par dimension de base, ou l'unité composée tapée :
  `7[mm]*5[cm]` → 3,5 cm², `2[cm]*3[mm]` → 60 mm², `3[kW]*2[h]` → 6 kW·h, `10[km]/1[h]` → 10 km/h,
  `3[h]/1[min]` → 180 ;
- sans écriture décimale finie : la fraction la plus courte (`(1/3)[km]+1[m]` → 1003/3 m) ;
- une **durée** où au moins deux de h, min, s sont tapées, juste en secondes : en h-min-s
  (`2[h]+30[min]` → 2 h 30 min, `2*(1[h] 30[min])` → 3 h, `1[h]-59[min]` → 1 min), au niveau de
  tête seulement (`(2[h]+30[min])/1[s]` → 9000) ; l'arbre est la somme juxtaposée
  (`tidy/duration.ts`). `{{eval}}` l'écrit `{2[h]}{30[min]}` (comme `;hms`) dans ce qui s'affiche
  (énoncé, corrigé, attendu) ; la **valeur d'une variable** reste UNE grandeur, réutilisable dans
  un autre calcul (`resolveVariables` → `durations: 'single'`, David, 2026-11-03), comme une valeur
  dans un motif `requiredForm`, une borne de `validationRules` ou une formule que le corrigé lit
  (`resolveExpression(…, { durations: 'single' })`), comme une durée
  négative ou un modificateur d'écriture (`;sci`, `;d`, `;+`, `;()`) ; `durations: 'single'`
  demande UNE grandeur (calcul tapé par l'élève) ;
- un terme à lettre impose son unité à la somme (`x[km]+500[m]` → x km + 0,5 km, dans `tidy` ;
  Calcul rend la ligne telle quelle, `x[km]+500[m]`).

Le mode `unitChoice: 'school'` (la plus grande unité scolaire où la valeur est ≥ 1) reste une
option de `tidy` ; plus aucun appelant ne le demande.

| Qui                    | Entrée                                                                                                           |
| ---------------------- | ---------------------------------------------------------------------------------------------------------------- |
| `{{eval}}` des énoncés | `evaluateAstWithModifiers` (interne : `evaluateQuantity`), `valueIn` (`mathAST/eval/evaluate-with-modifiers.ts`) |
| Calcul de l'atelier    | `computeQuantity`, `convertQuantity` (`.convertir`), `quantityProblem` (`mathAST/cli/quantities.ts`)             |

Ce que fait `computeQuantity` en plus de `tidy` :

- une unité posée sur un terme qui porte déjà une grandeur multiplie ce terme : `v*3[h]` se lit
  (v×3) h, et avec `v` = 2,5 km/h du panneau, substituée après la lecture, c'est (v×3) × 1 h = 7,5 km
  (`unitsOverQuantities`, lecture-grandeurs PR 4, 2026-10-20) ;
- refus en français, avant de calculer : dimensions incompatibles (« On ne peut pas ajouter une
  longueur et une durée. »), produit de températures, `2*20[°C]` compris (une température dont la
  valeur est un produit sans parenthèses, `isMultipliedTemperature`) ; les octets et les bits sont « une quantité
  de données », un débit (`Mbit/s`) « un débit » (`DIMENSION_NAMES`, `cli/quantities.ts`) ;
- l'unité du résultat est celle de `tidy`, sans second choix par-dessus (2026-11-02) ;
- durée en h-min-s reprise de `tidy` (`2 h 30 min + 45 min` → 3 h 15 min), la grandeur gardée pour
  `.convertir` étant celle d'UNE unité (`durations: 'single'`) ; `.convertir` répète la durée telle
  quelle à gauche (`2 h 30 min = 150 min`, pas `2,5 h`) : l'issue la garde dans `written` ;
  unité dérivée nommée en égalité (`6 kW·h = 21600000 J`, `6 kg·m/s² = 6 N`) ;
- ce que `tidy` ne réduit pas (racine, valeur absolue, fonction d'un angle) passe par un repli
  exact en unités de base ;
- mode décimal : la règle du bouton ≈ (4 décimales, « = » quand c'est exact), comme les nombres ;
- écriture décimale d'une grandeur seule, exacte ou non, dans les deux modes : `decimalWriting` de
  l'issue (posée par `both`, absente pour une conversion et une durée en h-min-s), d'où les champs
  `decimal` / `decimalExact` du registre (`0.3333~\unit{km}`, lot 2 de `registre-reference`) ;
  sur demande (`fullPrecision`), sa pleine précision (`fullDecimalWritingOf`) donne `fullDecimal` / `fullDecimalExact`
  (`3.33333333333333~\unit{km}`, K0 du chantier calculatrice).

⛔ `evaluateWithUnits` et `.unitmode`/`.mode-unités` sont **retirés** (lot A) : ne pas les
recréer.

_Vérifié le 2026-12-08._

### Écrire — depuis l'arbre

- `toLatex` écrit `5~\unit{km}` : la forme que le parseur LaTeX **relit**.
- L'unité s'écrit telle que l'auteur l'a écrite, sauf l'accord d'un nom écrit en entier
  (`agreeUnitWriting`, `mathAST/units/plural.ts`, outil 110) : « s » dès 2 (`6[semaine]` →
  `6~\unit{semaines}`, `2.5[an]` → `ans`, `1.5[an]` → `an`), pluriel remis au singulier devant 1,
  jamais aux symboles (`j`, `h`, `min`, `s`), « mois » invariable, rien si la valeur n'est pas un
  nombre écrit seul (`x[an]`, `5/2[an]`). Chaque pluriel écrit se relit (`UNIT_ALIASES`).
- `displayUnitsInLatex` (`mathAST/units/display.ts`) la traduit juste avant l'affichage
  (`5~\mathrm{km}`) : énoncés, corrections, Calcul (`atelier/render.ts`).
- `unitWritingToLatex`, `unitWritingToTypst` : clavier « Unités », PDF.

⚠️ L'écran de Calcul dessine **l'arbre** du résultat, jamais son texte (lot B) : deviner une
grandeur à l'antislash du texte perdait l'unité (`5[km]` → « 5 ») et écrivait `π/3` « 1/3π ».

⚠️ `format(unit, 'dot' | 'fraction')` (`mathAST/units/formatter.ts`) écrit la signature en
unités de base **sans le coefficient** (km/h → « m/s ») : ce n'est pas une écriture de grandeur.
C'est la cause du bug « 10 m/s ».

_Vérifié le 2026-12-08._

## La correction des cases à unité — un troisième calculateur, rapproché de `tidy`

`questions/units/validator.ts` (`validateQuantityAnswer`) et `quantity-comparison.ts`
(`compareQuantities`) corrigent les réponses des élèves dans les cases à unité : conversions,
tolérance, précision demandée, messages (`feedback.ts`). Il n'y a **pas** de ComputeEngine : la valeur
est lue en arbre (`parser.ts` : `parseLatex` → `tidy` → `rationalOf`), exacte, et `null` si elle
n'est pas rationnelle — `2\sqrt{2}`, `\pi` : un tel attendu donne « Erreur de configuration », jamais
la valeur de son premier nombre. Une saisie sans unité qui s'écrit comme un nombre, même illisible
en valeur (`\sqrt{2}`), reçoit « N'oublie pas l'unité. » (`readsAsNumber`). Sans tolérance,
l'égalité est **exacte** (`exactBaseValue`, `parser.ts`) : chaque grandeur est ramenée en unités de
base par les conversions exactes de mathAST (`exactConversion`, coefficient et décalage rationnels,
températures comprises), aucun bruit de flottants toléré — `0,333333333333333` m n'est pas
`\frac{1}{3}` m. Une unité lisible sans conversion exacte est refusée, jamais jugée en flottants
(test d'invariant : il n'y en a aucune). Tolérance et arrondi demandés (`precision`) se jugent
encore en flottants (`convertAffine`) ; aucun modèle publié n'en demande (octobre 2026, non vérifié le 2026-12-08). L'unité
est lue à part (`\unit{…}` + parseur d'unités) : c'est un calculateur hors du circuit ci-dessus,
mais valeur et égalité suivent désormais `tidy` (rationnels exacts). Le catalogue des unités et les opérations de base viennent de `mathAST/units`
(`resolveUnit`, conversions) : `questions/units` n'en garde plus de copie depuis le lot D.

Case à **unité imposée** (`unit.required`) : au tirage, l'attendu est réécrit dans cette unité
(`1.5[km]` → `1500[m]`, `expectedInRequiredUnit`, `questions/units/required-unit.ts`, David,
2026-11-03), sinon la règle de l'unité tapée rendait la bonne réponse impossible.

Un attendu en h-min-s (`{2[h]}{58[min]}`, écrit par `{{eval}}`) se lit comme UNE durée dans sa plus
petite unité (`178[min]`, `singleExpectedDuration`, `composite-duration.ts`), pour la correction
comme pour les touches d'unité du clavier (`keyboard-units.ts`) ; l'élève peut répondre « 2 h 58 min »,
« 178 min » ou toute autre écriture juste (oracle : 0 verdict changé, 2026-11-03). Les touches d'unité lisent aussi l'attendu en syntaxe maison (`66[min]`, `28[mm]` : `houseQuantityToLatex`).

**Jours, semaines, mois, années** (outil 69, décisions de David du 2026-11-30) : la durée composée
lit aussi `j`, `semaine`, `mois`, `an`, leurs noms en toutes lettres (`jours`, `semaines`, `années`…)
et `sem`, sans remarque. Deux familles qui ne se mêlent pas : **années-mois** (1 an = 12 mois) et
**semaines à secondes** (1 semaine = 7 j, 1 j = 24 h). « 1 mois 3 j » est refusé (« Un mois n'a pas
toujours le même nombre de jours : on ne mélange pas mois et jours. », `mixed-families`). Forme :
« 1 j 29 h » perfectible (« Écris plutôt 2 j 5 h. », plafonds 60, 24, 7 et 12), « 2 j 5 » perfectible
(« Précise l'unité : 2 j 5 h. »), unités dans le désordre = mauvaise forme. Un attendu
`{2[j]}{5[h]}`, `{6[semaine]}{3[j]}` ou `{3[an]}{5[mois]}` se lit comme `53[h]`, `45[j]`, `41[mois]`
(un attendu qui mêle les familles reste illisible). L'analyseur d'unités compte toujours 1 mois = 30 j
et 1 an = 365 j : quand l'attendu et la réponse sont tous deux en années ou en mois, l'attendu est
réécrit avec 1 an = 12 mois (`calendarExpectedIn`), dans l'unité imposée s'il y en a une ;
« 1 an = 365 j » reste juste. Touches `j` et `semaine`, ou `mois` et `an`, seulement quand l'attendu
les écrit (`longDurationKeys`).

**Majuscules et « et »** (outil 109, décision de David du 2026-11-30) : « 3 Ans », « 2 Jours 5 Heures »,
« 2 h 15 Min » et « 3 ans et 5 mois », « 2 h et 15 min » se lisent sans remarque. Majuscules : mots de
deux lettres ou plus seulement (`durationWriting`) ; une lettre seule en majuscule reste une autre
unité (« 2 J 5 h » : J = joule, refusé). « et » (casse indifférente, « ET » compris) seulement entre deux termes : « 3 ans et »,
« et 3 ans », « 3 ans et et 5 mois » restent illisibles ; « 2 h et 15 » est perfectible comme « 2 h 15 ».

**Raccourcis de MathLive dans une case à unité** (2026-12-01) : le champ qui porte une case à unité perd,
avant l'ouverture du clavier, les raccourcis dont les lettres se trouvent dans un nom de durée
(`withoutDurationWordShortcuts`, posé par `FillBlanksInput.svelte` comme le `smartFence` des cases
intervalles) : « Minutes » s'affiche « Minutes », plus « M ∈ utes » (`in` → `\in`), « années » plus
« a∩ées ». `min` est gardé (il s'affiche « min »). La table n'est jamais rendue (le champ disparaît avec la
question) et rien n'est affecté quand le filtre ne retire rien : réaffecter les raccourcis d'un champ
focalisé refermerait le clavier virtuel. La lecture défait toujours ces raccourcis
(`undoShortcuts`) pour les autres champs.

Nombre mal écrit devant l'unité (`36, mm`, `,036 m` : virgule sans décimale ou sans chiffre avant) : `malformedNumberQuantity` le relit sans rien deviner côté élève. Valeur relue juste → refus avec le message de forme (`numberWritingAtFault`, `bad_form`) ; valeur fausse → faux, comme la saisie bien écrite ; unité illisible → « Unité inconnue ».

Garde-fou : l'oracle `oracle-cases-unite.test.ts` fige le verdict de ~1 700 réponses typiques
sur les 25 modèles publiés à case à unité (copiés de la production dans
`tests/fixtures/correction-cases-unite/`). La production ne garde aucune réponse d'élève de
l'entraînement (non vérifié le 2026-12-08) : l'oracle repose sur les vraies questions, pas sur de vraies réponses.

Calcul écrit par l'élève (décisions de David du 2026-10-21) : quand le découpage « nombre | unité »
échoue (`2\times3\,m`, `3m+2m`, `10^{3}\,m`), `readStudentCalculation` (`student-calculation.ts`)
marque les unités (`\operatorname{\mathrm{m}}`, `\mathrm{m}`, `\min`, lettres nues collées à un nombre)
en `\unit{…}`, lit le calcul avec `parseLatex` (ADR 0031), refuse un mélange de grandeurs avec le
message de `quantityProblem` (« On ne peut pas ajouter un nombre sans unité et une longueur. » pour
`3+2 m`), puis réduit par `tidy` à **une** grandeur, jugée comme toute réponse (conversion, unité
imposée). La forme se juge sur la partie numérique, la saisie sans ses unités (`studentValueLatex` :
`2\times3`, `3+2`), comme une case sans unité en mode « nombre simple » (notation scientifique en
plus) : un calcul non effectué est `bad_form`. Une écriture d'unité ambiguë (`kg/m.s`) et une durée
composée ne passent pas par cette lecture. Limite : un calcul à deux unités avec unité imposée
(`3 h + 30 min`, `min` imposée) reçoit le message d'unité imposée (la grandeur réduite est en h).

Zéros finaux de la partie numérique (décision de l'auteur du 2026-11-26) : une somme en euros
(unité tapée `€`, `euro(s)`, `EUR`) écrite avec exactement deux décimales (`3,70 €`) est juste, sans
violation `zeros` (les centimes) ; une case à arrondir garde les zéros de son arrondi (`3,0 m` au
dixième). Toute autre écriture suit la règle `zeros` (`3,70 m` perfectible). Détail :
[questions.md](questions.md) § Validation d'une case, **Zéros finaux** (`questions/meaningful-zeros.ts`).

Messages : une réponse fausse dans une case à unité ne montre que les messages où **l'unité** est
en cause (unité manquante, autre grandeur, unité imposée, mélange de grandeurs) ; une valeur fausse
ou illisible (`7 m` pour 6 m, `2\times3\,m` pour 7 m, `2\sqrt{2}\,m`, `3x\,m`) reçoit le message
général de la case, pas « Valeur incorrecte. ». Les messages d'unité ont été validés par David :
ne pas les reformuler sans lui.

Le refus de grandeur (« Cette unité ne mesure pas la bonne grandeur. ») n'ajoute « Pour un produit
d'unités, écris m·s. » que si les lettres collées de l'élève, lues comme un produit, mesurent la
grandeur attendue (`5ms` pour des m·s) — décision de David du 2026-10-19.

_Vérifié le 2026-12-08._

## Tests qui verrouillent le contrat

- `src/lib/mathAST/cli/web/__tests__/grandeurs.test.ts` — les étiquettes justes dans la console
  (les cas du bug « 10 m/s »).
- `src/lib/atelier/__tests__/grandeurs-calcul.test.ts`, `grandeurs-ecriture.test.ts` — Calcul,
  écriture naturelle et durées composées.
- `src/lib/mathAST/tidy/__tests__/tidy-written-unit.test.ts` — `tidy`, une unité tapée.
- `src/lib/atelier/__tests__/unite-du-resultat.test.ts` — la même unité dans `tidy`, `{{eval}}` et
  l'Atelier (les cas validés le 2026-11-03), durées en h-min-s.
- `src/lib/questions/generator/__tests__/eval-grandeurs.test.ts` — `{{eval}}`.
- `src/lib/questions/units/__tests__/` — la correction des cases à unité (README du dossier).

_Vérifié le 2026-12-08._
