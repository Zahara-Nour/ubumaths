# Chantier `outil-colorier-region` — outil n° 82, colorier une région dans la case « figure »

## Reprendre ici

_Mis à jour le 2026-11-29, tout le code écrit et testé, PR pas encore ouverte._

- **État** : `merge origin/main` fait (conflits avec `compas-arcs` résolus). Écrits : la couronne (`sauf disque(…)`,
  `hole`, `REGION_HOLE_NAME`, `regionCircles`), `colorier(x;y)` (`answer.ts`), `construction/region.ts` (grille,
  zones, `judgeRegion`, `assertRegion`, `coloredRuns`, `regionSolution`), les branchements (`judge.ts`,
  `positions-setup.ts`, `drawing.ts`, `instruments.ts`, `composite.ts`, `instance-generator.ts`), l'écran
  (`FigureACompleterView.svelte` : outil Colorier, consigne, zone coloriée, correction hachurée), la doc
  (`questions.md`, `ubumark.md`). Tests : `construction-region.test.ts` (41), rendu (4), `check-template-figure`
  (2) verts ; rendu vu par capture (disque juste, couronne dans l'enclos, correction hachurée).
- **Prochaine action** : corriger les 2 tests de `construction-parser.test.ts` (« outil inconnu », « vérification
  inconnue » : la liste des outils et des vérifications du message gagne `colorier`), puis `check:incremental`
  (verrou pris par une autre session à 11 h), `types:cliquet`, revue `code-reviewer` (Opus : correction des
  réponses), un seul push, PR, `pr:merger`.
- **En attente de David** : rien (Q3 tranchée le 2026-11-29 : `polygone(…)` seul, pas de `rectangle(…)`).
- **Pièges** : les zones se calculent sur les traits de la FIN (un cercle tracé après coup coupe la zone
  coloriée) ; le cercle entier doit tenir dans la fenêtre, même dans un enclos.
- **Worktree / branche** : `../ubumaths-wt-outil-colorier-region`, `feat/outil-colorier-region`.

## Phase 0 (2026-11-29)

Source : `outils-manquants.md` n° 82 (6-163, 6-164), journal archivé `idees-6e-cercles` (O1).

- **Geste** : outil « Colorier » (pot de peinture) : un toucher colore la zone fermée qui l'entoure, jusqu'aux
  traits de la figure (murs) et de l'élève (son cercle) ; retoucher une zone coloriée la décolore.
- **Syntaxe** : `verifier: colorier disque(O, rayon=3 cm)` ; `verifier: colorier disque(P, rayon=4 cm) dans
polygone(A, B, C, D)` (partie commune).
- **Juste** : la zone coloriée à la fin = la région, à ~1 mm près du bord.
- **Messages** : extérieur colorié ; rien colorié ; mauvais rayon (celui du juge du cercle) ; au-delà des murs ;
  zone ouverte (« Trace d'abord le bord de la région. »).
- **Auteur** : région vide ou hors de la fenêtre, point inconnu, palette sans compas → refusé.
- **Correction** : la région hachurée, cercle en pointillés.

Réponses de David : Q1 (pot de peinture) oui ; Q2 (couronne `sauf`) : d'abord « je te suis » (pas maintenant), puis « fais la couronne aussi » (2026-11-29) → à faire ; Q3 (enclos rectangle ou
polygone) : `polygone(…)` seul, sur ma recommandation, « je te suis » (2026-11-29).

## Journal

- 2026-11-29 : lot déjà réservé (542f0780ea) ; phase 0 posée, « je te suis ».
- 2026-11-29 : types et parseur écrits (WIP) ; David demande la couronne aussi.
- 2026-11-29 : couronne, juge, écran, tests et doc écrits ; reste 2 tests du parseur, la revue et la PR.
