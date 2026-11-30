---
title: Chantier outil-relecture-outils — sonde des figures en choix (87), page à cocher qui dessine patron et robot (43)
date: 2026-11-30
status: en cours — outil 87, phase 0 posée
---

# Chantier `outil-relecture-outils`

## Reprendre ici

_Mis à jour le 2026-11-30, à l'ouverture._

- **État** : lot réservé (`outils-lots.md`), worktree ouvert ; outil 87 vérifié manquant, phase 0 posée à David.
- **Prochaine action** : réponse de David à la phase 0 du 87, puis tests rouges → code.
- **En attente de David** : phase 0 de l'outil 87 (ci-dessous).
- **Pièges en cours** : `sonde-courbes.ts` (`lignesASonder`) fait déjà la même chose pour les courbes : s'en servir, pas réinventer.
- **Worktree / branche** : `../ubumaths-wt-outil-relecture-outils` · `feat/outil-relecture-outils`.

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
