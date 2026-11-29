---
title: Lot figure-codes — poser les codes et les noms des sommets (outil n° 86)
date: 2026-11-29
status: phase 0 écrite, en attente de David
---

# Lot `figure-codes`

## Reprendre ici

_Mis à jour le 2026-11-29, avant toute PR._

- **État** : lot réservé (131195d1e6) ; phase 0 de l'outil 86 écrite ci-dessous, rien de codé.
- **Prochaine action** : attendre la réponse de David aux questions Q1 à Q4, puis tests rouges.
- **En attente de David** : Q1 à Q4 de la phase 0.
- **Pièges en cours** : même composant (`FigureACompleterView.svelte`) que `colorier-region` et
  `demi-droite`, en cours : `merge origin/main` avant la PR.
- **Worktree / branche** : `../ubumaths-wt-outil-figure-codes`, `feat/outil-figure-codes`.

## Outil n° 86 — phase 0 (2026-11-29)

Points : CM1-098 (codes des angles droits et des longueurs égales), CM2-088 (mêmes codes, plus les
angles égaux). Aujourd'hui l'élève **lit** un codage (choix) ; il ne le **pose** jamais.

### Ce que voit l'élève

Une figure à compléter : un polygone déjà tracé, et deux outils.

- **Noms** : des étiquettes A, B, C… L'élève touche une étiquette, puis un sommet : la lettre s'y
  pose. Toucher un sommet nommé retire la lettre.
- **Codes** : toucher un côté pose un trait ; le toucher encore : deux traits, trois, puis plus rien.
  Toucher un coin, à l'intérieur du polygone, pose le petit carré de l'angle droit ; le toucher
  encore l'enlève.

Une question peut ne donner que l'un des deux outils : sommets déjà nommés et codes à poser, ou
codes déjà posés et noms à poser.

### Comment c'est jugé

L'énoncé dit des faits ; on lit la figure de l'élève avec **ses** noms, et ses codes doivent dire
ces faits, et rien de faux.

- **Nominal** — « Nomme le triangle ABC, isocèle en A, et code-le. » L'élève met A au sommet du
  haut, B et C en bas (dans l'ordre qu'il veut), et un trait sur [AB] et sur [AC] → juste.
- **Limite** — il met deux traits sur [AB] et deux sur [AC] → juste : même nombre de traits =
  même longueur. Il échange B et C → juste aussi.
- **Erreur** — il met A en bas à gauche et code AB = AC : sur le dessin, ces deux côtés ne sont pas
  égaux → faux, message « Sur la figure, [AB] et [AC] n'ont pas la même longueur. » Il oublie le
  trait sur [AC] → faux, « [AB] et [AC] ont la même longueur : code-les de la même façon. » Il met
  un petit carré en B → faux, « l'angle en B n'est pas droit. »

### Syntaxe d'auteur proposée

````text
```figure-a-completer
fenetre: 0 ; 10 ; 0 ; 7
outils: noms, codes
verifier: codes AB = AC
---
A = point(5, 6)
B = point(2, 1)
C = point(8, 1)
polygone(A, B, C)
```
````

- `verifier: codes AB = AC ; angle droit A` : les faits, séparés par `;` (`AB = AC = BC` pour
  trois côtés égaux, `angle droit A` pour un angle droit en A).
- `outils: noms` : les lettres de la figure sont cachées à l'élève, il les pose ; `outils: codes`
  seul : lettres affichées. Les deux : les deux gestes.
- Un fait faux sur le dessin de l'auteur (AB ≠ AC) est refusé à l'écriture, avec sa ligne.
- PDF : la figure sans codes ni noms, l'élève les pose au crayon.

### Questions à David

- **Q1** — Un code juste mais que l'énoncé ne demande pas (le rectangle : quatre angles droits
  demandés, l'élève code aussi les côtés opposés égaux) : **je propose de l'accepter** (c'est vrai et
  bien codé) ; seul un code faux fait perdre.
- **Q2** — Les angles égaux (CM2-088, petits arcs) : **je propose de les laisser pour plus tard**
  (outil 86 bis) ; CM1-098 et le gros de CM2-088 n'ont que les traits et l'angle droit.
- **Q3** — Les symboles ⊥, //, ∈, ∉ de CM2-088 : hors de cet outil (ils s'écrivent, ils ne se
  posent pas sur la figure) ; d'accord ?
- **Q4** — Le geste des codes : « toucher un côté fait tourner 1, 2, 3 traits, puis rien » (un seul
  outil), ou trois outils « 1 trait », « 2 traits », « 3 traits » ? **Je propose le premier.**

## Journal

- 2026-11-29 : lot réservé (131195d1e6) ; worktree ouvert par `pnpm outils lancer`. Code lu :
  `construction/` (juges), `FigureACompleterView.svelte`, `marque_segment` et
  `angle(…, marque="carre")` du langage des figures (déjà dessinés à l'écran et au PDF). Phase 0
  écrite.
