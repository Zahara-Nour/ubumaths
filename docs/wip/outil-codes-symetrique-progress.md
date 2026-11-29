---
title: Lot codes-symetrique — coder la construction d'un symétrique (n° 94)
date: 2026-11-29
status: phase 0 de l'outil 94 posée, en attente de David
---

# Lot `codes-symetrique`

## Reprendre ici

_Mis à jour le 2026-11-29, phase 0 posée._

- **État** : phase 0 de l'outil 94 écrite ci-dessous, rien de codé. · **Prochaine action** :
  réponse de David à Q1-Q3, puis tests rouges dans `src/lib/questions/construction/codes.ts`. ·
  **En attente de David** : Q1, Q2, Q3. · **Pièges en cours** : `verifier: codes` refuse
  aujourd'hui les noms à prime (A') et ne voit pas une droite (l'axe) comme un côté. ·
  **Worktree / branche** : `../ubumaths-wt-outil-codes-symetrique`, `feat/outil-codes-symetrique`.

## Outil n° 94 — phase 0 (2026-11-29)

Point : 6-180 (construire le symétrique d'une figure ; « coder la figure », idées 6G7B-1 et -2,
O3 du chantier `idees-6e-symetrie`). Aujourd'hui l'outil **Codes** (#3369, #3407, #3424) pose des
traits sur les côtés et des carrés ou des arcs dans les coins d'un polygone. Il refuse les noms à
prime (A') et ne regarde pas l'axe, qui est une droite et non un côté.

### Ce que voit l'élève

La figure est donnée : l'axe (d), le point A, son symétrique A', et le segment [AA'] (en
pointillés) qui coupe l'axe en un point sans nom. Même outil **Codes**, mêmes gestes : toucher une
moitié de [AA'] fait 1, 2, 3 traits puis rien ; toucher le coin au pied fait tourner le petit carré
puis les arcs. Le pied n'a pas besoin de nom.

Pour coder, il faut : **le petit carré au pied** (l'angle entre [AA'] et l'axe) et **le même code
sur les deux moitiés** de [AA']. Plusieurs points (A, B, C et leurs images) : chaque paire se code.

### Comment c'est jugé

Comme le reste de l'outil : même nombre de traits = même longueur ; tout fait doit être codé, aucun
code ne doit être faux ; un code juste en plus est accepté.

- **Nominal** — « Code la construction du symétrique de A par rapport à (d). » L'élève met le
  carré au pied et un trait sur chaque moitié → juste.
- **Limite** — trois points A, B, C : un trait sur les moitiés de [AA'], deux sur celles de [BB'],
  trois sur celles de [CC'] → juste. Un trait sur les quatre moitiés de [AA'] et [BB'] alors que A
  et B ne sont pas à la même distance de l'axe → faux (« ces deux moitiés n'ont pas la même
  longueur : ne les code pas de la même façon ») ; s'ils sont à la même distance, juste (Q2).
- **Erreur** — un trait sur une seule moitié → « Les deux moitiés de [AA'] ont la même longueur :
  code-les de la même façon. » Pas de carré au pied → « [AA'] coupe l'axe à angle droit :
  code-le. » Un carré posé ailleurs (au pied d'un angle qui n'est pas droit) → faux, message
  actuel.

### Syntaxe d'auteur proposée

```
verifier: codes symetrique A ; B ; C par d
```

Même écriture que `symetrique A ; B ; C par d` du juge de construction. La figure doit tracer
l'axe `d`, les points A', B', C' et les segments [AA'], [BB'], [CC'] ; la garde de l'auteur vérifie
que A' est bien le symétrique de A (sinon : erreur de l'auteur), et refuse un point posé sur l'axe
(rien à coder).

### Questions

- **Q1 — Figure donnée, ou construire puis coder ?** Proposé : la figure est donnée, l'élève code
  seulement (même modèle que #3369). Construire A' puis coder dans la même question touche le juge
  de symétrie et le « seul dans la figure » des vérifications : plus tard, s'il le faut.
- **Q2 — Deux paires à la même distance de l'axe codées pareil** : accepté (c'est juste sur la
  figure), comme pour les côtés d'aujourd'hui. Proposé : oui.
- **Q3 — Mêler les codes d'une symétrie aux autres faits** (`codes symetrique A par d ; AB = AC`) :
  proposé : non pour cette PR, la ligne `codes symetrique …` est seule.
