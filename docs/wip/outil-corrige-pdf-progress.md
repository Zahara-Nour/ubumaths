---
title: Lot d'outils corrige-pdf (outil 24 : corrigé PDF des gestes de tracé)
date: 2026-11-30
status: phase 0 envoyée à David le 2026-11-30, en attente de sa réponse
---

# Lot `corrige-pdf` — outil 24

## Reprendre ici

_Mis à jour le 2026-11-30, avant la première PR._

- **État** : outil vérifié dans le code et mesuré ; phase 0 posée (ci-dessous) · **Prochaine action** : coder selon la réponse de David · **En attente de David** : périmètre (questions A à C) · **Pièges en cours** : un script de mesure hors du paquet doit être en `.mts` (`logger.ts` fait un `await` de premier niveau) · **Worktree / branche** : `../ubumaths-wt-outil-corrige-pdf`, `feat/outil-corrige-pdf`

## Ce qui reste de la ligne 24 (vérifié le 2026-11-30)

La ligne d'`outils-manquants.md` est en partie périmée : vecteur, somme de vecteurs, droite
verticale et `solution: oui` du repère (```courbe) sont livrés (V108, `dessineParLeBloc` de
`serie-automatismes.ts`).

Mesure : chaque modèle publié de la base locale (2 676) figé en série avec 6 graines ;
2 468 passent, 208 sont refusés :

| Refus                                         | Modèles | Niveaux               |
| --------------------------------------------- | ------- | --------------------- |
| ```ranger (démonstration à remettre en ordre) | 88      | surtout 2de, 1re, Tle |
| ```figure-a-completer                         | 42      | école, collège        |
| question à programme (refus voulu)            | 22      | —                     |
| ```operation posée                            | 21      | école, 6e             |
| `partage, `monnaie, ```collection             | 21      | école, 4e             |
| `patron, `cubes                               | 6       | CM, 6e, 4e            |
| ```line `representer:` (intervalle)           | 2       | 2de                   |
| ```trig `placer:`                             | 1       | 1re                   |
| ```solide (vecteur à tracer)                  | 1       | Tle                   |
| correction générée (mode B)                   | 1       | 2de                   |

Les dessins existent déjà côté Typst : crochets d'intervalle (`number-line-typst.ts`), points
du cercle (`trig-circle-typst.ts`), flèche juste d'un solide (`solideSolutionVector`, option
`solved` de `generateEspaceTypst`, appelée par personne en prod).

## Phase 0 (envoyée le 2026-11-30)

Cœur de l'outil 24 (lycée), une PR :

1. **Intervalle à représenter** (2de) — énoncé : la droite graduée seule ; corrigé :
   l'intervalle en vert avec ses crochets. Ex. « Représenter [−1 ; 3[ » → trait vert de −1 à
   3, crochet fermé en −1, ouvert en 3.
2. **Point à placer sur le cercle trigonométrique** (1re) — énoncé : le cercle et ses crans,
   sans point ; corrigé : M posé en vert à 2π/3, avec son nom.
3. **Vecteur à tracer dans un solide** (Tle) — énoncé : le solide seul ; corrigé : la flèche
   juste, en vert.

Limite / erreur : bloc en retrait ou cité, réponse attendue illisible → la série est refusée
avec un message qui le dit au prof (comme les autres gestes).

Questions à David :

- **A.** Les 88 démonstrations à remettre en ordre (```ranger) : les faire entrer dans les
  séries (énoncé : étapes mélangées, numérotées ; corrigé : la démonstration dans l'ordre) ?
- **B.** Les gestes d'école et de collège (figure à compléter, opération posée, partage,
  monnaie, collection, patron, cubes : ~90 modèles) : dans ce lot, ou une ligne neuve
  d'`outils-manquants.md` ?
- **C.** Correction générée (mode B, 1 modèle) : la figer aussi, ou laisser le refus ?
