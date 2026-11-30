---
title: Lot d'outils `figure-controles` (outils n° 1, puis 71)
date: 2026-11-30
status: phase 0 de l'outil 1 proposée, en attente de David
---

# Lot `figure-controles` — outils n° 1, puis 71

## Reprendre ici

_Mis à jour le 2026-11-30, à l'ouverture du chantier._

- **État** : lot réservé (`pnpm outils lancer`), phase 0 de l'outil 1 proposée (§ 1), rien codé.
- **Prochaine action** : réponse de David aux questions du § 1, puis tests rouges de 1a.
- **En attente de David** : questions Q1 à Q5 du § 1.
- **Pièges en cours** : même module que `figure-rendu` (en cours) : `merge origin/main` avant chaque PR.
- **Worktree / branche** : `../ubumaths-wt-outil-figure-controles`, `feat/outil-figure-controles`.

---

## 0. Ce que dit la liste (outils-manquants.md § 1)

- **n° 1** — reste : image par translation tracée (3e) ; angle non adjacent au côté (`controles-figure` § 21) ;
  image d'une droite, d'une demi-droite, d'un cercle par `symetrique par d` (aujourd'hui seuls les segments et
  les côtés de polygones sont transformés, `symmetry.ts`). 6-207, 3-024 à 026.
- **n° 71** — rotation et homothétie sur papier uni (après le n° 1, phase 0 à part).
- Décisions passées : 2026-11-06, translation « pas maintenant », angle non adjacent « pas d'outil » (le modèle
  pose le calcul du 3e angle dans une case). 2026-11-30 : David veut faire **tous** les outils restants.

Code lu : `src/lib/questions/construction/symmetry.ts` (juge par morceaux fusionnés, messages « glissé »,
« axe oblique », « il manque », « dépasse »), `point.ts`, `types/construction.ts` (palette `symetrique` :
segment, droite, équerre, compas ; tracés élève : segment, droite, demi-droite, cercle).

## 1. Phase 0 — outil n° 1 (proposée le 2026-11-30)

Découpage proposé : **trois PR**, 1a puis 1b puis 1c.

### 1a. Symétrique d'une droite, d'une demi-droite, d'un cercle (6-207, 6e « symétrie axiale »)

Rien de neuf à écrire pour l'auteur : `symetrique par d` transforme désormais **aussi** les droites, demi-droites
et cercles de la figure (sauf l'axe). Exemple : figure avec la droite (AB), la demi-droite [CE) et le cercle de
centre O passant par M, axe (d) ; l'élève trace (A'B'), [C'E') et le cercle de centre O'.

- **Nominal** : la droite image tracée à l'outil Droite (n'importe quels deux points dessus) ; la demi-droite à
  l'outil Demi-droite, partant de l'image de l'origine et du bon côté ; le cercle au compas, centre sur l'image du
  centre, même rayon. Juste.
- **Limites** : une droite image tracée en plusieurs morceaux de segments → refusée (une droite ne s'arrête pas) ;
  un segment repassé sur la droite de départ → sans effet, comme aujourd'hui.
- **Erreurs** (messages) :
  - segment posé là où il faut une droite : « Une droite ne s'arrête pas : trace-la avec l'outil Droite. » ;
  - demi-droite qui part du bon point dans le mauvais sens : « Ta demi-droite part du bon point mais pas du bon
    côté. » ;
  - cercle au bon centre, mauvais rayon : « Le symétrique d'un cercle a le même rayon. » ;
  - cercle de même rayon, centre ailleurs : « Ce cercle n'est pas à sa place : son centre doit être le symétrique
    de O. » ;
  - droite glissée au lieu d'être retournée : message « ta figure a glissé » d'aujourd'hui.
- Papier uni : centre du cercle construit (équerre + compas, comme un point symétrique), rayon pris au compas sur
  le cercle de départ. Quadrillage : la palette gagne Demi-droite et Compas seulement si la figure en a besoin.

### 1b. Image par une translation, tracée (3-024)

Syntaxe proposée, calquée sur le symétrique :

```
verifier: translation de A vers B
verifier: translation E ; F ; G de A vers B
```

« l'image de tout ce qui est tracé (sauf le vecteur) par la translation qui transforme A en B ». **Quadrillage
seulement** (le parallélogramme au compas sur papier uni = plus tard, avec le n° 71). Exemple : triangle EFG,
flèche de A vers B (3 carreaux à droite, 1 en haut) ; l'élève trace E'F'G'.

- **Nominal** : E'F'G' au segment, à la bonne place. Juste.
- **Limite** : traits repassés sur la figure ou sur la flèche → sans effet ; image en morceaux → juste.
- **Erreurs** :
  - glissé dans l'autre sens : « Tu as fait glisser dans le mauvais sens : la translation va de A vers B. » ;
  - glissé d'un autre vecteur : « Ta figure a bien glissé, mais pas de A vers B : compte les carreaux. » ;
  - retournée (symétrique) : « Une translation fait glisser la figure sans la retourner. » ;
  - incomplète / qui dépasse : messages d'aujourd'hui.

### 1c. Triangle avec un angle non adjacent au côté (5e, somme des angles)

`verifier: triangle AB = 6 ; CAB = 40 ; ACB = 75` : l'élève doit d'abord calculer l'angle en B (65°), puis
construire comme aujourd'hui (rapporteur en A et en B).

- **Nominal** : 40° en A, 65° en B → juste.
- **Erreur typique** : 75° posé en B → « 75°, c'est l'angle en C : calcule d'abord l'angle en B. »
- Le 2026-11-06 tu avais dit « pas d'outil » (le calcul dans une case, puis la construction par les angles
  adjacents). D'où Q4.

### Questions

- **Q1** — 1a : les messages ci-dessus te vont ? (recommandé : oui)
- **Q2** — 1b : syntaxe `translation de A vers B` (recommandé), ou `translation par AB` ?
- **Q3** — 1b : quadrillage seulement, papier uni avec le n° 71 (recommandé) ?
- **Q4** — 1c : on le fait quand même (recommandé : oui, petit, et le message « 75°, c'est l'angle en C » vaut la
  peine), ou on garde « pas d'outil » ?
- **Q5** — Ordre 1a → 1b → 1c, une PR chacun (recommandé) ?
