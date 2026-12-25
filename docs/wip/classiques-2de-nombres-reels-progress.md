---
title: Chantier classiques-2de-nombres-reels — grands classiques de « Situer et encadrer un nombre » (2de)
date: 2026-12-25
status: en cours
---

# Chantier classiques-2de-nombres-reels — grands classiques de « Situer et encadrer un nombre : les nombres réels » (2de)

## Reprendre ici

- **État** : les deux fiches sont écrites, relues (PDF des deux langues, écran pour C02) ; simulation et essai local réussis ; PR ouverte.
- **Prochaine action** : merger, puis après `--publier`, contrôler en base et régénérer les PDF (`regen-depuis-base.ts`), clore le lot.
- **En attente de David** : après le merge, `! pnpm classiques:creer data/fiches/classiques-2de-nombres-reels --publier` (dépôt principal, après `git pull`).
- **Pièges** : l'inégalité des moyennes et les lunules sont réservées à `2de-calcul-algebrique` : ne pas les traiter.
- **Worktree** : `../ubumaths-wt-classiques-2de-nombres-reels`, branche `feat/classiques-2de-nombres-reels`.

## Décisions

- Contenu : [liste de 2de](classiques-liste-2de.md), en entier, sans ajout. Sources et plan : `data/fiches/classiques-2de-nombres-reels/`.
- « Pour aller plus loin » : une seule section, « Au-delà du programme » (la liste n'a rien « Vers la 1re » dans ce chapitre).

## Relevé en base (prod, 2026-12-25)

- Aucun des six sujets n'existe ; rien à marquer. Voisins à ne pas refaire : « Deux irrationnels de produit entier » `62c800f1`, « Deux irrationnels de
  produit irrationnel » `c0f51946`, « Le produit de deux irrationnels » `78452f65`, « Un cercle de périmètre rationnel » `b90a0da1`, « Le rectangle d'or » `265170a1`.

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction « Grands classiques » (5 exercices, 5 variantes autonomes), pages relues
- [x] Rédaction « Pour aller plus loin » (1 exercice, 1 variante autonome), pages relues
- [x] Simulation, essai local
- [ ] PR mergée
- [ ] `--publier` par David, contrôle en base et PDF

## Remarques pour la relecture de David

- Questions à retirer si un énoncé est trop long : feuille A4 guidée (6, pliage et format Letter), spirale guidée (6, le raccourci), √a guidé (3, l'autre preuve), 0,999… guidé (6, le nombre irrationnel).
- Admis dans les énoncés : le calcul sur les écritures illimitées (décaler, soustraire) ; tout rationnel a une écriture qui finit par se répéter (guidée) ; L/2 < ℓ pour le format A.
- Défauts du générateur PDF, sans toucher au contenu : V401 (formule maigre dans du gras) ; inscrits pendant ce lot : V404 (`\cfrac`), V405 (petites fractions dans un `align*` sans « = »).
