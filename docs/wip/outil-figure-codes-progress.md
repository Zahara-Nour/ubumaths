---
title: Lot figure-codes — poser les codes et les noms des sommets (outil n° 86)
date: 2026-11-29
status: outil 86 codé, PR à ouvrir
---

# Lot `figure-codes`

## Reprendre ici

_Mis à jour le 2026-11-29, avant la PR de l'outil 86._

- **État** : outil 86 codé (juge `codes.ts`, vue `FigureCodesView.svelte`, PDF sans noms), tests verts,
  doc à jour ; revue `code-reviewer` puis PR.
- **Prochaine action** : PR → `pnpm pr:merger` ; après le merge, ligne 86 au § 4 « Livré »
  d'`outils-manquants.md`, puis clore le lot (un seul outil).
- **En attente de David** : rien (Q1 à Q4 : « je suis tes recos », 2026-11-29).
- **Pièges en cours** : `FigureBlock.svelte` / `FigureBlockView.svelte` touchés, comme peut-être
  `colorier-region` et `demi-droite` : `merge origin/main` avant la PR.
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
- 2026-11-29 : David : « je suis tes recos » (Q1 code juste en plus accepté, Q2 angles égaux plus tard,
  Q3 symboles hors outil, Q4 un seul outil Codes qui tourne 1-2-3-rien).
- 2026-11-29 : outil 86 codé. Choix : une vue à part (`FigureCodesView.svelte`, chargée par
  `FigureBlock` quand la figure a `verifier: codes`) plutôt que d'étendre `FigureACompleterView` (2 100
  lignes, partagé avec deux lots en cours) ; réponse à part (`nom(…)`, `trait(…)`, `droit(…)`), jugée
  avant la lecture des tracés ; sommets et côtés lus par `constructionShapes` (les mêmes que le juge).
  Noms cachés à l'écran (`hidePointLabels` de `FigureBlockView`) et au PDF (option `hidePointLabels`
  d'`exportToTypst`). Outils `noms` / `codes` refusés ailleurs et dans une figure de travail. Rendu vu
  dans le navigateur des tests (captures iPhone : départ, noms, codes, corrigé) ; à la correction, les
  codes de l'élève se mêlaient aux codes attendus → seuls les attendus restent.
- 2026-11-29 : revue `code-reviewer` (Opus). Corrigé : noms en croix acceptés quand les deux
  diagonales sont tracées (ordre lu sur le contour de chaque polygone, `codesContours`) ; correction
  avec l'outil noms seul sans codes dessinés ; `codesSolution` selon la palette (jugée juste pour les
  trois palettes) ; point visible hors des sommets refusé avec `noms` ; côté ou coin codé deux fois =
  réponse forgée. Laissé : angle droit à un sommet de trois côtés (« AHB rectangle en H ») ne s'écrit
  pas, refusé à l'auteur avec un message clair ; à reprendre s'il sert à un modèle.
