# Chantier `outil-colorier-region` — outil n° 82, colorier une région dans la case « figure »

## Reprendre ici

_Mis à jour le 2026-11-29, revue faite, PR en cours d'ouverture._

- **État** : code, tests et doc finis ; `origin/main` fusionné (outil n° 83 `segment_somme` gardé à côté) ;
  revue `code-reviewer` (Opus) faite, finding n° 1 corrigé (« Trace d'abord le bord » seulement sans cercle).
- **Prochaine action** : PR ouverte → `pr:merger`, puis clôture (outil n° 82 dans `outils-manquants.md`).
- **Suites possibles (mineures, revue)** : plafond de 20 objets atteint en silence après beaucoup de touchers
  (retirer le toucher qui s'annule) ; grille recalculée à chaque toucher à l'écran (cache des murs) ; test de
  rendu qui ne vérifie pas la position de la zone coloriée.
- **En attente de David** : rien.
- **Pièges** : les zones se calculent sur les traits de la FIN ; le cercle entier doit tenir dans la fenêtre.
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
- 2026-11-29 : tests du parseur corrigés, fusion de `origin/main`, revue Opus : message « trace le bord » réservé à l'élève sans cercle (un cercle faux qui sort de la fenêtre a le message du juge des cercles).
