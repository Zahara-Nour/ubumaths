---
title: Chantier outil-relecture-outils — sonde des figures en choix (87), page à cocher qui dessine patron et robot (43)
date: 2026-11-30
status: en cours — outil 87 codé, PR à ouvrir
---

# Chantier `outil-relecture-outils`

## Reprendre ici

_Mis à jour le 2026-11-30, à l'ouverture._

- **État** : outil 87 codé (`scripts/lib/lignes-a-sonder.ts`, partagé par `sonde-figures` et `sonde-courbes`), tests verts, PR à ouvrir.
- **Prochaine action** : PR du 87 → merge → outil 43 (phase 0).
- **En attente de David** : rien.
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
