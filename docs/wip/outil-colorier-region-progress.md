# Chantier `outil-colorier-region` — outil n° 82, colorier une région dans la case « figure »

## Reprendre ici

_Mis à jour le 2026-11-29, phase 0 validée, code en cours._

- **État** : phase 0 validée par David (« je te suis ») ; code en cours sur la branche · **Prochaine action** :
  vérification `colorier`, juge, écran, tests, doc, PR · **En attente de David** : question 3 (enclos :
  rectangle seulement ou tout polygone ?) — non tranchée, `polygone(A, B, C, D)` fait par défaut (il couvre le
  rectangle) · **Pièges en cours** : même module que `compas-arcs` → `merge origin/main` avant la PR ·
  **Worktree / branche** : `../ubumaths-wt-outil-colorier-region`, `feat/outil-colorier-region`.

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

Réponses de David : Q1 (pot de peinture) oui ; Q2 (couronne `sauf`) : pas maintenant ; Q3 (enclos rectangle ou
polygone) : sans réponse explicite.

## Journal

- 2026-11-29 : lot déjà réservé (542f0780ea) ; phase 0 posée, « je te suis ».
