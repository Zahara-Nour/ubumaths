---
title: Lot d'outils serie-gestes-ecole (outil 112 : gestes d'école et de collège dans une série imprimée)
date: 2026-12-01
status: phase 0 validée le 2026-12-01, PR 1 en cours
---

# Lot `serie-gestes-ecole` — outil 112

## Reprendre ici

_Mis à jour le 2026-12-01, avant la première PR._

- **État** : phase 0 validée, PR 1 en cours · **Prochaine action** : PR 1 (opération, partage, collection, monnaie, patron, cubes, choix `plusieurs`) · **En attente de David** : rien · **Pièges en cours** : aucun · **Worktree / branche** : `../ubumaths-wt-outil-serie-gestes-ecole`, `feat/outil-serie-gestes-ecole`

## Mesure (2026-12-01, base locale)

`pnpm tsx scripts/series/mesurer-refus.ts <sortie.json>` : chaque modèle publié figé seul en
série, graines 1 à 6. 2 676 modèles, 115 refusés :

| Refus                                      | Modèles |
| ------------------------------------------ | ------- |
| ```figure-a-completer                      | 42      |
| ```operation (opération posée)             | 21      |
| ```partage (colorier une fraction)         | 9       |
| ```monnaie                                 | 8       |
| ```collection                              | 4       |
| ```patron                                  | 4       |
| ```cubes                                   | 2       |
| `figure-de-travail (rien noté) + `choix    | 1       |
| ```choix `plusieurs: oui` (0 case comptée) | 1       |
| question à programme (refus voulu)         | 22      |
| correction générée (mode B, refus voulu)   | 1       |

Figure à compléter, par vérification : triangle 7, cercle 6, segment 4, droite (perpendiculaire,
parallèle, médiatrice, médiane, bissectrice) 8, carré / rectangle 5, symétrique 6, point 2,
angle 1, mesure 1, droite par deux points 1.

Ce qui existe déjà au PDF : partage colorié (`solved`), opération toute écrite (`cases: aucune`),
patron et cubes résolus (`generateEspaceTypst`, `solved`), collection la plus simple
(`solutionBuild`). La figure à compléter n'a son corrigé qu'à l'écran (`showSolution`, dessins
SVG de `drawing.ts`) ; le PDF de ```figure n'est pas en vraie grandeur (largeur fixe).

## Phase 0 (envoyée le 2026-12-01)

Règle commune : à l'énoncé le dessin sans la réponse, au corrigé la réponse en vert.

1. Opération posée : carreaux du résultat vides ; corrigé = opération toute écrite.
2. Partage : figure vide ; corrigé = bonnes parts coloriées.
3. Collection, monnaie : réserve + cadre vide ; corrigé = « Une réponse possible », le moins
   d'objets (34 → 3 barres 4 cubes ; 3,45 € → 2 € + 1 € + 20 c + 20 c + 5 c).
4. Patron, cubes : à compléter ; corrigé = résolu.
5. Figure à compléter : figure de départ ; corrigé = construction attendue en vert. Figure de
   travail : imprimée seule.

Limite / erreur : bloc en retrait, cité, illisible, réponse masquée → refus avec message.

## Décisions de David (2026-12-01, « je te suis »)

- **A** : dans une série, la figure à compléter est imprimée en vraie grandeur (1 unité = 1 cm).
- **B** : construction « où tu veux » → corrigé « Une construction possible ».
- **C** : PR 1 = points 1 à 4 ; PR 2 = figure à compléter.
- **D** : le choix `plusieurs: oui` compté à tort est corrigé dans la PR 1.
