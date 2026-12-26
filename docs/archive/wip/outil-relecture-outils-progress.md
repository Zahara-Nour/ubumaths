---
title: Chantier outil-relecture-outils — sonde des figures en choix (87), page à cocher qui dessine patron et robot (43)
date: 2026-11-30
status: clos le 2026-12-01 (#3503, #3510)
---

# Chantier `outil-relecture-outils`

## Reprendre ici

_Mis à jour le 2026-12-01, après #3510._

- **État** : chantier clos. 87 livré (#3503), 43 livré (#3510) : la page à cocher dessine ` ```patron ` et ` ```robot `, réponse juste comprise.
- **Prochaine action** : aucune. · **En attente de David** : rien. · **Worktree / branche** : retirés.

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

## Outil 43 (2026-12-01, #3510)

- Phase 0 validée par David (option A : la page redessine le quadrillage du robot elle-même, l'appli n'est pas touchée).
- `scripts/lib/page-a-cocher.ts` : `patron` (regarder, `designer:`, `completer:`) et `robot` (seul, `produire:`, `executer:`) ; `attenduLisible` (robot : `expectedAnswerLatex` ; patron : « face N » ou « le patron complet, dessiné »).
- Piège : `readFacesAnswer` compte les faces de 0 (« Face 1 » à l'écran = 0).
- Vérifié à l'écran : `cm1-8f`, `ce1-11`, `ce2-10`, à 1200 et 390 px, Chromium et WebKit, sans débordement ni erreur de console. Revue `code-reviewer` : aucun défaut, trois tests resserrés (coordonnées).
