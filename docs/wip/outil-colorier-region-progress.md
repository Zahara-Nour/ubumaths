# Chantier `outil-colorier-region` — outil n° 82, colorier une région dans la case « figure »

## Reprendre ici

_Mis à jour le 2026-11-29, code commencé (types + parseur, ni testés ni typecheckés)._

- **État** : phase 0 validée ; commit WIP : `RegionCheck` (`kind: 'colorier'`, `disc` = cercle interne
  `__disque`, `within?` = sommets du polygone), outil `colorier`, `regionTools`, `readRegion` + `regionError` du
  parseur · **Prochaine action** : ajouter la couronne au parseur (`sauf disque(O, rayon=2 cm)`, même centre, rayon
  plus petit ; champ `hole?`), puis le plan ci-dessous · **En attente de David** : Q3 (enclos rectangle ou
  polygone ?) non tranchée, `polygone(…)` par défaut · **Pièges** : même module que `compas-arcs` →
  `merge origin/main` avant la PR · **Worktree / branche** : `../ubumaths-wt-outil-colorier-region`,
  `feat/outil-colorier-region`.

### Plan du code (reste à faire)

1. `answer.ts` : objet `colorier(x;y)` (graine du pot de peinture), compte dans les 20 objets.
2. `construction/region.ts` : grille de ~0,05 u sur la fenêtre ; cases « bord » = à moins de ~0,06 u d'un trait
   (`shapes.traits` + cercles de l'élève) ; remplissage 4-voisins depuis chaque graine, parité (retoucher décolore) ;
   attendu = disque (∖ trou) ∩ polygone ; bande de ~0,15 u ignorée autour des bords attendus. Juge : d'abord
   `judgeCircles` sur `disc` (et `hole`) avec les objets sans les graines, puis le coloriage ; messages : rien →
   « Colorie la région demandée. », touche le bord de la fenêtre → « Trace d'abord le bord de la région. »,
   extérieur seul → « Tu as colorié l'extérieur du disque. », hors du polygone → « … au-delà des côtés de ABCD »,
   manque → « il en manque une partie ». Auteur : côtés du polygone non tracés, région vide ou qui touche la fenêtre.
3. `judge.ts` (dispatch + `assertConstructionChecks`), `positions-setup.ts` (cercles attendus de `disc`/`hole`),
   `drawing.ts` `addTap` (outil `colorier`, sans aimantation), `FigureACompleterView.svelte` (libellé, rendu du
   masque en rectangles par ligne, correction hachurée).
4. Tests (parseur, juge, rendu), `check-template-figure`, doc `questions.md` (case figure) + ligne « Nouvelle
   vérification ».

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
polygone) : sans réponse explicite.

## Journal

- 2026-11-29 : lot déjà réservé (542f0780ea) ; phase 0 posée, « je te suis ».
- 2026-11-29 : types et parseur écrits (WIP) ; David demande la couronne aussi.
