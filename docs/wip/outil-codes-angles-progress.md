---
title: Lot codes-angles — angles égaux (n° 91) et angle droit à un sommet de trois côtés (n° 92)
date: 2026-11-29
status: outils 91 (#3407) et 92 (#3424) livrés, lot fini
---

# Lot `codes-angles`

## Reprendre ici

_Mis à jour le 2026-11-29, après #3424._

- **État** : lot fini : outil 91 (#3407) et outil 92 (#3424) livrés, passés au § 4 « Livré »
  d'`outils-manquants.md` ; lot `codes-angles` marqué fait dans `outils-lots.md`. · **Prochaine
  action** : aucune ; journal à verser (archive) quand David clôt le chantier. Le lot suivant sur
  `codes.ts` est `codes-symetrique` (n° 94). · **En attente de David** : rien. · **Pièges en
  cours** : un coin porte un seul code ; coin rentrant mesuré sous 180° ; un point où se croisent
  deux segments n'est un sommet que s'il est le bout d'un côté. · **Worktree / branche** : retirés
  par `pr:merger`.

## Outil n° 91 — phase 0 (2026-11-29)

Points : CM2-088 (coder des angles de même mesure), CM1-103 et CM2-093 (égalités d'angles des
figures usuelles : triangle isocèle, équilatéral, losange, parallélogramme). Aujourd'hui l'outil
`codes` (#3369) pose les traits des côtés et le petit carré de l'angle droit ; il ne pose pas les
petits arcs.

### Ce que voit l'élève

La même figure à compléter, le même outil **Codes**. Toucher un côté ne change pas (1, 2, 3 traits,
puis rien). **Toucher un coin fait maintenant tourner** : petit carré → un arc → deux arcs → trois
arcs → rien (Q1). Un coin porte un seul code à la fois.

### Comment c'est jugé

Comme les côtés : même nombre d'arcs = même mesure. Chaque égalité de l'énoncé doit être codée,
aucun code ne doit être faux ; un code juste en plus est accepté (règle de #3369).

- **Nominal** — « ABC est isocèle en A : code ses côtés et ses angles égaux. » L'élève met un trait
  sur [AB] et [AC], un arc en B et un arc en C → juste.
- **Limite** — deux arcs en B et deux en C → juste. Il code aussi l'angle en A d'un arc alors que
  A ne mesure pas comme B → faux (voir erreur). Losange ABCD : un arc en A et en C, deux arcs en B
  et en D → juste ; un arc partout → faux (A et B ne mesurent pas pareil).
- **Erreur** — un arc en B seulement → faux, « Les angles en B et en C ont la même mesure :
  code-les de la même façon. » Un arc en A et un en B, de mesures différentes → faux, « Les angles
  en A et en B n'ont pas la même mesure : ne les code pas de la même façon. » Avec l'outil noms,
  il nomme mal et l'égalité est fausse sur son dessin → « Sur la figure, les angles en B et en C
  n'ont pas la même mesure. »

### Syntaxe d'auteur proposée

````text
```figure-a-completer
fenetre: 0 ; 10 ; 0 ; 7
outils: codes
verifier: codes AB = AC ; angle B = angle C
---
A = point(5, 6)
B = point(2, 1)
C = point(8, 1)
polygone(A, B, C)
```
````

- `angle B = angle C` (ou `angle A = angle B = angle C` pour l'équilatéral), à côté de
  `AB = AC` et `angle droit A`, séparés par `;`.
- Égalité fausse sur le dessin de l'auteur (à 1,5° près, comme l'angle droit) → refusée à
  l'écriture, avec sa ligne.
- Correction : un arc pour la première égalité d'angles, deux pour la deuxième, trois pour la
  troisième (comme les traits).
- PDF : rien de neuf (figure sans codes, l'élève code au crayon).

### Questions à David

- **Q1** — Ordre au toucher d'un coin : **je propose carré → 1 arc → 2 arcs → 3 arcs → rien**
  (le carré d'abord : c'est le plus fréquent en CM1). Autre choix : un outil « Angles » à part.
- **Q2** — Un angle droit codé d'un arc au lieu du carré, quand l'énoncé dit seulement
  « angle B = angle C » (deux angles droits) : **je propose d'accepter** (c'est vrai et bien codé).
  Mais si l'énoncé dit `angle droit B`, il faut le carré.
- **Q3** — Le nom à trois lettres (`angle ABC = angle ACB`) : **je propose de l'écrire avec le 92**
  (c'est lui qui en a besoin, quand un sommet a plus de deux côtés) ; le 91 ne prend que la lettre
  du sommet, qui suffit aux figures usuelles.
- **Q4** — Arcs dessinés : un, deux ou trois petits arcs concentriques dans le coin, comme
  `angle(…, marque=…)` les dessine déjà dans le langage des figures. D'accord ?

## Outil n° 92 — phase 0 (2026-11-29)

Points : 5-131 (tracer une hauteur), 5-062 (hauteur), CM1-100 et CM2-089 (droites
perpendiculaires). Aujourd'hui le petit carré ne se pose qu'au coin d'un sommet qui a **deux**
côtés. Au pied H d'une hauteur, il y en a trois ([HA], [HB], [HC]) : `angle droit H` est refusé à
l'auteur, et l'élève n'a aucun coin à toucher en H.

### Ce que voit l'élève

La même figure, le même outil **Codes**. En H, **chaque coin a sa propre cible** (dans le coin,
comme aujourd'hui) : le coin AHB et le coin AHC sont deux cibles. Toucher un coin fait tourner son
code comme au 91 (carré → 1, 2, 3 arcs → rien). Le coin « plat » BHC (les deux moitiés de [BC])
n'a pas de cible. Deux segments qui se croisent en O : quatre coins, quatre cibles.

Le pied H **posé sur le côté** [BC] (l'auteur écrit le triangle, puis la hauteur [AH]) compte
comme s'il coupait [BC] en deux : l'auteur n'a pas à tracer [BH] et [HC] à part. Pour les traits,
[BC] reste un seul côté.

### Comment c'est jugé

- **Nominal** — « Trace la hauteur issue de A… AHB est rectangle en H : code-le. » (énoncé
  `angle droit AHB`). L'élève pose le carré dans le coin AHB → juste.
- **Limite** — il le pose dans le coin AHC (droit lui aussi) → voir Q1. Il code AHB et AHC → juste
  (le second est vrai, un code juste en plus est accepté).
- **Erreur** — aucun carré en H → faux, « L'angle AHB est droit : code-le. » Un carré dans un coin
  qui n'est pas droit (en B) → faux, « L'angle en B n'est pas droit : retire son code. » ; dans un
  coin de H qui n'est pas droit, « L'angle AHB n'est pas droit : retire son code. »

### Syntaxe d'auteur proposée

````text
```figure-a-completer
outils: codes
verifier: codes angle droit AHB
---
A = point(3, 6)
B = point(0, 1)
C = point(9, 1)
H = point(3, 1)
polygone(A, B, C)
segment(A, H)
```
````

- `angle droit AHB` : trois lettres, le sommet au milieu (comme \(\widehat{AHB}\)). `angle
droit A` reste juste pour un sommet de deux côtés.
- Refusé à l'écriture, avec sa ligne : `angle droit H` quand H a plus de deux côtés (« écrire
  `angle droit AHB` ») ; [HA] ou [HB] qui n'est pas tracé ; un angle qui n'est pas droit sur le
  dessin de l'auteur.
- Correction : le carré dans le coin AHB.
- Avec l'outil **noms**, l'angle est lu avec les lettres de l'élève, comme aujourd'hui.
- PDF : rien de neuf.

### Questions à David

- **Q1** — Énoncé « AHB rectangle en H », l'élève met le carré dans le coin **AHC** au lieu de AHB :
  **je propose d'accepter** (un seul carré au pied suffit à dire que (AH) et (BC) sont
  perpendiculaires ; c'est ce que fait un élève au cahier). Autre choix : exiger le coin nommé.
- **Q2** — Les arcs aussi à trois lettres : `angle BAD = angle DAC` (une bissectrice [AD] : deux
  coins en A, un arc dans chacun). **Je propose de le faire dans la même PR** (même mécanique ; c'est
  le Q3 du 91, laissé au 92). Autre choix : le carré seul.
- **Q3** — Un sommet où passe une hauteur, comme A ci-dessus, a trois côtés ([AB], [AH], [AC]) :
  on ne peut plus y coder le grand angle BAC (il couvre deux coins). **Je propose de le laisser**
  (aucun point du programme ne code BAC et la hauteur à la fois). D'accord ?

## Journal

- 2026-11-29 : lot réservé (5b3981110b) ; worktree ouvert par `pnpm outils lancer`. Code lu :
  `construction/codes.ts` (juge, garde de l'auteur, correction), geste des coins dans
  `FigureCodesView.svelte`. Phase 0 du 91 écrite.
- 2026-11-29 : David : « je te suis » (Q1 carré → 1, 2, 3 arcs → rien ; Q2 angles droits égaux codés
  d'arcs acceptés ; Q3 nom à trois lettres laissé au 92 ; Q4 arcs comme `arc`, `arcs2`, `arcs3`).
- 2026-11-29 : outil 91 codé. Ajout : `equalAngles` dans `CodesCheck` ; `angle B = angle C` lu par
  `readCodes` (refus : angle seul, angle dans deux égalités ou aussi en `angle droit`, plus de trois
  égalités) ; réponse `arc(x;y;n)` ; garde d'auteur (coin de deux côtés, égalité vraie à 1,5°) ;
  jugement comme les traits ; correction 1, 2, 3 arcs. Écran : coin qui tourne, arcs de 14 px (11
  trop petits aux coins aigus) et cible du coin éloignée à 28 px pour ne pas les couvrir. Rendu vu
  dans le navigateur des tests (losange, arcs posés puis correction). Reste vu : les noms des points
  de la figure (B en bas) touchent les arcs, comme ils touchaient déjà le carré (placement des
  étiquettes du langage des figures, hors de ce lot).
- 2026-11-29 : revue `code-reviewer` (Opus), rien de bloquant. Corrigé : deux carrés sur des angles
  égaux (énoncé `angle A = angle B`) donnaient « code-les de la même façon » alors qu'ils l'étaient →
  « code-les du même nombre de petits arcs » ; tests ajoutés (code faux avec les lettres de l'élève,
  cas juste et forme des arcs à l'écran). Laissé : coin rentrant d'un polygone concave mesuré sous
  180° (`acos`), déjà vrai pour l'angle droit (#3369) ; aucune figure usuelle du programme n'en a.
- 2026-11-29 : #3407 mergée (outil 91), passé au § 4 « Livré » d'`outils-manquants.md`.
- 2026-11-29 : worktree recréé (`feat/outil-codes-angles-92`). Code relu : `cornerSidesOf` (coin =
  sommet de deux côtés exactement), réponse `droit(x;y)` (un sommet, pas un coin). Phase 0 du 92
  écrite.
- 2026-11-29 : David : « je te suis » (Q1 carré dans un autre coin droit au même pied, entre les
  mêmes deux droites : accepté ; Q2 arcs à trois lettres dans la même PR ; Q3 grand angle coupé par
  un côté : laissé).
- 2026-11-29 : outil 92 codé. `codesCorners` (coins entre côtés voisins ; pied posé sur un côté =
  côté coupé en deux pour les coins) ; angles à trois lettres lus par `readCodes` (droit et arcs) ;
  réponse `droit(x;y;x1;y1;x2;y2)` / `arc(…;n)` au sommet de plusieurs coins ; Q1 par `sameLines`.
  Écran : une cible par coin, plus loin du sommet dans un coin étroit. Rendu vu (captures du
  navigateur des tests) : deux cibles en H et en A, carré au pied, arcs de bissectrice justes.
  Limite : le point où se croisent deux segments n'est un sommet que s'il est le bout d'un côté
  tracé (`segment(O, C)`). Reste vu : la lettre H touche le carré (placement des étiquettes, déjà
  noté au 91).
- 2026-11-29 : revue `code-reviewer` (Opus) : aucun bug de correction. Corrigé : message à l'auteur
  pour deux segments croisés sans être coupés (« écrire segment(O, …) ») ; aide du catalogue
  (`figure-a-completer.ts`) ; coin dit à voix haute par les sommets de ses côtés (« Angle au sommet
  3, entre les sommets 1 et 2 ») ; test qui vérifie le coin où la correction dessine le carré.
  `utilitaires-et-demos.md` inchangée (elle décrit le catalogue, pas le texte d'aide d'un bloc).
