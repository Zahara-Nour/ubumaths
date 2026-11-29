---
title: Lot codes-symetrique — coder la construction d'un symétrique (n° 94)
date: 2026-11-29
status: clos le 2026-11-29, outil 94 livré (#3427), journal versé
---

# Lot `codes-symetrique`

## Reprendre ici

_Mis à jour le 2026-11-29, après #3427 : lot clos, journal versé._

- **État** : clos ; outil 94 livré (#3427), au § 4 « Livré » d'`outils-manquants.md` ; le durable est
  dans `docs/systeme/questions.md` et `docs/systeme/ubumark.md` (`codes symetrique`). · **Prochaine
  action** : aucune. · **En attente de David** : rien. · **Worktree / branche** : aucun (retirés par
  `pr:merger`).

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

## Historique

- 2026-11-29 : lot réservé par `pnpm outils lancer` ; phase 0 de l'outil 94 écrite.
- 2026-11-29 : David : « je te suis » (Q1 figure donnée, l'élève code seulement ; Q2 deux paires à
  la même distance codées pareil : juste ; Q3 ligne `codes symetrique …` seule).
- 2026-11-29 : outil 94 codé. `CodesCheck.symmetric` lu par `readCodes` (`codes symetrique A ; B
par d`, `symétrique` admis, 1 à 3 points, refusé mêlé à d'autres faits ou avec l'outil noms) ;
  `codesSides(shapes, check)` coupe [AA'] en deux moitiés (`half`) au pied caché `⊥A` et ajoute deux
  bouts d'axe (`axis`, sans trait) : les coins du pied viennent de `codesCorners` sans changement ;
  garde de l'auteur (axe tracé, [AA'] tracé, A hors de l'axe, A' symétrique) ; jugement : codes faux
  d'abord (message « La moitié de [AA'] et la moitié de [BB'] … »), puis moitiés, puis carré au pied ;
  correction 1, 2, 3 traits et un carré. Écran : moitiés et coins du pied dits à voix haute
  (« Moitié de [AA'] du côté de A », « Angle 1 au pied de [AA'] sur l'axe »). Rendu vu (captures du
  navigateur des tests) : traits et carrés posés, puis la correction en vert au verso. Exemple
  ajouté au catalogue des blocs ; docs `questions.md` et `ubumark.md` (`utilitaires-et-demos.md`
  inchangée : elle décrit le catalogue, pas le texte d’aide d’un bloc).
- 2026-11-29 : revue `code-reviewer` (Opus). Corrigé : deux [PP'] de même pied (superposés) :
  garde, la correction elle-même était jugée fausse ; axe segment ou demi-droite : refusé (côté
  touchable, pied hors du trait), une droite seulement ; sommet tracé au pied : refusé (caché par le
  pied) ; rangs de lecture à voix haute sans les pieds cachés ; test du trait sur l'axe renommé (ses
  bouts ne sont pas des sommets). `check:incremental` 0 erreur, `types:cliquet` tenu.
- 2026-11-29 : deux fusions d'`origin/main` (conflits de doc et de catalogue avec #3426, #3429,
  #3430, les deux côtés gardés) ; #3427 mergée. Lot clos, journal versé.
