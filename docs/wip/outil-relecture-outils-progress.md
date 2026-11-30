---
title: Chantier outil-relecture-outils — sonde des figures en choix (87), page à cocher qui dessine patron et robot (43)
date: 2026-11-30
status: en cours — 87 livré (#3503), reste 43
---

# Chantier `outil-relecture-outils`

## Reprendre ici

_Mis à jour le 2026-12-01, après #3503._

- **État** : outil 87 livré (#3503, `scripts/lib/lignes-a-sonder.ts`). Reste l'outil 43.
- **Prochaine action** : outil 43 (page à cocher qui dessine ` ```patron ` et ` ```robot `) : vérifier qu'il manque encore, lire `docs/archive/wip/questions-cm1-progress.md` § 25 undecies, puis phase 0.
- **En attente de David** : rien.
- **Pièges en cours** : 43 dessine ` ```robot ` : `robot-executer` est fini (#3463).
- **Worktree / branche** : à recréer pour le 43 (`../ubumaths-wt-outil-relecture-outils`, `feat/outil-relecture-outils-43`).

## Outils du lot

1. **87** — `sonde-figures` voit les figures posées dans un élément de ` ````choix ` (et d'`associer`).
2. **43** — page à cocher : dessiner ` ```patron ` et ` ```robot ` au lieu de leur source.

## Outil 87 — mesure (2026-11-30)

- `scripts/questions/sonde-figures.ts` passe le texte entier à `findFigureBlocks`, qui ne voit qu'un
  ` ```figure ` en début de ligne. Dans un choix, la figure est écrite `- ```figure` puis en retrait
  de 2 espaces : jamais lue.
- 12 modèles des lots de `scripts/questions/` ont une figure dans un choix. Exemple
  `idees-6e-geometrie-base-publies/7685b599.json` : « 20 tirages, 19 blocs, 0 problème », sans
  aucune figure des choix lue (les 19 blocs viennent d'ailleurs).
- `sonde-courbes.ts` a déjà corrigé le même trou pour les courbes (`lignesASonder`, lot 5a de Tle
  techno).

## Outil 87 — phase 0 validée (David, 2026-11-30 : « je valide tes recos »)

- La sonde lit aussi les figures des éléments de choix **et d'associer** (même décalage « - » + 2
  espaces) ; texte sans bloc à éléments : lu comme avant.
- Façon de faire : la fonction de `sonde-courbes` (`lignesASonder`) passe dans
  `scripts/lib/lignes-a-sonder.ts`, partagée par les deux sondes. Les modèles ne font pas partie du
  lot : on les sonde, on rapporte, on ne les corrige pas ici.

## Outil 87 — fait (2026-11-30)

- Test `scripts/lib/lignes-a-sonder.test.ts` : 3 rouges sur 4 sans le retrait du décalage, 4 verts avec.
- Les 12 modèles concernés, 100 tirages : l'ancienne sonde lisait 668 figures (0 pour
  `cm2-16/01` et `idees-6e-distances-neufs/n1`), la nouvelle 2 454 ; **0 problème**.
- `sonde-courbes` inchangée dans ses résultats (`1spe-analyse-a`, 30 tirages : 0 problème).
- Doc : `docs/pratiques/couvrir-un-niveau.md` (piège « `sonde-courbes` ne voit pas les courbes
  d'une case choix » retiré : périmé).
