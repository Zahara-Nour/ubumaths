---
title: Lot codes-angles — angles égaux (n° 91) et angle droit à un sommet de trois côtés (n° 92)
date: 2026-11-29
status: outil 91 livré (#3407), outil 92 à faire
---

# Lot `codes-angles`

## Reprendre ici

_Mis à jour le 2026-11-29, après #3407._

- **État** : outil 91 livré (#3407, mergée) ; outil 92 pas commencé. · **Prochaine action** : phase 0
  du 92 (angle droit à un sommet de trois côtés, « AHB rectangle en H » : nommer l'angle par trois
  points), puis `pnpm prevenir question`. · **En attente de David** : rien. · **Pièges en cours** :
  un seul lot à la fois sur `codes.ts` ; un coin porte un seul code (carré OU arcs) ; coin rentrant
  mesuré sous 180° (limite connue). · **Worktree / branche** : retirés par `pr:merger` ; en recréer
  un (`../ubumaths-wt-outil-codes-angles`, `feat/outil-codes-angles-92`).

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
