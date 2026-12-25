---
title: Chantier classiques-tspe-espace-equations — grands classiques de « De la figure aux calculs » (Tle spé)
date: 2026-12-25
status: en cours
---

# Chantier classiques-tspe-espace-equations — grands classiques de « De la figure aux calculs : représenter les objets de l'espace par des équations » (Tle spé)

## Reprendre ici

- **État** : les deux fiches écrites, relues, PR #4626 mergée (2026-12-25). Rien n'est encore en base.
- **Prochaine action** : après le geste de David, contrôle en base (8 exercices, 2 sections par fiche, brouillon), PDF par `scripts/fiches/regen-depuis-base.ts`, puis clôture (lot « fait », ids, journal archivé).
- **En attente de David** : `! pnpm classiques:creer data/fiches/classiques-tspe-espace-equations --publier`, depuis le dépôt principal.
- **Pièges** : sphère, coniques et produit vectoriel hors de « Grands classiques ». Défauts du PDF au registre : V380, V383, V400, V402, V403, V406 (inscrit pendant ce lot).
- **Worktree** : retiré, la suite se fait depuis le dépôt principal.

## Décisions

- Contenu : [liste de Tle spé](classiques-liste-tspe.md), en entier, sans ajout. Sources et plan : `data/fiches/classiques-tspe-espace-equations/`.
- Une seule notion, « vecteur normal et équation cartésienne » : avec « représentation paramétrique » en plus, le titre composé devient « Géométrie · Grands classiques » (branche commune).
- Tous les « Pour aller plus loin » portent une note, sans point : approfondissements non exigibles ou hors programme.

## Relevé en base (prod, 2026-12-25)

- Aucun des huit titres n'existe. À marquer : `2d4e9017` « La distance entre deux droites non coplanaires ».
- Proches, à ne pas refaire : « Deux plans tangents à une même sphère » `0922934c`, « L'ellipse du jardinier » `305cd459`, « Trois plans qui partagent une droite » `7d46c9fa`.

## Pour la relecture de David

Faits admis dans les énoncés, sans démonstration :

- Classiques : le centre de la boule est à distance r des quatre plans ; le contour de l'ombre du cube et de l'ombre sur le mur ; le contour de l'image du cube, dont la forme ne dépend pas de la position de l'écran.
- Pour aller plus loin : le volume d'un parallélépipède ; l'ellipse, la parabole et l'hyperbole définies par leur équation réduite ; les données physiques arrondies (Terre, station, lumière) et la date de 1822 pour Dandelin, non recoupées avec une source.

Non vu : le rendu à l'écran dans l'application (PDF seulement).

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction « Grands classiques » (4 exercices, 4 variantes autonomes), pages relues
- [x] Rédaction « Pour aller plus loin » (4 exercices, 4 variantes autonomes), pages relues
- [x] Simulation, essai local
- [x] PR mergée (#4626)
- [ ] `--publier` par David, contrôle en base et PDF
