---
title: Chantier classiques-tspe-espace-produit-scalaire — grands classiques de « Mesurer l'espace » (Tle spé)
date: 2026-12-25
status: en cours
---

# Chantier classiques-tspe-espace-produit-scalaire — grands classiques de « Mesurer l'espace : le produit scalaire » (Tle spé)

## Reprendre ici

- **État** : les deux fiches sont rédigées, vérifiées et relues (58 pages) ; simulation sur la prod et essai local réussis ; PR ouverte.
- **Prochaine action** : après le merge, David lance `--publier` ; puis contrôle en base et PDF par `regen-depuis-base.ts`.
- **En attente de David** : `! pnpm classiques:creer data/fiches/classiques-tspe-espace-produit-scalaire --publier`, depuis le dépôt principal.
- **Pièges** : ni équation de plan ni représentation paramétrique (chapitre suivant) ; un point du plan exige son nœud dans `noeuds`.
- **Worktree** : `../ubumaths-wt-classiques-tspe-espace-produit-scalaire`, branche `feat/classiques-tspe-espace-produit-scalaire`.

## Décisions

- Contenu : [liste de Tle spé](classiques-liste-tspe.md), en entier, sans ajout. Sources et plan : `data/fiches/classiques-tspe-espace-produit-scalaire/`.
- Sphère circonscrite : approfondissement non exigible du programme (TSPE-361) ; l'exercice porte donc une note, pas de point.

## Relevé en base (prod, 2026-12-25)

- Aucun des six titres n'existe. À marquer : `93e3891a` « Un théorème de Pythagore pour un tétraèdre ».

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction « Grands classiques » (4 exercices, 4 variantes autonomes), pages relues
- [x] Rédaction « Pour aller plus loin » (2 exercices, 2 variantes autonomes), pages relues
- [x] Simulation, essai local
- [ ] PR mergée
- [ ] `--publier` par David, contrôle en base et PDF

## Remarques pour la relecture de David

- Questions à retirer si un énoncé est trop long : octaèdre guidé (5, le tétraèdre), hauteurs guidé (6, le mètre ruban), Paris-New York guidé (3, le
  tunnel), sphère circonscrite guidée (4) a), le pavé), solides de Platon guidé (6, les deux tétraèdres collés).
- Admis dans les énoncés : le grand cercle est le plus court chemin ; la formule d'Euler ; la somme des angles autour d'un sommet inférieure à 360° ;
  la convexité de l'icosaèdre.
- Défauts du générateur PDF, sans toucher au contenu : chapeau d'angle et flèches de vecteur décalés au corrigé (V380, V383), calcul coupé entre deux
  colonnes (V400) ; inscrits pendant ce lot : V402, V403.
